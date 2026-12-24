"""Bounded page-preserving PDF extraction with page-level provenance.

This is a research utility, not a hostile-upload sandbox. Run only on trusted,
locally supplied files until the separate process isolation controls are deployed.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from typing import Any
from urllib.parse import urlparse

from tools.varta_research.evidence_records import validate_page_evidence_record
from tools.varta_research.manifest_chain import build_evidence_chain, verify_evidence_chain

DEFAULT_MAX_FILE_BYTES = 20 * 1024 * 1024
DEFAULT_MAX_PAGES = 500
DEFAULT_MAX_PAGE_TEXT_CHARS = 1_000_000


def _validate_source_metadata(
    *, source_id: str, publisher: str, source_url: str, retrieved_at: str
) -> None:
    parsed = urlparse(source_url) if isinstance(source_url, str) else None
    if (parsed is None or parsed.scheme != "https" or not parsed.hostname
            or parsed.username is not None or parsed.password is not None):
        raise ValueError("source_url must be HTTPS without embedded credentials")
    if not isinstance(source_id, str) or not source_id.strip() or source_id != source_id.strip():
        raise ValueError("source_id must be a non-empty trimmed string")
    if not isinstance(publisher, str) or not publisher.strip() or publisher != publisher.strip():
        raise ValueError("publisher must be a non-empty trimmed string")
    if not isinstance(retrieved_at, str):
        raise ValueError("retrieved_at must be a timezone-aware ISO-8601 string")


def extract_pdf_pages(
    path: str | Path,
    *,
    source_id: str,
    publisher: str,
    source_url: str,
    retrieved_at: str,
    max_file_bytes: int = DEFAULT_MAX_FILE_BYTES,
    max_pages: int = DEFAULT_MAX_PAGES,
    max_page_text_chars: int = DEFAULT_MAX_PAGE_TEXT_CHARS,
) -> list[dict[str, Any]]:
    """Extract bounded page records tied to exact source bytes and source metadata.

    No network retrieval, OCR or LLM inference occurs. Confidence is set to 0.0
    as an explicit uncalibrated placeholder, not a probability or quality score.
    """
    _validate_source_metadata(
        source_id=source_id, publisher=publisher,
        source_url=source_url, retrieved_at=retrieved_at,
    )
    for name, value in (
        ("max_file_bytes", max_file_bytes),
        ("max_pages", max_pages),
        ("max_page_text_chars", max_page_text_chars),
    ):
        if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
            raise ValueError(f"{name} must be a positive integer")

    source = Path(path)
    if not source.is_file():
        raise FileNotFoundError(source)
    size = source.stat().st_size
    if size <= 0:
        raise ValueError("PDF file is empty")
    if size > max_file_bytes:
        raise ValueError("PDF exceeds configured maximum file size")

    digest = hashlib.sha256()
    with source.open("rb") as handle:
        if handle.read(5) != b"%PDF-":
            raise ValueError("source does not have a PDF header")
        handle.seek(0)
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    source_hash = digest.hexdigest()

    try:
        from pypdf import PdfReader
        reader = PdfReader(str(source), strict=True)
        if reader.is_encrypted:
            raise ValueError("encrypted PDFs are not accepted by this extraction path")
        page_count = len(reader.pages)
        if page_count < 1:
            raise ValueError("PDF contains no pages")
        if page_count > max_pages:
            raise ValueError("PDF exceeds configured maximum page count")
        rows: list[dict[str, Any]] = []
        for index, page in enumerate(reader.pages, start=1):
            text = (page.extract_text() or "").strip()
            if len(text) > max_page_text_chars:
                raise ValueError(
                    f"page {index} exceeds configured maximum extracted text length"
                )
            record = {
                "source_id": source_id,
                "publisher": publisher,
                "source_url": source_url,
                "retrieved_at": retrieved_at,
                "source_sha256": source_hash,
                "page_number": index,
                "content_kind": "extracted_text",
                "confidence": 0.0,
                "citation_anchor": f"p{index}:text",
                "review_status": "needs_review",
            }
            errors = validate_page_evidence_record(record)
            if errors:
                raise ValueError("generated page evidence failed validation: " + "; ".join(errors))
            rows.append({
                **record,
                "source_file": source.name,
                "text": text,
                "extraction_status": "TEXT_EXTRACTED" if text else "NO_TEXT_OCR_REVIEW_REQUIRED",
                "review_note": (
                    "Machine extraction only; human verification required. "
                    "Confidence is unassessed and is not a probability."
                ),
            })
        return rows
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError(f"PDF could not be safely parsed: {type(exc).__name__}") from exc


def write_jsonl(rows: list[dict[str, Any]], destination: str | Path) -> None:
    """Write JSONL to a caller-selected local path; callers must protect the output."""
    target = Path(destination)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def extract_pdf_pages_isolated(
    path: str | Path,
    *,
    source_id: str,
    publisher: str,
    source_url: str,
    retrieved_at: str,
    timeout_seconds: int = 20,
    memory_bytes: int = 512 * 1024 * 1024,
    output_bytes: int = 8 * 1024 * 1024,
    open_files: int = 32,
    max_file_bytes: int = 20 * 1024 * 1024,
    max_pages: int = 100,
    max_page_text_chars: int = 50_000,
) -> list[dict[str, Any]]:
    """Run extraction in a one-shot Linux child with CPU/address-space/file caps.

    The parent enforces a wall-clock timeout and validates returned JSONL again.
    This is process/resource isolation, not network isolation or a full syscall
    sandbox. Do not expose it directly to anonymous uploads without an external
    container/seccomp/network policy and operational monitoring.
    """
    if os.name != "posix" or not Path("/proc").exists():
        raise RuntimeError("isolated PDF extraction currently requires Linux")
    limits = {
        "cpu_seconds": timeout_seconds,
        "memory_bytes": memory_bytes,
        "output_bytes": output_bytes,
        "open_files": open_files,
        "input_bytes": max_file_bytes,
        "pages": max_pages,
        "page_text_chars": max_page_text_chars,
    }
    for name, value in limits.items():
        if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
            raise ValueError(f"{name} must be a positive integer")
    source = Path(path).resolve(strict=True)
    metadata = {
        "source_id": source_id,
        "publisher": publisher,
        "source_url": source_url,
        "retrieved_at": retrieved_at,
    }
    worker = Path(__file__).with_name("pdf_worker.py").resolve()
    with tempfile.TemporaryDirectory(prefix="varta-pdf-") as temporary:
        output_path = Path(temporary) / "pages.jsonl"
        error_path = Path(temporary) / "error.json"
        config = {
            "source_path": str(source),
            "output_path": str(output_path),
            "error_path": str(error_path),
            "source_metadata": metadata,
            "limits": limits,
        }
        try:
            completed = subprocess.run(
                [sys.executable, "-I", str(worker), json.dumps(config)],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=timeout_seconds + 2,
                check=False,
                close_fds=True,
                start_new_session=True,
                cwd=str(source.parent),
                env={"PATH": os.environ.get("PATH", "")},
            )
        except subprocess.TimeoutExpired as exc:
            raise TimeoutError("isolated PDF extraction exceeded wall-clock limit") from exc
        if completed.returncode != 0:
            if error_path.is_file() and error_path.stat().st_size <= 16_384:
                error = json.loads(error_path.read_text(encoding="utf-8"))
                raise ValueError(
                    f"isolated PDF extraction failed: {error.get('error_type', 'Error')}: "
                    f"{error.get('message', 'no detail')}"
                )
            raise ValueError(
                f"isolated PDF worker exited with status {completed.returncode}; "
                "resource limit or worker failure"
            )
        if not output_path.is_file() or output_path.stat().st_size > output_bytes:
            raise ValueError("isolated PDF output is missing or exceeds configured size")
        rows: list[dict[str, Any]] = []
        with output_path.open("r", encoding="utf-8") as handle:
            for line in handle:
                row = json.loads(line)
                record_fields = {
                    "source_id", "publisher", "source_url", "retrieved_at",
                    "source_sha256", "page_number", "content_kind", "confidence",
                    "citation_anchor", "review_status",
                }
                record = {key: row.get(key) for key in record_fields}
                errors = validate_page_evidence_record(record)
                if errors:
                    raise ValueError("isolated worker returned invalid evidence: " + "; ".join(errors))
                rows.append(row)
        if not rows:
            raise ValueError("isolated PDF worker returned no page records")
        return rows



def extract_pdf_evidence_bundle_isolated(
    path: str | Path,
    *,
    source_id: str,
    publisher: str,
    source_url: str,
    retrieved_at: str,
    **limits: Any,
) -> dict[str, Any]:
    """Return extracted page records plus a verified chain and separately pin-able head."""
    pages = extract_pdf_pages_isolated(
        path,
        source_id=source_id,
        publisher=publisher,
        source_url=source_url,
        retrieved_at=retrieved_at,
        **limits,
    )
    chain = build_evidence_chain(pages)
    errors = verify_evidence_chain(chain)
    if errors:
        raise ValueError("generated evidence chain failed verification: " + "; ".join(errors))
    return {
        "pages": pages,
        "manifest_chain": chain,
        "chain_head": chain[-1]["chain_hash"],
        "chain_status": "verified_in_memory",
        "warning": (
            "Store the chain head separately in immutable or signed storage. "
            "An unsigned hash chain is tamper-evident only while its expected head is trusted."
        ),
    }

"""Bounded page-preserving PDF extraction with page-level provenance.

This is a research utility, not a hostile-upload sandbox. Run only on trusted,
locally supplied files until the separate process isolation controls are deployed.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from tools.varta_research.evidence_records import validate_page_evidence_record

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

"""Page-preserving PDF text extraction with provenance metadata.

No LLM inference is performed. Scanned/image-only pages are explicitly flagged for
separate OCR review; extracted text is evidence for human verification, not a finding.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


def extract_pdf_pages(path: str | Path) -> list[dict[str, Any]]:
    try:
        from pypdf import PdfReader
    except ImportError as exc:  # pragma: no cover - environment dependent
        raise RuntimeError("Install pypdf from tools/varta_research/requirements.txt") from exc
    source = Path(path)
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    reader = PdfReader(str(source), strict=False)
    rows: list[dict[str, Any]] = []
    for index, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        rows.append({
            "source_file": source.name,
            "source_sha256": digest,
            "page_number": index,
            "text": text,
            "extraction_status": "TEXT_EXTRACTED" if text else "NO_TEXT_OCR_REVIEW_REQUIRED",
            "review_status": "NOT_HUMAN_VERIFIED",
        })
    return rows


def write_jsonl(rows: list[dict[str, Any]], destination: str | Path) -> None:
    target = Path(destination)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\\n")

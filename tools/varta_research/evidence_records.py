"""Closed, page-level evidence records for auditable document research.

Records distinguish source extraction from model inference and human annotation.
They contain locators and confidence metadata, not a conclusion about identity,
ownership or entitlement. Validation is offline and does not fetch source URLs.
"""
from __future__ import annotations

from datetime import datetime
import math
import re
from typing import Any
from urllib.parse import urlparse

_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_ANCHOR = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:#/-]{0,127}$")
_CONTENT_KINDS = {"extracted_text", "model_inference", "human_annotation"}
_REVIEW_STATES = {"not_reviewed", "needs_review", "human_verified", "rejected"}
_REQUIRED = {
    "source_id", "publisher", "source_url", "retrieved_at", "source_sha256",
    "page_number", "content_kind", "confidence", "citation_anchor", "review_status",
}


def validate_page_evidence_record(record: dict[str, Any]) -> list[str]:
    """Return deterministic errors for one closed-schema page-evidence record.

    confidence is a bounded numeric score, not a probability unless a separate
    calibration study establishes that interpretation. citation_anchor is an
    opaque stable locator (for example, p2:para3), not copied page text.
    """
    if not isinstance(record, dict):
        raise TypeError("record must be a dictionary")

    errors: list[str] = []
    missing = sorted(_REQUIRED - set(record))
    unexpected = sorted(set(record) - _REQUIRED)
    if missing:
        errors.append("missing required fields: " + ", ".join(missing))
    if unexpected:
        errors.append("unexpected fields: " + ", ".join(unexpected))

    for field in ("source_id", "publisher"):
        value = record.get(field)
        if not isinstance(value, str) or not value.strip() or value != value.strip():
            errors.append(f"{field} must be a non-empty trimmed string")

    url = record.get("source_url")
    try:
        parsed = urlparse(url) if isinstance(url, str) else None
    except ValueError:
        parsed = None
    if (parsed is None or parsed.scheme != "https" or not parsed.hostname
            or parsed.username is not None or parsed.password is not None):
        errors.append("source_url must be HTTPS without embedded credentials")

    retrieved_at = record.get("retrieved_at")
    try:
        timestamp = datetime.fromisoformat(str(retrieved_at).replace("Z", "+00:00"))
        if timestamp.tzinfo is None or timestamp.utcoffset() is None:
            errors.append("retrieved_at must include an explicit timezone")
    except (TypeError, ValueError):
        errors.append("retrieved_at must be a valid ISO-8601 datetime")

    digest = record.get("source_sha256")
    if not isinstance(digest, str) or not _SHA256.fullmatch(digest):
        errors.append("source_sha256 must be 64 lowercase hexadecimal characters")

    page = record.get("page_number")
    if isinstance(page, bool) or not isinstance(page, int) or page < 1:
        errors.append("page_number must be a positive integer")

    content_kind = record.get("content_kind")
    if not isinstance(content_kind, str) or content_kind not in _CONTENT_KINDS:
        errors.append("content_kind must be extracted_text, model_inference or human_annotation")

    confidence = record.get("confidence")
    if (isinstance(confidence, bool) or not isinstance(confidence, (int, float))
            or not math.isfinite(confidence) or not 0 <= confidence <= 1):
        errors.append("confidence must be a finite number between 0 and 1")

    anchor = record.get("citation_anchor")
    if not isinstance(anchor, str) or not _ANCHOR.fullmatch(anchor):
        errors.append("citation_anchor must be a stable locator of 1-128 safe characters")

    review_status = record.get("review_status")
    if not isinstance(review_status, str) or review_status not in _REVIEW_STATES:
        errors.append("review_status is not an allowed review state")

    return errors

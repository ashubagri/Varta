"""Source-manifest validation and byte hashing for reproducible register ingestion.

A valid manifest records provenance metadata; it does not prove publisher authority,
source completeness, legal identity, ownership or entitlement.
"""
from __future__ import annotations

from datetime import date, datetime
import hashlib
from pathlib import Path
import re
from typing import Any
from urllib.parse import urlparse

_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_ALLOWED_STATUS = {"verified", "partial", "unresolved", "restricted/inaccessible", "not checked"}


def sha256_file(path: str | Path) -> str:
    """Return SHA-256 for the exact local source bytes."""
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_source_manifest(
    manifest: dict[str, Any],
    *,
    source_path: str | Path | None = None,
) -> list[str]:
    """Return deterministic errors; optionally bind metadata to exact source bytes."""
    errors: list[str] = []
    required = ("source_id", "publisher", "source_url", "retrieved_at", "sha256",
                "record_count", "data_vintage", "verification_status", "review_note")
    for key in required:
        value = manifest.get(key)
        if value is None or (isinstance(value, str) and not value.strip()):
            errors.append(f"missing required field: {key}")

    for key in ("source_id", "publisher", "review_note"):
        value = manifest.get(key)
        if value is not None and isinstance(value, str) and value != value.strip():
            errors.append(f"{key} must not contain surrounding whitespace")

    url = manifest.get("source_url")
    if url:
        parsed = urlparse(url) if isinstance(url, str) else None
        if (parsed is None or parsed.scheme != "https" or not parsed.hostname
                or parsed.username is not None or parsed.password is not None):
            errors.append("source_url must be a valid HTTPS URL without embedded credentials")

    retrieved = manifest.get("retrieved_at")
    if retrieved:
        try:
            parsed_retrieved = datetime.fromisoformat(str(retrieved).replace("Z", "+00:00"))
            if parsed_retrieved.tzinfo is None or parsed_retrieved.utcoffset() is None:
                errors.append("retrieved_at must include an explicit timezone")
        except ValueError:
            errors.append("retrieved_at must be an ISO-8601 datetime")

    vintage = manifest.get("data_vintage")
    if vintage:
        try:
            date.fromisoformat(str(vintage))
        except ValueError:
            errors.append("data_vintage must be an ISO-8601 date")

    digest = manifest.get("sha256")
    if digest and (not isinstance(digest, str) or not _SHA256.fullmatch(digest)):
        errors.append("sha256 must be 64 lowercase hexadecimal characters")

    count = manifest.get("record_count")
    if count is not None and (isinstance(count, bool) or not isinstance(count, int) or count < 0):
        errors.append("record_count must be a non-negative integer")

    status = manifest.get("verification_status")
    if status and status not in _ALLOWED_STATUS:
        errors.append("verification_status is not an allowed evidence status")

    if source_path is not None and isinstance(digest, str) and _SHA256.fullmatch(digest):
        if Path(source_path).is_file():
            if sha256_file(source_path) != digest:
                errors.append("sha256 does not match source file bytes")
        else:
            errors.append("source file is missing; byte hash cannot be verified")

    return errors

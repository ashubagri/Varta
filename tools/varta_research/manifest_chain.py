"""Deterministic SHA-256 hash chain for page-level evidence records.

The chain detects accidental or partial tampering when the expected chain head
is preserved separately. It is not a digital signature and cannot authenticate
a chain if an attacker can rewrite both records and the final chain head.
"""
from __future__ import annotations

import hashlib
import json
from typing import Any

from tools.varta_research.evidence_records import validate_page_evidence_record

ZERO_HASH = "0" * 64
_SUPPLEMENTAL_FIELDS = {"source_file", "text", "extraction_status", "review_note"}
_REQUIRED_FIELDS = {
    "source_id", "publisher", "source_url", "retrieved_at", "source_sha256",
    "page_number", "content_kind", "confidence", "citation_anchor", "review_status",
}


def _canonical_bytes(record: dict[str, Any]) -> bytes:
    return json.dumps(
        record, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode("utf-8")


def _validate_record(record: Any) -> list[str]:
    if not isinstance(record, dict):
        return ["record must be an object"]
    unknown = set(record) - _REQUIRED_FIELDS - _SUPPLEMENTAL_FIELDS
    missing = _REQUIRED_FIELDS - set(record)
    errors = []
    if missing:
        errors.append("record missing required evidence fields")
    if unknown:
        errors.append("record contains unsupported fields")
    evidence = {key: record.get(key) for key in _REQUIRED_FIELDS}
    try:
        errors.extend(validate_page_evidence_record(evidence))
    except (TypeError, ValueError):
        errors.append("record metadata could not be validated")
    return errors


def _chain_hash(previous_hash: str, record: dict[str, Any]) -> str:
    return hashlib.sha256(previous_hash.encode("ascii") + b"\n" + _canonical_bytes(record)).hexdigest()


def build_evidence_chain(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Build a sequence-ordered chain; preserve record order and exact record content."""
    if not isinstance(records, list) or not records:
        raise ValueError("at least one evidence record is required")
    chain = []
    previous_hash = ZERO_HASH
    for sequence, record in enumerate(records, start=1):
        errors = _validate_record(record)
        if errors:
            raise ValueError(f"evidence record {sequence} invalid: " + "; ".join(errors))
        chain_hash = _chain_hash(previous_hash, record)
        chain.append({
            "sequence": sequence,
            "previous_hash": previous_hash,
            "record": record,
            "chain_hash": chain_hash,
        })
        previous_hash = chain_hash
    return chain


def verify_evidence_chain(chain: list[dict[str, Any]]) -> list[str]:
    """Return chain-integrity errors; caller must pin the expected final hash separately."""
    if not isinstance(chain, list) or not chain:
        return ["chain must be a non-empty list"]
    errors = []
    previous_hash = ZERO_HASH
    for expected_sequence, item in enumerate(chain, start=1):
        if not isinstance(item, dict):
            errors.append(f"entry {expected_sequence} must be an object")
            continue
        sequence = item.get("sequence")
        if isinstance(sequence, bool) or not isinstance(sequence, int) or sequence != expected_sequence:
            errors.append(f"entry {expected_sequence} has an invalid sequence number")
        if item.get("previous_hash") != previous_hash:
            errors.append(f"entry {expected_sequence} has an invalid previous hash")
        record = item.get("record")
        record_errors = _validate_record(record)
        if record_errors:
            errors.append(f"entry {expected_sequence} record invalid: " + "; ".join(record_errors))
            continue
        try:
            actual_hash = _chain_hash(previous_hash, record)
        except (TypeError, ValueError):
            errors.append(f"entry {expected_sequence} record cannot be canonically encoded")
            continue
        if item.get("chain_hash") != actual_hash:
            errors.append(f"entry {expected_sequence} chain hash mismatch")
        previous_hash = actual_hash
    return errors

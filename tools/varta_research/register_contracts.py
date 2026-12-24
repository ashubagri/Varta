"""Standard-library, contract-driven CSV register validation.

This module validates file structure and deterministic row keys only. A passing
schema check does not establish issuer authority, completeness, ownership or
entitlement. It intentionally performs no network access or source discovery.
"""
from __future__ import annotations

import csv
import hashlib
import io
import re
from collections.abc import Mapping, Sequence
from typing import Any


def normalise_header(value: str) -> str:
    """Convert a header to stable snake_case without resolving collisions."""
    return re.sub(r"[^a-z0-9]+", "_", value.strip().lower()).strip("_")


def audit_csv_text(
    content: str,
    contract: Mapping[str, Any],
) -> dict[str, Any]:
    """Validate CSV headers/rows against an explicit, versioned register contract.

    Contract keys:
      schema_id: non-empty identifier
      schema_version: positive integer
      required_columns: sequence of canonical snake_case names
      key_columns: sequence of canonical snake_case names (may be empty)
      allow_extra_columns: bool (default True)
      max_rows: optional positive integer
    """
    if not isinstance(content, str):
        raise TypeError("content must be text")
    if not isinstance(contract, Mapping):
        raise TypeError("contract must be a mapping")

    schema_id = contract.get("schema_id")
    version = contract.get("schema_version")
    required = contract.get("required_columns")
    keys = contract.get("key_columns", ())
    allow_extra = contract.get("allow_extra_columns", True)
    max_rows = contract.get("max_rows")

    if not isinstance(schema_id, str) or not schema_id.strip():
        raise ValueError("schema_id must be a non-empty string")
    if isinstance(version, bool) or not isinstance(version, int) or version < 1:
        raise ValueError("schema_version must be a positive integer")
    if not isinstance(required, Sequence) or isinstance(required, (str, bytes)):
        raise ValueError("required_columns must be a sequence")
    if not isinstance(keys, Sequence) or isinstance(keys, (str, bytes)):
        raise ValueError("key_columns must be a sequence")
    for label, names in (("required_columns", required), ("key_columns", keys)):
        if any(not isinstance(name, str) or not name or name != normalise_header(name)
               for name in names):
            raise ValueError(f"{label} must contain canonical snake_case names")
        if len(set(names)) != len(names):
            raise ValueError(f"{label} must not contain duplicates")
    if not isinstance(allow_extra, bool):
        raise ValueError("allow_extra_columns must be boolean")
    if max_rows is not None and (
        isinstance(max_rows, bool) or not isinstance(max_rows, int) or max_rows < 1
    ):
        raise ValueError("max_rows must be a positive integer when supplied")
    if not set(keys).issubset(set(required)):
        raise ValueError("every key column must also be required")

    digest = hashlib.sha256(content.encode("utf-8")).hexdigest()
    reader = csv.reader(io.StringIO(content, newline=""))
    try:
        raw_header = next(reader)
    except StopIteration:
        raw_header = []
    header = [normalise_header(value) for value in raw_header]
    collisions = sorted({name for name in header if header.count(name) > 1})
    missing = sorted(set(required) - set(header))
    optional = contract.get("optional_columns", ())
    if (not isinstance(optional, Sequence) or isinstance(optional, (str, bytes))
            or any(not isinstance(name, str) or not name or name != normalise_header(name)
                   for name in optional)):
        raise ValueError("optional_columns must contain canonical snake_case names")
    if len(set(optional)) != len(optional):
        raise ValueError("optional_columns must not contain duplicates")
    if set(optional).intersection(required):
        raise ValueError("optional_columns must not repeat required columns")
    unexpected = sorted(set(header) - set(required) - set(optional))
    errors: list[str] = []
    if not header:
        errors.append("header is missing")
    if collisions:
        errors.append("normalised header collision")
    if missing:
        errors.append("required columns are missing")
    if unexpected and not allow_extra:
        errors.append("unexpected columns are present")

    rows_seen = 0
    duplicate_key_rows = 0
    blank_key_rows = 0
    seen_keys: set[tuple[str, ...]] = set()
    malformed_rows = 0
    if not errors:
        for row in reader:
            if not row or all(not cell.strip() for cell in row):
                continue
            rows_seen += 1
            if len(row) != len(header):
                malformed_rows += 1
                continue
            values = {name: value.strip() for name, value in zip(header, row)}
            if keys:
                key = tuple(values[name] for name in keys)
                if any(not part for part in key):
                    blank_key_rows += 1
                elif key in seen_keys:
                    duplicate_key_rows += 1
                else:
                    seen_keys.add(key)
            if max_rows is not None and rows_seen > max_rows:
                errors.append("maximum row count exceeded")
                break

    if malformed_rows:
        errors.append("one or more rows have a field-count mismatch")
    if blank_key_rows:
        errors.append("one or more rows have blank business-key fields")
    if duplicate_key_rows:
        errors.append("duplicate business keys detected")

    return {
        "schema_id": schema_id,
        "schema_version": version,
        "source_sha256": digest,
        "header": header,
        "row_count": rows_seen,
        "missing_columns": missing,
        "unexpected_columns": unexpected,
        "normalised_header_collisions": collisions,
        "duplicate_key_rows": duplicate_key_rows,
        "blank_key_rows": blank_key_rows,
        "malformed_rows": malformed_rows,
        "status": "schema_valid" if not errors else "review_required",
        "errors": errors,
        "warning": (
            "Structural validation only; it does not verify source authority, "
            "register completeness, issuer identity, ownership or entitlement."
        ),
    }


def normalise_csv_records(
    content: str,
    contract: Mapping[str, Any],
) -> dict[str, Any]:
    """Return NFC/trim-normalised records and duplicate-key groups without deletion.

    Row numbers are logical CSV record numbers (header is row 1). Values are
    never case-folded or rewritten internally because issuer names and source
    identifiers must remain inspectable. Duplicate groups are review signals;
    no row is silently discarded or treated as a superseding record.
    """
    import unicodedata

    audit = audit_csv_text(content, contract)
    blocking_errors = [
        error for error in audit["errors"]
        if error != "duplicate business keys detected"
    ]
    if blocking_errors:
        return {
            "status": "review_required",
            "records": [],
            "duplicate_key_groups": [],
            "audit": audit,
            "warning": "Rows are not normalized when the schema audit fails.",
        }

    reader = csv.reader(io.StringIO(content, newline=""))
    header = next(reader)
    columns = [normalise_header(value) for value in header]
    key_columns = tuple(contract.get("key_columns", ()))
    records: list[dict[str, Any]] = []
    key_rows: dict[tuple[str, ...], list[int]] = {}

    for logical_row, row in enumerate(reader, start=2):
        if not row or all(not cell.strip() for cell in row):
            continue
        values = {
            column: unicodedata.normalize("NFC", value.strip())
            for column, value in zip(columns, row)
        }
        records.append({"source_row": logical_row, "values": values})
        if key_columns:
            key = tuple(values[name] for name in key_columns)
            key_rows.setdefault(key, []).append(logical_row)

    duplicate_groups = [
        {"key": list(key), "source_rows": rows}
        for key, rows in sorted(key_rows.items())
        if len(rows) > 1
    ]
    return {
        "status": "normalised_with_duplicates" if duplicate_groups else "normalised",
        "records": records,
        "duplicate_key_groups": duplicate_groups,
        "audit": audit,
        "warning": (
            "Deterministic trim/NFC normalisation only. Duplicate rows are "
            "retained for human review; no record is deleted, merged or "
            "assumed to supersede another."
        ),
    }

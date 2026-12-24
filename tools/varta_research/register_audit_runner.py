"""Offline structural and row-quality audit of configured VARTA public CSVs."""
from __future__ import annotations

import csv
import hashlib
import io
import re
from pathlib import Path
from urllib.parse import urlparse
from typing import Any

from tools.varta_research.register_catalogue import public_register_contracts, SOURCE_REVISION
from tools.varta_research.register_contracts import audit_csv_text


def audit_row_url_metadata(header: list[str], rows: list[tuple[str, ...]]) -> dict[str, int | bool]:
    """Count URL metadata coverage and syntax issues without making network calls."""
    url_indexes = [index for index, name in enumerate(header)
                   if isinstance(name, str) and "url" in name.casefold()]
    event_reference_indexes = [index for index, name in enumerate(header)
                               if isinstance(name, str) and "event" in name.casefold()
                               and ("linked" in name.casefold() or "verified" in name.casefold())]
    metrics: dict[str, int | bool] = {
        "url_columns_present": bool(url_indexes),
        "rows_with_url_metadata": 0,
        "rows_missing_url_metadata": 0,
        "url_references": 0,
        "url_cells_without_references": 0,
        "invalid_url_references": 0,
        "non_https_url_references": 0,
        "url_values_in_event_reference_fields": 0,
    }
    if not url_indexes and not event_reference_indexes:
        return metrics
    for row in rows:
        for index in event_reference_indexes:
            if index < len(row) and re.search(r"https?://", row[index]):
                metrics["url_values_in_event_reference_fields"] += 1
        if not url_indexes:
            continue
        cells = [row[index].strip() for index in url_indexes if index < len(row)]
        populated = [cell for cell in cells if cell]
        if not populated:
            metrics["rows_missing_url_metadata"] += 1
            continue
        metrics["rows_with_url_metadata"] += 1
        for cell in populated:
            matches = re.findall(r"https?://[^\s;,]+", cell)
            if not matches:
                metrics["url_cells_without_references"] += 1
                continue
            for value in matches:
                metrics["url_references"] += 1
                parsed = urlparse(value.rstrip(".,)"))
                if parsed.scheme != "https":
                    metrics["non_https_url_references"] += 1
                if (not parsed.hostname or parsed.username is not None
                        or parsed.password is not None):
                    metrics["invalid_url_references"] += 1
    return metrics


def audit_public_register_files(repository_root: str | Path) -> dict[str, Any]:
    """Audit the 39 configured CSV files without network access or row mutation.

    Business-key duplicates and blanks are review signals, not silent
    deduplication. Exact file SHA-256 values bind each report row to the bytes
    observed by this run. This does not validate source authority or freshness.
    """
    root = Path(repository_root).resolve()
    results = []
    totals = {
        "registers_expected": 0,
        "registers_found": 0,
        "schema_errors": 0,
        "data_quality_review": 0,
        "structural_pass": 0,
        "rows_total": 0,
        "exact_duplicate_full_rows": 0,
        "recoverable_trailing_optional_omissions": 0,
        "rows_missing_url_metadata": 0,
        "url_references": 0,
        "url_cells_without_references": 0,
        "invalid_url_references": 0,
        "non_https_url_references": 0,
        "url_values_in_event_reference_fields": 0,
    }
    for filename, contract in sorted(public_register_contracts().items()):
        totals["registers_expected"] += 1
        source = root / contract["source_path"]
        if not source.is_file():
            totals["schema_errors"] += 1
            results.append({
                "register_file": filename,
                "status": "missing_file",
                "row_count": 0,
                "file_sha256": None,
                "issues": ["configured source file is missing"],
            })
            continue

        raw = source.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        try:
            text = raw.decode("utf-8-sig")
        except UnicodeDecodeError:
            totals["schema_errors"] += 1
            results.append({
                "register_file": filename,
                "status": "encoding_error",
                "row_count": 0,
                "file_sha256": digest,
                "issues": ["file is not valid UTF-8/UTF-8-BOM"],
            })
            continue

        audit = audit_csv_text(text, contract)
        reader = csv.reader(io.StringIO(text, newline=""))
        header = next(reader, [])
        normalised_header = audit["header"]
        rows = []
        malformed_rows = 0
        recoverable_trailing_optional_omissions = 0
        optional_columns = set(contract["optional_columns"])
        for row in reader:
            if not row or all(not cell.strip() for cell in row):
                continue
            if (len(row) == len(header) - 1 and header[-1] in optional_columns):
                # Audit-only padding: preserve source bytes and report the omission.
                row = [*row, ""]
                recoverable_trailing_optional_omissions += 1
            elif len(row) != len(header):
                malformed_rows += 1
                continue
            rows.append(tuple(cell.strip() for cell in row))

        exact_counts: dict[tuple[str, ...], int] = {}
        for row in rows:
            exact_counts[row] = exact_counts.get(row, 0) + 1
        exact_duplicate_rows = sum(count - 1 for count in exact_counts.values() if count > 1)

        key_indexes = [normalised_header.index(key) for key in contract["key_columns"]
                       if key in normalised_header]
        key_counts: dict[tuple[str, ...], int] = {}
        blank_key_rows = 0
        for row in rows:
            key = tuple(row[index].strip() for index in key_indexes)
            if not key_indexes or any(not value for value in key):
                blank_key_rows += int(bool(key_indexes))
                continue
            key_counts[key] = key_counts.get(key, 0) + 1
        duplicate_key_rows = sum(count - 1 for count in key_counts.values() if count > 1)

        structural_errors = [
            error for error in audit["errors"]
            if error not in {"duplicate business keys detected", "one or more rows have blank business-key fields"}
        ]
        if (malformed_rows or audit["malformed_rows"] != recoverable_trailing_optional_omissions):
            if "one or more rows have a field-count mismatch" not in structural_errors:
                structural_errors.append("one or more rows have a field-count mismatch")
        else:
            structural_errors = [
                error for error in structural_errors
                if error != "one or more rows have a field-count mismatch"
            ]

        url_metrics = audit_row_url_metadata(normalised_header, rows)
        for metric in ("rows_missing_url_metadata", "url_references",
                       "url_cells_without_references", "invalid_url_references",
                       "non_https_url_references", "url_values_in_event_reference_fields"):
            totals[metric] += int(url_metrics[metric])

        if structural_errors:
            status = "schema_error"
            totals["schema_errors"] += 1
        elif (duplicate_key_rows or blank_key_rows or exact_duplicate_rows
              or recoverable_trailing_optional_omissions):
            status = "data_quality_review"
            totals["data_quality_review"] += 1
        else:
            status = "structural_pass"
            totals["structural_pass"] += 1

        totals["registers_found"] += 1
        totals["rows_total"] += len(rows)
        totals["exact_duplicate_full_rows"] += exact_duplicate_rows
        totals["recoverable_trailing_optional_omissions"] += recoverable_trailing_optional_omissions
        results.append({
            "register_file": filename,
            "schema_id": contract["schema_id"],
            "schema_version": contract["schema_version"],
            "source_path": contract["source_path"],
            "source_revision": SOURCE_REVISION,
            "status": status,
            "row_count": len(rows),
            "file_sha256": digest,
            "header": normalised_header,
            "malformed_rows": malformed_rows,
            "recoverable_trailing_optional_omissions": recoverable_trailing_optional_omissions,
            "exact_duplicate_full_rows": exact_duplicate_rows,
            "candidate_key_columns": list(contract["key_columns"]),
            "blank_candidate_key_rows": blank_key_rows,
            "duplicate_candidate_key_rows": duplicate_key_rows,
            "url_metadata": url_metrics,
            "issues": structural_errors + ([
                f"{recoverable_trailing_optional_omissions} row(s) omitted trailing optional field {header[-1]!r}; treated as blank for audit only, source unchanged"
            ] if recoverable_trailing_optional_omissions else []),
            "warning": (
                "Structural/row-quality snapshot only. Does not prove source authority, "
                "freshness, unique issuer count, legal identity, ownership or entitlement."
            ),
        })

    return {
        "source_revision": SOURCE_REVISION,
        "totals": totals,
        "registers": results,
        "warning": (
            "Offline snapshot only. It does not prove source authority, source vintage, "
            "publisher authenticity, retrieval freshness or row-level evidence."
        ),
    }

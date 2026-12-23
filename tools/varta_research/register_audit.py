"""Pandas-based structural and schema audit for public issuer-evidence CSV registers.

This reports observable file properties only. It does not validate legal identity,
prove ownership, upgrade provenance, or infer missing issuer coverage.
"""
from __future__ import annotations

import csv
from pathlib import Path
import re
from collections.abc import Mapping, Sequence

import pandas as pd


def normalise_column_names(columns: Sequence[str]) -> list[str]:
    """Return deterministic snake_case column names without silently resolving collisions."""
    result = []
    for raw in columns:
        value = re.sub(r"[^a-z0-9]+", "_", str(raw).strip().lower()).strip("_")
        result.append(value)
    return result


def audit_registers(
    paths: list[str | Path],
    *,
    required_columns: Mapping[str, Sequence[str]] | None = None,
    key_columns: Mapping[str, Sequence[str]] | None = None,
) -> pd.DataFrame:
    """Audit CSV structure, optional schema contracts and duplicate business keys.

    Schema/key mappings are keyed by basename and use normalised column names.
    Exact duplicate rows and duplicate key groups are reported separately.
    """
    required_columns = required_columns or {}
    key_columns = key_columns or {}
    records: list[dict[str, object]] = []
    for raw_path in paths:
        path = Path(raw_path)
        if not path.is_file():
            records.append({
                "file": path.name, "exists": False, "rows": None, "columns": None,
                "duplicate_rows": None, "duplicate_key_rows": None, "missing_cells": None,
                "normalised_columns": [], "duplicate_normalised_columns": [],
                "missing_required_columns": list(required_columns.get(path.name, ())),
                "status": "MISSING FILE",
            })
            continue
        try:
            with path.open("r", encoding="utf-8-sig", newline="") as handle:
                raw_header = next(csv.reader(handle), [])
            normalised = normalise_column_names(raw_header)
            duplicates = sorted({name for name in normalised if normalised.count(name) > 1})
            frame = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8-sig")
            # Use deterministic names for schema checks; do not rewrite the source file.
            frame.columns = normalised if len(normalised) == len(frame.columns) else list(frame.columns)
            required = list(required_columns.get(path.name, ()))
            missing_required = [name for name in required if name not in normalised]
            keys = list(key_columns.get(path.name, ()))
            missing_keys = [name for name in keys if name not in normalised]
            duplicate_key_rows = None
            if keys and not missing_keys and not duplicates:
                duplicate_key_rows = int(frame.duplicated(subset=keys, keep="first").sum())
            missing_cells = int(frame.apply(lambda col: col.astype(str).str.strip().eq("")).sum().sum())
            schema_errors = bool(duplicates or missing_required or missing_keys)
            records.append({
                "file": path.name, "exists": True, "rows": len(frame), "columns": len(frame.columns),
                "duplicate_rows": int(frame.duplicated().sum()),
                "duplicate_key_rows": duplicate_key_rows, "missing_cells": missing_cells,
                "normalised_columns": normalised, "duplicate_normalised_columns": duplicates,
                "missing_required_columns": missing_required,
                "missing_key_columns": missing_keys,
                "status": ("SCHEMA ERROR — REVIEW REQUIRED" if schema_errors
                           else "STRUCTURE OBSERVED — SOURCE VALIDATION REQUIRED"),
            })
        except Exception as exc:  # preserve a per-file failure instead of hiding it
            records.append({
                "file": path.name, "exists": True, "rows": None, "columns": None,
                "duplicate_rows": None, "duplicate_key_rows": None, "missing_cells": None,
                "normalised_columns": [], "duplicate_normalised_columns": [],
                "missing_required_columns": list(required_columns.get(path.name, ())),
                "status": f"READ ERROR: {type(exc).__name__}: {exc}",
            })
    return pd.DataFrame.from_records(records)

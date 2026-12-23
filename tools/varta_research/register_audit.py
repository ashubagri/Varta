"""Pandas-based structural audit for public issuer-evidence CSV registers.

This reports observable file properties only. It does not validate legal identity,
prove ownership, upgrade provenance, or infer missing issuer coverage.
"""
from __future__ import annotations

from pathlib import Path
import pandas as pd


def audit_registers(paths: list[str | Path]) -> pd.DataFrame:
    records: list[dict[str, object]] = []
    for raw_path in paths:
        path = Path(raw_path)
        if not path.is_file():
            records.append({"file": path.name, "exists": False, "rows": None, "columns": None,
                            "duplicate_rows": None, "missing_cells": None, "status": "MISSING FILE"})
            continue
        try:
            frame = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8-sig")
            records.append({"file": path.name, "exists": True, "rows": len(frame),
                            "columns": len(frame.columns), "duplicate_rows": int(frame.duplicated().sum()),
                            "missing_cells": int(frame.apply(lambda col: col.str.strip().eq("")).sum().sum()),
                            "status": "STRUCTURE OBSERVED — SOURCE VALIDATION REQUIRED"})
        except Exception as exc:  # preserve a per-file failure instead of hiding it
            records.append({"file": path.name, "exists": True, "rows": None, "columns": None,
                            "duplicate_rows": None, "missing_cells": None,
                            "status": f"READ ERROR: {type(exc).__name__}: {exc}"})
    return pd.DataFrame.from_records(records)

#!/usr/bin/env python3
"""Normalize synthetic/public issuer-level MCA name events without guessing legal identity.

Input is a CSV exported through an authorized source route. The tool is deliberately
allowlist-based: it emits issuer-level legal-name fields only, hashes the complete
source file, preserves raw dates, and never promotes a proposal into an effective
name change. It does not ingest investor, director, signatory, address or contact data.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

CIN_RE = re.compile(r"^[LU][0-9]{5}[A-Z]{2}[0-9]{4}[A-Z]{3}[0-9]{6}$")
EVENT_TYPES = {
    "current_master_observation",
    "proposed_name",
    "approved_name_change",
    "effective_name_change",
    "status_change",
}
STATUSES = {"verified", "partial", "unresolved", "conflicting", "restricted", "not_checked"}
OUTPUT_FIELDS = (
    "cin", "raw_cin", "source_company_name", "normalized_company_name",
    "event_type", "raw_event_date", "event_date_iso", "date_type",
    "source_title", "source_url", "source_published_date", "retrieved_at_utc",
    "source_row_number", "source_file_sha256", "source_vintage",
    "verification_status", "verification_rationale", "conflict_group_id",
)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def normalize_name(value: str) -> str:
    return " ".join((value or "").strip().upper().split())


def parse_iso_date(value: str) -> str:
    """Parse only complete, explicitly supported date representations.

    Supported input formats are ISO YYYY-MM-DD, DD-MM-YYYY and DD/MM/YYYY.
    Do not silently accept trailing text or reinterpret ambiguous dates.
    """
    raw = (value or "").strip()
    if not raw:
        return ""
    for fmt in ("%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y"):
        try:
            return datetime.strptime(raw, fmt).date().isoformat()
        except ValueError:
            continue
    return ""


def normalize_rows(rows: list[dict[str, Any]], *, source_sha256: str,
                   source_title: str, source_url: str, source_published_date: str,
                   retrieved_at_utc: str, source_vintage: str) -> tuple[list[dict[str, str]], dict[str, int]]:
    output: list[dict[str, str]] = []
    counts = {"input_rows": len(rows), "accepted_rows": 0, "missing_cin": 0,
              "invalid_cin": 0, "missing_name": 0, "invalid_event_type": 0,
              "invalid_effective_date": 0, "conflict_rows": 0}
    for row_number, raw in enumerate(rows, start=2):
        raw_cin = str(raw.get("cin", "") or "").strip()
        cin = raw_cin.upper()
        name = str(raw.get("company_name", "") or "").strip()
        normalized = normalize_name(name)
        event_type = str(raw.get("event_type", "") or "").strip().lower()
        raw_date = str(raw.get("event_date", "") or "").strip()
        parsed_date = parse_iso_date(raw_date)
        status = "partial"
        rationale = "Source row normalized; legal effect requires primary-record review."
        if not cin:
            counts["missing_cin"] += 1
            status, rationale = "unresolved", "No CIN supplied; retain as an unresolved candidate."
        elif not CIN_RE.fullmatch(cin):
            counts["invalid_cin"] += 1
            status, rationale = "unresolved", "CIN format invalid; do not join this row to an issuer."
        if not normalized:
            counts["missing_name"] += 1
            status, rationale = "unresolved", "Company name missing."
        if event_type not in EVENT_TYPES:
            counts["invalid_event_type"] += 1
            status, rationale = "unresolved", "Event type is not in the controlled taxonomy."
        if event_type == "effective_name_change" and not parsed_date:
            counts["invalid_effective_date"] += 1
            status, rationale = "unresolved", "Effective name change requires a parseable explicit effective date."
        date_type = {
            "current_master_observation": "observation",
            "proposed_name": "proposal",
            "approved_name_change": "approval",
            "effective_name_change": "effective",
            "status_change": "source_defined",
        }.get(event_type, "unknown")
        output.append({
            "cin": cin if CIN_RE.fullmatch(cin) else "",
            "raw_cin": raw_cin,
            "source_company_name": name,
            "normalized_company_name": normalized,
            "event_type": event_type,
            "raw_event_date": raw_date,
            "event_date_iso": parsed_date,
            "date_type": date_type,
            "source_title": source_title,
            "source_url": source_url,
            "source_published_date": source_published_date,
            "retrieved_at_utc": retrieved_at_utc,
            "source_row_number": str(row_number),
            "source_file_sha256": source_sha256,
            "source_vintage": source_vintage,
            "verification_status": status,
            "verification_rationale": rationale,
            "conflict_group_id": "",
        })

    # Flag, never resolve, two different names asserted as effective for one CIN/date.
    groups: dict[tuple[str, str], set[str]] = {}
    for item in output:
        if item["cin"] and item["event_type"] == "effective_name_change" and item["event_date_iso"]:
            groups.setdefault((item["cin"], item["event_date_iso"]), set()).add(item["normalized_company_name"])
    conflict_number = 0
    for (cin, event_date), names in groups.items():
        if len(names) > 1:
            conflict_number += 1
            group_id = f"CIN-DATE-CONFLICT-{conflict_number:04d}"
            for item in output:
                if item["cin"] == cin and item["event_type"] == "effective_name_change" and item["event_date_iso"] == event_date:
                    item["verification_status"] = "conflicting"
                    item["verification_rationale"] = "Multiple effective names share the same CIN/date; primary filings must resolve the conflict."
                    item["conflict_group_id"] = group_id
                    counts["conflict_rows"] += 1
    counts["accepted_rows"] = sum(1 for x in output if x["verification_status"] in {"partial", "verified", "conflicting"})
    return output, counts


def run(input_path: Path, output_path: Path, *, source_title: str, source_url: str,
        source_published_date: str, source_vintage: str) -> dict[str, Any]:
    source_hash = sha256_file(input_path)
    with input_path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {"cin", "company_name", "event_type", "event_date"}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError("Missing required columns: " + ", ".join(sorted(missing)))
        rows = list(reader)
    retrieved = datetime.now(timezone.utc).isoformat(timespec="seconds")
    normalized, counts = normalize_rows(
        rows, source_sha256=source_hash, source_title=source_title,
        source_url=source_url, source_published_date=source_published_date,
        retrieved_at_utc=retrieved, source_vintage=source_vintage,
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        writer.writerows(normalized)
    return {"source_file_sha256": source_hash, "retrieved_at_utc": retrieved,
            "counts": counts, "output": str(output_path)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--source-title", required=True)
    parser.add_argument("--source-url", required=True)
    parser.add_argument("--source-published-date", default="")
    parser.add_argument("--source-vintage", required=True)
    args = parser.parse_args()
    result = run(args.input, args.output, source_title=args.source_title,
                 source_url=args.source_url, source_published_date=args.source_published_date,
                 source_vintage=args.source_vintage)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

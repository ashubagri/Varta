"""Strict structural validation for the 39 CSV registers used by the public Finder.

This checks file/schema integrity only. It does not validate the truth, freshness,
authority or legal meaning of any source record.
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FINDER = ROOT / "individual-wealth-finder.html"
EXPECTED_REGISTER_COUNT = 39


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def read_rows(path: Path):
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.reader(handle))
    except (OSError, csv.Error) as exc:
        fail(f"{path.relative_to(ROOT)} could not be parsed: {exc}")
    rows = [row for row in rows if row]
    if not rows:
        fail(f"{path.relative_to(ROOT)} is empty")
    header = rows[0]
    if any(not cell.strip() for cell in header):
        fail(f"{path.relative_to(ROOT)} has a blank header cell")
    if len(header) != len(set(header)):
        fail(f"{path.relative_to(ROOT)} has duplicate header names")
    width_errors = [
        (line_no, len(row))
        for line_no, row in enumerate(rows[1:], start=2)
        if len(row) != len(header)
    ]
    if width_errors:
        fail(
            f"{path.relative_to(ROOT)} row-width mismatch: "
            f"header={len(header)}, first errors={width_errors[:10]}"
        )
    seen = set()
    duplicates = []
    for line_no, row in enumerate(rows[1:], start=2):
        key = tuple(row)
        if key in seen:
            duplicates.append(line_no)
        seen.add(key)
    if duplicates:
        fail(f"{path.relative_to(ROOT)} duplicate full rows at lines {duplicates[:10]}")
    return header, rows[1:]


def url_list_is_valid(value: str) -> bool:
    parts = [part.strip() for part in value.split(";") if part.strip()]
    return bool(parts) and all(part.startswith(("https://", "http://")) for part in parts)


def main() -> None:
    html = FINDER.read_text(encoding="utf-8")
    configured = sorted(set(re.findall(
        r"data/forgotten-shareholders/[A-Za-z0-9_./-]+\.csv", html
    )))
    if len(configured) != EXPECTED_REGISTER_COUNT:
        fail(
            f"Finder config references {len(configured)} CSVs; "
            f"expected {EXPECTED_REGISTER_COUNT}"
        )

    total_rows = 0
    for relative in configured:
        path = ROOT / relative
        if not path.is_file():
            fail(f"configured register is missing: {relative}")
        _header, data = read_rows(path)
        total_rows += len(data)

    historical = ROOT / "data/forgotten-shareholders/historical-listing-evidence.csv"
    h_header, h_rows = read_rows(historical)
    if "evidence_id" not in h_header or "source_url" not in h_header:
        fail("historical-listing-evidence.csv is missing evidence_id/source_url")
    h_id = h_header.index("evidence_id")
    h_url = h_header.index("source_url")
    if len({row[h_id] for row in h_rows}) != len(h_rows):
        fail("historical-listing-evidence.csv contains duplicate evidence_id values")
    for line_no, row in enumerate(h_rows, start=2):
        if not url_list_is_valid(row[h_url]):
            fail(f"historical-listing-evidence.csv invalid source_url at line {line_no}")

    issuer = ROOT / "data/forgotten-shareholders/issuer-verification-register.csv"
    i_header, i_rows = read_rows(issuer)
    if "varta_id" not in i_header or "primary_source_urls" not in i_header:
        fail("issuer-verification-register.csv is missing varta_id/primary_source_urls")
    i_id = i_header.index("varta_id")
    i_url = i_header.index("primary_source_urls")
    if len({row[i_id] for row in i_rows}) != len(i_rows):
        fail("issuer-verification-register.csv contains duplicate varta_id values")
    for line_no, row in enumerate(i_rows, start=2):
        value = row[i_url].strip()
        if value and not url_list_is_valid(value):
            fail(f"issuer-verification-register.csv invalid primary_source_urls at line {line_no}")

    print(
        f"PASS: {len(configured)} configured Finder registers; "
        f"{total_rows} data rows; consistent row widths; no duplicate full rows; "
        f"historical listing URLs valid; issuer-verification primary URL fields valid."
    )


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Resolve VARTA's 70-company starter cohort against MCA's OGD Company Master API.

The API key is read only from DATA_GOV_IN_API_KEY. Never pass it on the command
line, commit it, or publish it. This performs exact-name lookups only; a zero
result is a manual-review lead, not proof that a company does not exist.
No investor/shareholder data is requested or exported.

Official catalogue: https://www.data.gov.in/catalog/company-master-data
Resource: Registrars of Companies (RoC)-wise Company Master Data
Resource ID: 4dbe5667-7b6b-41d7-82af-211562424d9a
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "data/forgotten-shareholders/sebi-vanishing-notice-1999.csv"
DEFAULT_OUTPUT = ROOT / "data/forgotten-shareholders/ogd-company-master-candidates.csv"
ENDPOINT = "https://api.data.gov.in/resource/4dbe5667-7b6b-41d7-82af-211562424d9a"
CATALOGUE = "https://www.data.gov.in/catalog/company-master-data"
FIELDS = (
    "CIN", "CompanyName", "CompanyROCcode", "CompanyCategory",
    "CompanySubCategory", "CompanyClass", "AuthorizedCapital",
    "PaidupCapital", "CompanyRegistrationdate_date", "Listingstatus",
    "CompanyStatus", "CompanyStateCode", "nic_code",
    "CompanyIndustrialClassification",
)
OUTPUT_FIELDS = (
    "varta_id", "sebi_notice_name", "matched_company_name", "cin",
    "company_status", "listing_status", "company_class", "company_category",
    "company_subcategory", "authorised_capital_inr", "paid_up_capital_inr",
    "registration_date", "roc", "state", "nic_code",
    "industrial_classification", "match_status", "source_catalogue",
    "source_resource_id",
)


def fetch_exact_name(name: str, api_key: str, timeout: int, retries: int) -> list[dict]:
    params = {
        "api-key": api_key,
        "format": "json",
        "limit": "100",
        "filters[CompanyName]": name,
    }
    url = ENDPOINT + "?" + urlencode(params)
    request = Request(url, headers={"Accept": "application/json", "User-Agent": "VARTA-OpenData-Resolver/1.0"})
    for attempt in range(retries + 1):
        try:
            with urlopen(request, timeout=timeout) as response:
                payload = json.loads(response.read().decode("utf-8"))
            if payload.get("status") not in (None, "ok"):
                raise RuntimeError(f"OGD API returned status={payload.get('status')!r}")
            records = payload.get("records", [])
            if not isinstance(records, list):
                raise RuntimeError("OGD API response did not contain a records array")
            return records
        except HTTPError as exc:
            if exc.code == 429 and attempt < retries:
                time.sleep(min(2 ** (attempt + 1), 30))
                continue
            if exc.code in (401, 403):
                raise RuntimeError("OGD rejected the API key. Check the free data.gov.in account key; do not paste it into chat.") from exc
            raise RuntimeError(f"OGD API HTTP {exc.code}") from exc
        except URLError as exc:
            if attempt < retries:
                time.sleep(min(2 ** (attempt + 1), 30))
                continue
            raise RuntimeError(f"Could not reach OGD API: {exc.reason}") from exc
    return []


def map_record(issuer: dict, record: dict, status: str) -> dict:
    return {
        "varta_id": issuer["varta_id"],
        "sebi_notice_name": issuer["company_name_as_published"],
        "matched_company_name": record.get("CompanyName", ""),
        "cin": record.get("CIN", ""),
        "company_status": record.get("CompanyStatus", ""),
        "listing_status": record.get("Listingstatus", ""),
        "company_class": record.get("CompanyClass", ""),
        "company_category": record.get("CompanyCategory", ""),
        "company_subcategory": record.get("CompanySubCategory", ""),
        "authorised_capital_inr": record.get("AuthorizedCapital", ""),
        "paid_up_capital_inr": record.get("PaidupCapital", ""),
        "registration_date": record.get("CompanyRegistrationdate_date", ""),
        "roc": record.get("CompanyROCcode", ""),
        "state": record.get("CompanyStateCode", ""),
        "nic_code": record.get("nic_code", ""),
        "industrial_classification": record.get("CompanyIndustrialClassification", ""),
        "match_status": status,
        "source_catalogue": CATALOGUE,
        "source_resource_id": "4dbe5667-7b6b-41d7-82af-211562424d9a",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--delay", type=float, default=0.25, help="seconds between exact-name requests")
    parser.add_argument("--timeout", type=int, default=30)
    parser.add_argument("--retries", type=int, default=4)
    args = parser.parse_args()

    api_key = os.environ.get("DATA_GOV_IN_API_KEY", "").strip()
    if not api_key:
        print("Missing DATA_GOV_IN_API_KEY. Register/sign in at data.gov.in and set the key as an environment variable. Do not commit or share it.", file=sys.stderr)
        return 2
    if not args.input.is_file():
        print(f"Input CSV not found: {args.input}", file=sys.stderr)
        return 2

    with args.input.open(encoding="utf-8-sig", newline="") as handle:
        issuers = list(csv.DictReader(handle))
    issuers = [row for row in issuers if row.get("varta_id") and row.get("company_name_as_published")]
    if not issuers:
        print("No VARTA issuer rows found in the input CSV.", file=sys.stderr)
        return 2

    output = []
    for index, issuer in enumerate(issuers, start=1):
        name = issuer["company_name_as_published"].strip()
        try:
            records = fetch_exact_name(name, api_key, args.timeout, args.retries)
        except Exception as exc:
            print(f"[{index}/{len(issuers)}] {issuer['varta_id']}: {exc}", file=sys.stderr)
            return 1
        if not records:
            output.append(map_record(issuer, {}, "No exact match — manual review required"))
        else:
            status = "Multiple exact-name records — manual CIN review" if len(records) > 1 else "Exact-name candidate — verify CIN and issuer identity"
            output.extend(map_record(issuer, record, status) for record in records)
        print(f"[{index}/{len(issuers)}] {issuer['varta_id']}: {len(records)} exact-name candidate(s)")
        if index < len(issuers) and args.delay > 0:
            time.sleep(args.delay)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        writer.writerows(output)
    print(f"Wrote {len(output)} candidate rows to {args.output}")
    print("Important: this is an exact-name identity lead list, not verified continuity, listing, IEPF status, share ownership, or claim entitlement.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

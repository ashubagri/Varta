#!/usr/bin/env python3
"""Resolve VARTA's 70-company starter cohort against MCA OGD Company Master Data.

Reads DATA_GOV_IN_API_KEY from the environment only. Exact-name matching is a
candidate generator, not proof of legal continuity, listing, ownership or entitlement.
Progress is checkpointed after every issuer so transient outages do not erase work.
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
RESOURCE_ID = "4dbe5667-7b6b-41d7-82af-211562424d9a"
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
        "api-key": api_key, "format": "json", "limit": "100",
        "filters[CompanyName]": name,
    }
    url = ENDPOINT + "?" + urlencode(params)
    request = Request(url, headers={
        "Accept": "application/json",
        "User-Agent": "VARTA-OpenData-Resolver/1.1",
    })
    last_error = "unknown API error"
    for attempt in range(retries + 1):
        try:
            with urlopen(request, timeout=timeout) as response:
                payload = json.loads(response.read().decode("utf-8"))
            if payload.get("status") not in (None, "ok"):
                message = str(payload.get("message") or payload.get("error") or payload.get("status"))
                if "key" in message.lower():
                    raise RuntimeError("OGD rejected the API key; verify the saved GitHub secret or local key.")
                raise RuntimeError(f"OGD API returned status: {message}")
            records = payload.get("records", [])
            if not isinstance(records, list):
                raise RuntimeError("OGD response did not contain a records array.")
            return records
        except HTTPError as exc:
            if exc.code in (401, 403):
                raise RuntimeError("OGD rejected the API key (HTTP 401/403).") from exc
            last_error = f"OGD API HTTP {exc.code}"
            if exc.code not in (408, 425, 429, 500, 502, 503, 504) or attempt >= retries:
                raise RuntimeError(last_error) from exc
        except (URLError, TimeoutError, OSError) as exc:
            last_error = f"OGD network/timeout error: {getattr(exc, 'reason', str(exc))}"
            if attempt >= retries:
                raise RuntimeError(last_error) from exc
        if attempt < retries:
            wait = min(2 ** attempt, 30)
            print(f"  retry {attempt + 1}/{retries} after {last_error}; waiting {wait}s", file=sys.stderr)
            time.sleep(wait)
    raise RuntimeError(last_error)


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
        "source_resource_id": RESOURCE_ID,
    }


def save_checkpoint(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--delay", type=float, default=0.75)
    parser.add_argument("--timeout", type=int, default=45)
    parser.add_argument("--retries", type=int, default=6)
    args = parser.parse_args()

    api_key = os.environ.get("DATA_GOV_IN_API_KEY", "").strip()
    if not api_key:
        print("Missing DATA_GOV_IN_API_KEY. Set it locally or as a private GitHub Actions secret.", file=sys.stderr)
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

    output: list[dict] = []
    errors = 0
    for index, issuer in enumerate(issuers, start=1):
        name = issuer["company_name_as_published"].strip()
        try:
            records = fetch_exact_name(name, api_key, args.timeout, args.retries)
            if not records:
                output.append(map_record(issuer, {}, "No exact match — manual review required"))
            else:
                status = ("Multiple exact-name records — manual CIN review"
                          if len(records) > 1 else
                          "Exact-name candidate — verify CIN and issuer identity")
                output.extend(map_record(issuer, record, status) for record in records)
            print(f"[{index}/{len(issuers)}] {issuer['varta_id']}: {len(records)} exact-name candidate(s)")
        except Exception as exc:
            errors += 1
            output.append(map_record(issuer, {}, f"API unavailable — retry/manual review: {exc}"))
            print(f"[{index}/{len(issuers)}] {issuer['varta_id']}: {exc}", file=sys.stderr)
        save_checkpoint(args.output, output)
        if index < len(issuers) and args.delay > 0:
            time.sleep(args.delay)

    print(f"Checkpoint saved: {args.output} ({len(output)} rows; {errors} API failures)")
    print("Attribution: Contains Ministry of Corporate Affairs Company Master Data, published on the Open Government Data Platform India under the Government Open Data License – India. MCA and OGD do not endorse VARTA.")
    print("No investor/shareholder data is requested. Candidate matches require independent CIN and historical-security review.")
    return 1 if errors == len(issuers) else 0


if __name__ == "__main__":
    raise SystemExit(main())

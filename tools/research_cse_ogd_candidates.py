#!/usr/bin/env python3
"""Resolve CSE 217-name notice cohort against MCA OGD; results are candidates only."""
from __future__ import annotations
import argparse, csv, json, os, sys, time
from pathlib import Path
from import_ogd_company_master import OGDRequestError, SYNC_META, SOURCE_DATA_CUTOFF_AS_PUBLISHED, fetch_exact_name, name_query_variants, preflight

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "data/forgotten-shareholders/cse-217-issuer-research-queue.csv"
DEFAULT_OUTPUT = ROOT / "data/forgotten-shareholders/cse-217-ogd-company-master-candidates.csv"
CATALOGUE = "https://www.data.gov.in/catalog/company-master-data"
RESOURCE_ID = "4dbe5667-7b6b-41d7-82af-211562424d9a"
OUTPUT_FIELDS = (
    "cse_research_id", "notice_date", "notice_reference", "notice_serial", "cse_scrip_code",
    "historical_company_name", "matched_company_name", "cin", "company_status", "listing_status",
    "company_class", "company_category", "company_subcategory", "authorised_capital_inr",
    "paid_up_capital_inr", "registration_date", "roc", "state", "nic_code",
    "industrial_classification", "match_status", "query_variant", "source_catalogue",
    "source_resource_id", "source_api_updated_at", "source_data_cutoff_as_published", "sync_observed_at_utc",
)

def set_output(name, value):
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        safe = " ".join(str(value).split()).replace("%", "%25").replace(":", "%3A").replace(",", "%2C")
        with open(path, "a", encoding="utf-8") as handle:
            handle.write(f"{name}={safe}\n")

def load_checkpoint(path):
    if not path.is_file():
        return []
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if tuple(reader.fieldnames or ()) != OUTPUT_FIELDS:
            raise ValueError(f"Candidate checkpoint schema does not match: {path}")
        return list(reader)

def save_checkpoint(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        writer.writerows(rows)

def completed_ids(rows):
    statuses = {}
    for row in rows:
        key = str(row.get("cse_research_id", "")).strip()
        if key:
            statuses.setdefault(key, []).append(str(row.get("match_status", "")))
    return {key for key, vals in statuses.items() if vals and not any(v.startswith("API unavailable") for v in vals)}

def failed_ids(rows):
    return {str(r.get("cse_research_id", "")).strip() for r in rows
            if str(r.get("cse_research_id", "")).strip()
            and str(r.get("match_status", "")).startswith("API unavailable")}

def map_candidate(issuer, record, status, variant=""):
    return {
        "cse_research_id": issuer.get("cse_research_id", ""),
        "notice_date": issuer.get("notice_date", ""),
        "notice_reference": issuer.get("notice_reference", ""),
        "notice_serial": issuer.get("notice_serial", ""),
        "cse_scrip_code": issuer.get("cse_scrip_code", ""),
        "historical_company_name": issuer.get("historical_company_name", ""),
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
        "match_status": status, "query_variant": variant,
        "source_catalogue": CATALOGUE, "source_resource_id": RESOURCE_ID,
        "source_api_updated_at": SYNC_META["source_api_updated_at"],\n        "source_data_cutoff_as_published": SOURCE_DATA_CUTOFF_AS_PUBLISHED,
        "sync_observed_at_utc": SYNC_META["sync_observed_at_utc"],
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--delay", type=float, default=1.5)
    parser.add_argument("--timeout", type=int, default=45)
    parser.add_argument("--preflight-timeout", type=int, default=120)
    parser.add_argument("--preflight-validated", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--preflight-only", action="store_true")
    parser.add_argument("--retries", type=int, default=3)
    parser.add_argument("--retry-base-delay", type=float, default=5.0)
    parser.add_argument("--max-consecutive-errors", type=int, default=3)
    args = parser.parse_args()
    api_key = os.environ.get("DATA_GOV_IN_API_KEY", "").strip()
    if not api_key:
        print("Missing DATA_GOV_IN_API_KEY; secret value is never printed.", file=sys.stderr)
        return 2
    if not args.preflight_validated:
        try:
            preflight(api_key, args.preflight_timeout, args.retries, args.retry_base_delay)
        except OGDRequestError as exc:
            set_output("detail", str(exc))
            print(f"OGD preflight failed; CSE cohort was not started: {exc}", file=sys.stderr)
            return 3
    if args.preflight_only:
        return 0
    if not args.input.is_file():
        print(f"CSE research queue not found: {args.input}", file=sys.stderr)
        return 2
    with args.input.open(encoding="utf-8-sig", newline="") as handle:
        issuers = [r for r in csv.DictReader(handle) if r.get("cse_research_id") and r.get("historical_company_name")]
    if not issuers:
        print("No CSE issuer rows found.", file=sys.stderr)
        return 2
    rows = load_checkpoint(args.output)
    failed = failed_ids(rows)
    completed = completed_ids(rows)
    rows = [r for r in rows if r.get("cse_research_id") not in failed]
    errors = processed = consecutive = 0
    for index, issuer in enumerate(issuers, start=1):
        issuer_id = issuer["cse_research_id"].strip()
        if issuer_id in completed:
            print(f"[{index}/{len(issuers)}] {issuer_id}: already checkpointed; skipped")
            continue
        processed += 1
        name = issuer["historical_company_name"].strip()
        variants = name_query_variants(name)
        found = {}
        try:
            for vi, variant in enumerate(variants):
                records = fetch_exact_name(variant, api_key, args.timeout, args.retries, args.retry_base_delay)
                for record in records:
                    cin = str(record.get("CIN", "")).strip()
                    key = cin or json.dumps(record, sort_keys=True, ensure_ascii=False)
                    found.setdefault(key, (record, variant))
                if found:
                    break
                if vi < len(variants) - 1 and args.delay > 0:
                    time.sleep(args.delay)
            if not found:
                rows.append(map_candidate(issuer, {}, "No match across conservative name variants — manual review required"))
            else:
                for record, variant in found.values():
                    exact = " ".join(variant.casefold().split()) == " ".join(name.casefold().split())
                    status = "Exact-name candidate — verify CIN and issuer identity" if exact else "Alias-variant candidate — manual legal-identity review required"
                    rows.append(map_candidate(issuer, record, status, variant))
            consecutive = 0
            completed.add(issuer_id)
            print(f"[{index}/{len(issuers)}] {issuer_id}: {len(found)} candidate(s)")
        except OGDRequestError as exc:
            errors += 1
            consecutive += 1
            rows.append(map_candidate(issuer, {}, f"API unavailable — manual review: {exc}"))
            print(f"[{index}/{len(issuers)}] {issuer_id}: {exc}", file=sys.stderr)
        save_checkpoint(args.output, rows)
        if consecutive >= args.max_consecutive_errors:
            print("Stopping after consecutive API failures; checkpoint preserved.", file=sys.stderr)
            break
        if index < len(issuers) and args.delay > 0:
            time.sleep(args.delay)
    counts = {
        "exact_name_candidate_rows": sum(r["match_status"].startswith("Exact-name candidate") for r in rows),
        "alias_candidate_rows": sum(r["match_status"].startswith("Alias-variant candidate") for r in rows),
        "no_match_rows": sum(r["match_status"].startswith("No match across") for r in rows),
        "api_error_rows": sum(r["match_status"].startswith("API unavailable") for r in rows),
    }
    print(f"Checkpoint saved: {args.output} ({len(rows)} rows; {errors} API failures this run)")
    print("CSE 217-name cohort is separate from the SEBI 70-name cohort.")
    print("OGD API updated_at metadata: " + (SYNC_META["source_api_updated_at"] or "not supplied"))\n    print("OGD resource-page data cutoff: " + SOURCE_DATA_CUTOFF_AS_PUBLISHED)
    print("No investor personal data is requested or exported.")
    print(json.dumps(counts, indent=2))
    set_output("processed_issuer_rows", processed)
    set_output("checkpointed_issuer_rows", len(completed))
    set_output("candidate_rows", len(rows))
    set_output("source_api_updated_at", SYNC_META["source_api_updated_at"] or "not supplied")\n    set_output("source_data_cutoff_as_published", SOURCE_DATA_CUTOFF_AS_PUBLISHED)
    for key, value in counts.items():
        set_output(key, value)
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())

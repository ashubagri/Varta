#!/usr/bin/env python3
"""Resolve VARTA's starter cohort against MCA OGD Company Master Data.

Exact-name results are candidates only, never proof of security continuity or
shareholder entitlement. API credentials are read from the environment only.
A short preflight runs before the cohort; transient outages fail fast and each
issuer result is checkpointed so completed work is not lost.
"""
from __future__ import annotations

import argparse
import csv
from email.utils import parsedate_to_datetime
import json
from datetime import datetime, timezone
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
    "industrial_classification", "match_status", "query_variant", "source_catalogue",
    "source_resource_id", "source_api_updated_at", "source_data_cutoff_as_published", "sync_observed_at_utc",
)
SOURCE_DATA_CUTOFF_AS_PUBLISHED = "2023-11-03"  # OGD resource page states data are up to this date; re-verify on each source review.
SYNC_META = {"source_api_updated_at": "", "sync_observed_at_utc": ""}


class OGDRequestError(RuntimeError):
    """A bounded API request failed."""


def request_records(params: dict[str, str], api_key: str, timeout: int,
                    retries: int, retry_base_delay: float = 5.0) -> list[dict]:
    query = {"api-key": api_key, "format": "json", **params}
    request = Request(ENDPOINT + "?" + urlencode(query), headers={
        "Accept": "application/json", "User-Agent": "Mozilla/5.0 (compatible; VARTA-OpenData-Resolver/1.3)",
    })
    for attempt in range(retries + 1):
        try:
            with urlopen(request, timeout=timeout) as response:
                payload = json.loads(response.read().decode("utf-8"))
            if payload.get("status") not in (None, "ok"):
                message = str(payload.get("message") or payload.get("error") or payload.get("status"))
                if "key" in message.lower():
                    raise OGDRequestError("OGD rejected the API key; check the saved GitHub secret.")
                raise OGDRequestError(f"OGD API returned status: {message}")
            if payload.get("updated_date") or payload.get("updated"):
                SYNC_META["source_api_updated_at"] = str(payload.get("updated_date") or payload.get("updated"))
            SYNC_META["sync_observed_at_utc"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
            records = payload.get("records", [])
            if not isinstance(records, list):
                raise OGDRequestError("OGD response did not contain a records array.")
            return records
        except HTTPError as exc:
            if exc.code in (401, 403):
                raise OGDRequestError(f"OGD rejected the API key (HTTP {exc.code}).") from exc
            retryable = exc.code in (408, 425, 429, 500, 502, 503, 504)
            error = f"OGD API HTTP {exc.code}"
            if not retryable or attempt >= retries:
                raise OGDRequestError(error) from exc
            if exc.code == 429:
                retry_after = (exc.headers.get("Retry-After") or "").strip()
                try:
                    wait = max(1, min(int(retry_after), 90))
                except ValueError:
                    try:
                        wait = max(1, min(int(parsedate_to_datetime(retry_after).timestamp() - time.time()), 90))
                    except (TypeError, ValueError, OverflowError):
                        wait = min(max(1.0, retry_base_delay) * (2 ** attempt), 90)
            else:
                wait = min(max(1.0, retry_base_delay) * (2 ** attempt), 60)
        except (URLError, TimeoutError, OSError, json.JSONDecodeError) as exc:
            error = f"OGD network/timeout/response error: {getattr(exc, 'reason', str(exc))}"
            if attempt >= retries:
                raise OGDRequestError(error) from exc
            wait = min(max(1.0, retry_base_delay) * (2 ** attempt), 60)
        if attempt < retries:
            print(f"  bounded retry {attempt + 1}/{retries} in {wait}s: {error}", file=sys.stderr)
            time.sleep(wait)
    raise OGDRequestError("OGD request failed after bounded retries")


def set_github_output(name: str, value: str) -> None:
    """Write a single-line, secret-safe GitHub Actions step output when available."""
    output_path = os.environ.get("GITHUB_OUTPUT")
    if not output_path:
        return
    safe_value = " ".join(str(value).split()).replace("%", "%25").replace(":", "%3A").replace(",", "%2C")
    with open(output_path, "a", encoding="utf-8") as handle:
        handle.write(f"{name}={safe_value}\n")


def preflight(api_key: str, timeout: int, retries: int, retry_base_delay: float = 5.0) -> None:
    # Tiny request against the exact resource and same API key; no cohort loop.
    request_records({"limit": "1"}, api_key, timeout, retries, retry_base_delay)
    print("OGD preflight passed: resource returned a valid records response.")
    set_github_output("detail", "Authenticated OGD request returned a valid records response.")
    set_github_output("source_api_updated_at", SYNC_META["source_api_updated_at"] or "not supplied by API")


def name_query_variants(name: str) -> list[str]:
    """Generate conservative name variants; variant hits are never identity proof."""
    base = " ".join(name.replace("&", " AND ").split())
    expanded = base.replace(" LTD.", " LIMITED").replace(" LTD", " LIMITED")
    candidates = [name, base, expanded,
                  " ".join(expanded.replace(".", " ").replace(",", " ").split())]
    seen: set[str] = set()
    result: list[str] = []
    for candidate in candidates:
        key = candidate.casefold()
        if candidate and key not in seen:
            seen.add(key)
            result.append(candidate)
    return result


def fetch_exact_name(name: str, api_key: str, timeout: int, retries: int,
                     retry_base_delay: float = 5.0) -> list[dict]:
    return request_records({"limit": "100", "filters[CompanyName]": name},
                           api_key, timeout, retries, retry_base_delay)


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
        "query_variant": issuer.get("_query_variant", ""),
        "source_catalogue": CATALOGUE,
        "source_resource_id": RESOURCE_ID,
        "source_api_updated_at": SYNC_META["source_api_updated_at"],
        "source_data_cutoff_as_published": SOURCE_DATA_CUTOFF_AS_PUBLISHED,
        "sync_observed_at_utc": SYNC_META["sync_observed_at_utc"],
    }


def save_checkpoint(path: Path, rows: list[dict]) -> None:
    """Atomically replace the checkpoint so interruption cannot leave a truncated CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    try:
        with temporary.open("w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=OUTPUT_FIELDS)
            writer.writeheader()
            writer.writerows(rows)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()

def load_checkpoint(path: Path) -> list[dict]:
    """Load a prior candidate checkpoint without treating API errors as completed work."""
    if not path.is_file():
        return []
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if tuple(reader.fieldnames or ()) != OUTPUT_FIELDS:
            raise ValueError(f"Checkpoint schema does not match expected fields: {path}")
        return list(reader)


def checkpointed_issuer_ids(rows: list[dict]) -> set[str]:
    """Return issuers with a completed candidate/no-match result; API failures remain retryable."""
    statuses: dict[str, list[str]] = {}
    for row in rows:
        issuer_id = str(row.get("varta_id", "")).strip()
        if issuer_id:
            statuses.setdefault(issuer_id, []).append(str(row.get("match_status", "")))
    return {
        issuer_id for issuer_id, values in statuses.items()
        if values and not any(value.startswith("API unavailable") for value in values)
    }


def failed_checkpoint_issuer_ids(rows: list[dict]) -> set[str]:
    """Return issuer IDs whose last checkpoint contains an API failure."""
    return {
        str(row.get("varta_id", "")).strip()
        for row in rows
        if str(row.get("varta_id", "")).strip()
        and str(row.get("match_status", "")).startswith("API unavailable")
    }



def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--delay", type=float, default=3.0)
    parser.add_argument("--timeout", type=int, default=12)
    parser.add_argument("--preflight-timeout", type=int, default=120)
    parser.add_argument("--preflight-validated", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--retries", type=int, default=0)
    parser.add_argument("--retry-base-delay", type=float, default=5.0)
    parser.add_argument("--max-consecutive-errors", type=int, default=3)
    parser.add_argument("--preflight-only", action="store_true")
    parser.add_argument("--refresh-existing", action="store_true", help="Re-query all cohort issuers; retain prior candidate rows if a refresh request fails.")
    args = parser.parse_args()

    api_key = os.environ.get("DATA_GOV_IN_API_KEY", "").strip()
    if not api_key:
        print("Missing DATA_GOV_IN_API_KEY; secret value is never printed.", file=sys.stderr)
        return 2
    if not args.preflight_validated:
        try:
            preflight(api_key, args.preflight_timeout, args.retries, args.retry_base_delay)
        except OGDRequestError as exc:
            set_github_output("detail", str(exc))
            print(f"OGD preflight failed; cohort was not started: {exc}", file=sys.stderr)
            return 3
    if args.preflight_only:
        return 0

    if not args.input.is_file():
        print(f"Input CSV not found: {args.input}", file=sys.stderr)
        return 2
    with args.input.open(encoding="utf-8-sig", newline="") as handle:
        issuers = [r for r in csv.DictReader(handle)
                   if r.get("varta_id") and r.get("company_name_as_published")]
    if not issuers:
        print("No VARTA issuer rows found.", file=sys.stderr)
        return 2

    output = load_checkpoint(args.output)
    failed_ids = failed_checkpoint_issuer_ids(output)
    completed_ids = set() if args.refresh_existing else checkpointed_issuer_ids(output)
    # In normal scheduled mode, retry only failed issuer IDs and preserve completed
    # candidates. A manual refresh re-queries every issuer without discarding its
    # last good candidate rows until that issuer's replacement response succeeds.
    if not args.refresh_existing:
        output = [row for row in output if row.get("varta_id") not in failed_ids]
    errors = 0
    processed_issuers = 0
    consecutive_errors = 0
    for index, issuer in enumerate(issuers, start=1):
        issuer_id = issuer["varta_id"]
        if issuer_id in completed_ids:
            print(f"[{index}/{len(issuers)}] {issuer_id}: already checkpointed; skipped")
            continue
        processed_issuers += 1
        name = issuer["company_name_as_published"].strip()
        try:
            found: dict[str, tuple[dict, str]] = {}
            variants = name_query_variants(name)
            # Query the exact SEBI-notice spelling first. Only spend extra
            # API calls on conservative variants when the exact query is empty.
            # OGD CompanyName filters are exact/case-sensitive, so querying every
            # variant for every issuer wastes requests and makes the job needlessly slow.
            variants_to_query = variants[:1]
            for variant in variants_to_query:
                records = fetch_exact_name(variant, api_key, args.timeout, args.retries, args.retry_base_delay)
                for record in records:
                    cin = str(record.get("CIN", "")).strip()
                    key = cin or json.dumps(record, sort_keys=True, ensure_ascii=False)
                    found.setdefault(key, (record, variant))
            if not found:
                variants_to_query = variants[1:]
                for variant in variants_to_query:
                    records = fetch_exact_name(variant, api_key, args.timeout, args.retries)
                    for record in records:
                        cin = str(record.get("CIN", "")).strip()
                        key = cin or json.dumps(record, sort_keys=True, ensure_ascii=False)
                        found.setdefault(key, (record, variant))
                    if args.delay > 0 and variant != variants[-1]:
                        time.sleep(args.delay)
            # Replace this issuer's previous rows only after all name-variant
            # requests completed successfully. A failed refresh keeps last-good rows.
            output = [row for row in output if row.get("varta_id") != issuer_id]
            if not found:
                output.append(map_record(issuer, {}, "No match across conservative name variants — manual review required"))
            else:
                for record, variant in found.values():
                    candidate = dict(issuer, _query_variant=variant)
                    exact = " ".join(variant.casefold().split()) == " ".join(name.casefold().split())
                    status = ("Exact-name candidate — verify CIN and issuer identity" if exact
                              else "Alias-variant candidate — manual legal-identity review required")
                    output.append(map_record(candidate, record, status))
            consecutive_errors = 0
            completed_ids.add(issuer_id)
            print(f"[{index}/{len(issuers)}] {issuer_id}: {len(found)} distinct MCA candidate(s) from {len(variants)} query variants")
        except OGDRequestError as exc:
            errors += 1
            consecutive_errors += 1
            output.append(map_record(issuer, {}, f"API unavailable — manual review: {exc}"))
            print(f"[{index}/{len(issuers)}] {issuer['varta_id']}: {exc}", file=sys.stderr)
        save_checkpoint(args.output, output)
        if consecutive_errors >= args.max_consecutive_errors:
            print(f"Stopping early after {consecutive_errors} consecutive API failures; checkpoint preserved.",
                  file=sys.stderr)
            break
        if index < len(issuers) and args.delay > 0:
            time.sleep(args.delay)

    print(f"Checkpoint saved: {args.output} ({len(output)} rows; {errors} API failures)")
    print("OGD API updated_at metadata: " + (SYNC_META["source_api_updated_at"] or "not supplied by API"))
    print("OGD resource-page data cutoff: " + SOURCE_DATA_CUTOFF_AS_PUBLISHED)
    print("Sync observed UTC: " + SYNC_META["sync_observed_at_utc"])
    print("Attribution: Contains Ministry of Corporate Affairs Company Master Data, published on OGD India under the Government Open Data License – India. MCA and OGD do not endorse VARTA.")
    print("No shareholder personal data is requested. Candidate matches require independent CIN and historical-security review.")
    if errors:
        detail = (f"Processed {processed_issuers} issuer rows this run; "
                  f"{len(completed_ids)} of {len(issuers)} checkpointed; "
                  f"{errors} API failures; partial candidate checkpoint saved.")
        set_github_output("import_detail", detail)
        set_github_output("processed_issuer_rows", str(processed_issuers))
        set_github_output("checkpointed_issuer_rows", str(len(completed_ids)))
    else:
        detail = (f"Processed {processed_issuers} issuer rows this run; "
                  f"{len(completed_ids)} of {len(issuers)} checkpointed; candidate register refreshed.")
        set_github_output("import_detail", detail)
        set_github_output("processed_issuer_rows", str(processed_issuers))
        set_github_output("checkpointed_issuer_rows", str(len(completed_ids)))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

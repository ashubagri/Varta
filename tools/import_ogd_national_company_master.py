#!/usr/bin/env python3
"""Resumable, privacy-minimised national MCA OGD Company Master importer.

The source is the official RoC-wise Company Master OGD resource. This importer
is separate from the 70-name SEBI cohort resolver. It writes one gzip CSV page
per offset and an atomic manifest; it never stores registered-office addresses
or unexpected fields. API credentials are read only from the environment.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import http.client
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

RESOURCE_ID = "4dbe5667-7b6b-41d7-82af-211562424d9a"
ENDPOINT = f"https://api.data.gov.in/resource/{RESOURCE_ID}"
CATALOGUE = "https://data.gov.in/catalog/company-master-data"
RESOURCE_URL = "https://data.gov.in/resource/registrars-companies-roc-wise-company-master-data"
PUBLISHED_DATA_CUTOFF = "2023-11-03"
SAFE_FIELDS = (
    "CIN", "CompanyName", "CompanyROCcode", "CompanyCategory",
    "CompanySubCategory", "CompanyClass", "AuthorizedCapital",
    "PaidupCapital", "CompanyRegistrationdate_date", "Listingstatus",
    "CompanyStatus", "CompanyStateCode", "nic_code",
    "CompanyIndustrialClassification",
)
REQUIRED_FIELDS = {"CIN", "CompanyName"}


class ImportErrorSafe(RuntimeError):
    pass


def utcnow() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def atomic_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8") as f:
        json.dump(value, f, indent=2, ensure_ascii=False)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def request_page(offset: int, limit: int, key: str, timeout: int,
                 retries: int, base_delay: float) -> tuple[dict, bytes]:
    params = {"api-key": key, "format": "json", "offset": str(offset), "limit": str(limit)}
    url = ENDPOINT + "?" + urlencode(params)
    req = Request(url, headers={"Accept": "application/json",
                                "User-Agent": "VARTA-National-MCA-Importer/1.0"})
    for attempt in range(retries + 1):
        try:
            with urlopen(req, timeout=timeout) as response:
                raw = response.read()
            payload = json.loads(raw.decode("utf-8"))
            if not isinstance(payload, dict) or payload.get("status") not in (None, "ok"):
                raise ImportErrorSafe("OGD returned an unsuccessful or malformed response.")
            records = payload.get("records")
            if not isinstance(records, list):
                raise ImportErrorSafe("OGD response has no records array.")
            return payload, raw
        except HTTPError as exc:
            if exc.code in (401, 403):
                raise ImportErrorSafe(f"OGD authentication/access denied (HTTP {exc.code}).") from exc
            if exc.code not in (408, 425, 429, 500, 502, 503, 504) or attempt >= retries:
                raise ImportErrorSafe(f"OGD HTTP request failed (HTTP {exc.code}).") from exc
            wait = min(base_delay * (2 ** attempt), 120)
            retry_after = exc.headers.get("Retry-After")
            if retry_after and retry_after.isdigit():
                wait = min(max(1, int(retry_after)), 120)
        except (URLError, TimeoutError, OSError, http.client.IncompleteRead, json.JSONDecodeError) as exc:
            if attempt >= retries:
                raise ImportErrorSafe(f"OGD network/response failure: {type(exc).__name__}.") from exc
            wait = min(base_delay * (2 ** attempt), 120)
        print(f"Retrying request after {wait:.0f}s (attempt {attempt + 1}/{retries}).",
              file=sys.stderr)
        time.sleep(wait)
    raise ImportErrorSafe("OGD request exhausted retries.")


def write_page(path: Path, records: list[dict]) -> tuple[str, int, int]:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("wb") as raw_file:
        with gzip.GzipFile(fileobj=raw_file, mode="wb", mtime=0) as gz:
            import io
            text = io.TextIOWrapper(gz, encoding="utf-8", newline="", write_through=True)
            writer = csv.DictWriter(text, fieldnames=SAFE_FIELDS, extrasaction="ignore")
            writer.writeheader()
            for record in records:
                writer.writerow({field: record.get(field, "") for field in SAFE_FIELDS})
            text.flush()
            text.detach()
        raw_file.flush()
        os.fsync(raw_file.fileno())
    os.replace(tmp, path)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    return digest, path.stat().st_size, sum(not str(r.get("CIN", "")).strip() for r in records)


def load_manifest(path: Path, page_dir: Path, expected_page_size: int) -> dict:
    if path.exists():
        manifest = json.loads(path.read_text(encoding="utf-8"))
        if manifest.get("resource_id") != RESOURCE_ID:
            raise ImportErrorSafe("Resume manifest belongs to a different OGD resource.")
        if manifest.get("page_size") != expected_page_size:
            raise ImportErrorSafe("Resume page size differs from the saved manifest.")
        if manifest.get("status") == "complete":
            raise ImportErrorSafe("This snapshot is already complete; choose a new output directory.")
        for page in manifest.get("pages", []):
            f = page_dir / page["file"]
            # Current snapshots write csv_gzip_sha256. Accept the earlier
            # sha256 key as a backward-compatible alias for existing manifests.
            expected_sha = page.get("csv_gzip_sha256") or page.get("sha256")
            if not expected_sha:
                raise ImportErrorSafe(f"Resume manifest has no page hash: {page['file']}")
            if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest() != expected_sha:
                raise ImportErrorSafe(f"Verified page is missing or has a hash mismatch: {page['file']}")
        return manifest
    return {
        "snapshot_id": datetime.now(timezone.utc).strftime("mca-company-master-%Y%m%dT%H%M%SZ"),
        "source": "Ministry of Corporate Affairs via data.gov.in OGD",
        "catalogue_url": CATALOGUE, "resource_url": RESOURCE_URL,
        "endpoint": ENDPOINT, "resource_id": RESOURCE_ID,
        "source_data_cutoff_as_published": PUBLISHED_DATA_CUTOFF,
        "catalogue_updated_on_as_observed": None,
        "retrieved_started_at_utc": utcnow(), "retrieved_completed_at_utc": None,
        "page_size": expected_page_size, "api_total": None, "next_offset": 0,
        "pages": [], "schema_fields": None, "status": "in_progress",
        "privacy": "Only allowlisted corporate fields are written; registered-office address and unexpected fields are excluded.",
        "interpretation": "MCA company master does not prove historical exchange listing, security continuity, IEPF filing or shareholder entitlement."
    }


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output-dir", type=Path, default=Path("artifacts/mca-national-company-master"))
    p.add_argument("--page-size", type=int, default=5000)
    p.add_argument("--max-pages", type=int, default=0, help="0 means continue to the source-reported total.")
    p.add_argument("--timeout", type=int, default=60)
    p.add_argument("--retries", type=int, default=5)
    p.add_argument("--retry-base-delay", type=float, default=5)
    p.add_argument("--delay", type=float, default=1)
    p.add_argument("--probe-only", action="store_true")
    args = p.parse_args()
    if not 1 <= args.page_size <= 10000 or args.max_pages < 0:
        p.error("page-size must be 1..10000 and max-pages must be >= 0.")
    key = os.environ.get("DATA_GOV_IN_API_KEY", "").strip()
    if not key:
        print("Missing DATA_GOV_IN_API_KEY secret; key value is never printed.", file=sys.stderr)
        return 2

    out = args.output_dir
    pages_dir = out / "pages"
    manifest_path = out / "manifest.json"
    try:
        manifest = load_manifest(manifest_path, pages_dir, args.page_size)
        offset = int(manifest["next_offset"])
        payload, raw = request_page(offset, args.page_size, key, args.timeout,
                                    args.retries, args.retry_base_delay)
        records = payload["records"]
        total = payload.get("total")
        if total is None:
            raise ImportErrorSafe("OGD response omitted 'total'; cannot prove national completeness.")
        total = int(total)
        if total < 0 or offset > total or len(records) > args.page_size:
            raise ImportErrorSafe("OGD returned impossible total/offset/page-count metadata.")
        fields = [x.get("name") for x in payload.get("field", []) if isinstance(x, dict)]
        if not fields and records:
            fields = list(records[0].keys())
        if not REQUIRED_FIELDS.issubset(set(fields or records[0].keys() if records else fields)):
            raise ImportErrorSafe("OGD schema lacks required CIN and CompanyName fields.")
        if manifest["api_total"] is not None and int(manifest["api_total"]) != total:
            manifest["status"] = "source_changed"
            atomic_json(manifest_path, manifest)
            raise ImportErrorSafe("OGD total changed during snapshot; start a new snapshot.")
        if manifest["schema_fields"] is not None and manifest["schema_fields"] != fields:
            raise ImportErrorSafe("OGD schema changed during snapshot.")
        manifest["api_total"] = total
        manifest["schema_fields"] = fields
        if args.probe_only:
            manifest["last_probe"] = {"offset": offset, "requested_limit": args.page_size,
                                      "returned_count": len(records), "api_total": total,
                                      "raw_response_sha256": hashlib.sha256(raw).hexdigest(),
                                      "observed_at_utc": utcnow()}
            manifest["status"] = "probe_only"
            atomic_json(manifest_path, manifest)
            print(json.dumps(manifest["last_probe"], indent=2))
            return 0

        page_count = 0
        while True:
            if not records:
                if offset < total:
                    raise ImportErrorSafe("OGD returned an empty page before the reported total.")
                break
            if offset != manifest["next_offset"]:
                raise ImportErrorSafe("Page offset does not match the next expected offset.")
            page_name = f"page-{offset:012d}.csv.gz"
            digest, size, blank_cin = write_page(pages_dir / page_name, records)
            entry = {
                "offset": offset, "requested_limit": args.page_size,
                "returned_count": len(records), "raw_response_sha256": hashlib.sha256(raw).hexdigest(),
                "csv_gzip_sha256": digest, "csv_gzip_bytes": size,
                "blank_cin_rows": blank_cin, "file": page_name, "retrieved_at_utc": utcnow()
            }
            manifest["pages"].append(entry)
            offset += len(records)
            manifest["next_offset"] = offset
            manifest["status"] = "complete" if offset >= total else "in_progress"
            atomic_json(manifest_path, manifest)
            page_count += 1
            print(f"Verified page offset={entry['offset']} rows={entry['returned_count']} next={offset}/{total}")
            if offset >= total or (args.max_pages and page_count >= args.max_pages):
                break
            time.sleep(max(0, args.delay))
            payload, raw = request_page(offset, args.page_size, key, args.timeout,
                                        args.retries, args.retry_base_delay)
            records = payload["records"]
            if int(payload.get("total", -1)) != total:
                manifest["status"] = "source_changed"
                atomic_json(manifest_path, manifest)
                raise ImportErrorSafe("OGD total changed during snapshot.")
            next_fields = [x.get("name") for x in payload.get("field", []) if isinstance(x, dict)]
            if next_fields and next_fields != fields:
                raise ImportErrorSafe("OGD schema changed between pages.")
        if manifest["next_offset"] >= total:
            if manifest["next_offset"] != total:
                raise ImportErrorSafe("Final offset exceeds source-reported total; snapshot is invalid.")
            manifest["status"] = "complete"
            manifest["retrieved_completed_at_utc"] = utcnow()
        atomic_json(manifest_path, manifest)
        print(f"Snapshot status={manifest['status']} rows={manifest['next_offset']} total={total}")
        return 0
    except (ImportErrorSafe, ValueError, KeyError, OSError) as exc:
        print(f"National MCA import stopped safely: {exc}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    raise SystemExit(main())

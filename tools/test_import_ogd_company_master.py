"""Offline tests for the OGD company-master resolver; no network or API key needed."""
import json
import unittest
from pathlib import Path
from urllib.error import URLError
from unittest.mock import patch
from urllib.parse import urlparse, parse_qs

from import_ogd_company_master import (ENDPOINT, OUTPUT_FIELDS, SYNC_META, SOURCE_DATA_CUTOFF_AS_PUBLISHED, checkpointed_issuer_ids,
    failed_checkpoint_issuer_ids, fetch_exact_name, load_checkpoint, map_record, request_records)


class FakeResponse:
    def __init__(self, payload):
        self.payload = json.dumps(payload).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False

    def read(self):
        return self.payload


class OGDResolverTests(unittest.TestCase):
    def test_uses_official_resource_api_endpoint(self):
        self.assertEqual(ENDPOINT, "https://api.data.gov.in/resource/4dbe5667-7b6b-41d7-82af-211562424d9a")

    def test_map_record_keeps_company_identity_fields_and_not_personal_data(self):
        issuer = {"varta_id": "VFS-0001", "company_name_as_published": "EXAMPLE LTD."}
        record = {
            "CIN": "L12345RJ2000PLC012345",
            "CompanyName": "EXAMPLE LIMITED",
            "CompanyStatus": "Active",
            "Listingstatus": "Listed",
            "CompanyClass": "Public",
            "CompanyCategory": "Company limited by Shares",
            "CompanySubCategory": "Non-govt company",
            "AuthorizedCapital": "1000000",
            "PaidupCapital": "500000",
            "CompanyRegistrationdate_date": "2000-01-01",
            "CompanyROCcode": "RoC-Jaipur",
            "CompanyStateCode": "Rajasthan",
            "nic_code": "12345",
            "CompanyIndustrialClassification": "Example",
            "Registered_Office_Address": "must not be exported",
            "DirectorName": "must not be exported",
        }
        result = map_record(issuer, record, "candidate")
        self.assertEqual(result["cin"], "L12345RJ2000PLC012345")
        self.assertEqual(result["matched_company_name"], "EXAMPLE LIMITED")
        self.assertNotIn("Registered_Office_Address", result)
        self.assertNotIn("DirectorName", result)
        self.assertEqual(result["match_status"], "candidate")

    @patch("import_ogd_company_master.request_records")
    def test_preflight_uses_configured_timeout_and_retry_budget(self, mocked_request):
        from import_ogd_company_master import preflight
        mocked_request.return_value = [{"CIN": "L12345RJ2000PLC012345"}]
        preflight("test-key", timeout=120, retries=3)
        mocked_request.assert_called_once_with({"limit": "1"}, "test-key", 120, 3, 5.0)

    def test_transient_network_errors_use_exponential_backoff(self):
        with patch("import_ogd_company_master.urlopen") as mocked_urlopen, patch("import_ogd_company_master.time.sleep") as mocked_sleep:
            mocked_urlopen.side_effect = [
                URLError("connection refused"),
                URLError("timed out"),
                FakeResponse({"status": "ok", "records": []}),
            ]
            records = request_records({"limit": "1"}, "test-key", timeout=5, retries=2, retry_base_delay=5)
        self.assertEqual(records, [])
        self.assertEqual([call.args[0] for call in mocked_sleep.call_args_list], [5, 10])

    def test_resume_skips_completed_issuers_and_retries_only_api_failures(self):
        rows = [
            {"varta_id": "VFS-0001", "match_status": "Exact-name candidate"},
            {"varta_id": "VFS-0002", "match_status": "No match across conservative name variants"},
            {"varta_id": "VFS-0003", "match_status": "API unavailable — manual review"},
        ]
        self.assertEqual(checkpointed_issuer_ids(rows), {"VFS-0001", "VFS-0002"})
        self.assertEqual(failed_checkpoint_issuer_ids(rows), {"VFS-0003"})

    def test_checkpoint_write_is_atomic_and_leaves_valid_csv(self):
        import tempfile
        import csv
        from import_ogd_company_master import save_checkpoint
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "checkpoint.csv"
            row = {field: "" for field in OUTPUT_FIELDS}
            row.update({"varta_id": "VFS-0001", "match_status": "Exact-name candidate"})
            save_checkpoint(path, [row])
            with path.open(encoding="utf-8-sig", newline="") as handle:
                saved = list(csv.DictReader(handle))
            self.assertEqual(len(saved), 1)
            self.assertEqual(saved[0]["varta_id"], "VFS-0001")
            self.assertFalse(path.with_name(path.name + ".tmp").exists())

    def test_load_checkpoint_preserves_existing_candidate_rows(self):
        import tempfile
        import csv
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "checkpoint.csv"
            row = {field: "" for field in OUTPUT_FIELDS}
            row.update({"varta_id": "VFS-0001", "match_status": "Exact-name candidate"})
            with path.open("w", encoding="utf-8-sig", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=OUTPUT_FIELDS)
                writer.writeheader()
                writer.writerow(row)
            loaded = load_checkpoint(path)
        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded[0]["varta_id"], "VFS-0001")

    def test_load_checkpoint_rejects_unexpected_schema(self):
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "checkpoint.csv"
            path.write_text("wrong,header\\n1,2\\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_checkpoint(path)

    def test_sync_workflow_commits_partial_candidates_and_status_together(self):
        root = Path(__file__).resolve().parents[1]
        workflow = (root / ".github/workflows/ogd-company-master-sync.yml").read_text(encoding="utf-8")
        self.assertIn("name: Commit OGD checkpoint with race-safe row reconciliation", workflow)
        self.assertIn('git add "$candidate" "$status"', workflow)
        self.assertIn("git fetch origin main", workflow)
        self.assertIn("git push origin HEAD:main", workflow)
        self.assertIn("candidate_checkpoint_state", workflow)
        self.assertNotIn("name: Commit refreshed issuer-level candidates", workflow)

    def test_ogd_workflow_does_not_report_checkpoint_noop_as_a_fresh_sync(self):
        root = Path(__file__).resolve().parents[1]
        workflow = (root / ".github/workflows/ogd-company-master-sync.yml").read_text(encoding="utf-8")
        self.assertIn("success_noop_all_issuers_checkpointed", workflow)
        self.assertIn("refresh_cohort:", workflow)
        self.assertIn("--refresh-existing", workflow)
        self.assertIn("last_run_noop_reason", workflow)
        self.assertIn('api_error_rows = sum(value.startswith("API unavailable") for value in statuses)', workflow)
        self.assertIn('exact_candidate_rows = sum(value.startswith("Exact-name candidate") for value in statuses)', workflow)
        self.assertIn('alias_candidate_rows = sum(value.startswith("Alias-variant candidate") for value in statuses)', workflow)
        self.assertIn('no_match_rows = sum(value.startswith("No match across") for value in statuses)', workflow)
        self.assertIn('now if status == "success" and processed_rows > 0', workflow)

    def test_mca_research_workflow_is_manual_only_to_prevent_duplicate_api_load(self):
        root = Path(__file__).resolve().parents[1]
        workflow = (root / ".github/workflows/mca-ogd-issuer-research.yml").read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", workflow)
        self.assertNotIn("\n  push:\n", workflow)
    @patch("import_ogd_company_master.urlopen")
    def test_fetch_uses_exact_company_name_filter(self, mocked_urlopen):
        mocked_urlopen.return_value = FakeResponse({"status": "ok", "records": [{"CIN": "L12345RJ2000PLC012345"}]})
        records = fetch_exact_name("EXAMPLE LTD.", "test-key", timeout=5, retries=0)
        self.assertEqual(len(records), 1)
        request = mocked_urlopen.call_args.args[0]
        query = parse_qs(urlparse(request.full_url).query)
        self.assertEqual(query["filters[CompanyName]"], ["EXAMPLE LTD."])
        self.assertEqual(query["api-key"], ["test-key"])
        self.assertEqual(query["format"], ["json"])

    @patch("import_ogd_company_master.urlopen")
    def test_empty_result_is_returned_as_empty_list(self, mocked_urlopen):
        mocked_urlopen.return_value = FakeResponse({"status": "ok", "records": []})
        self.assertEqual(fetch_exact_name("NOT FOUND LTD.", "test-key", timeout=5, retries=0), [])

    @patch("import_ogd_company_master.urlopen")
    def test_records_api_updated_metadata_separately_from_resource_data_cutoff(self, mocked_urlopen):
        mocked_urlopen.return_value = FakeResponse({
            "status": "ok",
            "updated_date": "2026-10-13",
            "total": "3738721",
            "records": [{"CIN": "L12345RJ2000PLC012345"}],
        })
        SYNC_META["source_api_updated_at"] = ""
        SYNC_META["sync_observed_at_utc"] = ""
        records = request_records({"limit": "1"}, "test-key", timeout=5, retries=0)
        self.assertEqual(len(records), 1)
        self.assertEqual(SYNC_META["source_api_updated_at"], "2026-10-13")
        self.assertEqual(SOURCE_DATA_CUTOFF_AS_PUBLISHED, "2023-11-03")
        self.assertTrue(SYNC_META["sync_observed_at_utc"].endswith("+00:00"))

    @patch("import_ogd_company_master.urlopen")
    def test_missing_api_updated_metadata_stays_blank(self, mocked_urlopen):
        mocked_urlopen.return_value = FakeResponse({"status": "ok", "records": []})
        SYNC_META["source_api_updated_at"] = ""
        SYNC_META["sync_observed_at_utc"] = ""
        request_records({"limit": "1"}, "test-key", timeout=5, retries=0)
        self.assertEqual(SYNC_META["source_api_updated_at"], "")
        self.assertTrue(SYNC_META["sync_observed_at_utc"])


if __name__ == "__main__":
    unittest.main()

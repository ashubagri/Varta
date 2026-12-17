"""Offline tests for the OGD company-master resolver; no network or API key needed."""
import json
import unittest
from unittest.mock import patch
from urllib.parse import urlparse, parse_qs

from import_ogd_company_master import ENDPOINT, SYNC_META, fetch_exact_name, map_record, request_records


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
        mocked_request.assert_called_once_with({"limit": "1"}, "test-key", 120, 3)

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
    def test_records_official_dataset_vintage_separately_from_retrieval_time(self, mocked_urlopen):
        mocked_urlopen.return_value = FakeResponse({
            "status": "ok",
            "updated_date": "2026-10-13",
            "total": "3738721",
            "records": [{"CIN": "L12345RJ2000PLC012345"}],
        })
        SYNC_META["source_dataset_date"] = ""
        SYNC_META["sync_observed_at_utc"] = ""
        records = request_records({"limit": "1"}, "test-key", timeout=5, retries=0)
        self.assertEqual(len(records), 1)
        self.assertEqual(SYNC_META["source_dataset_date"], "2026-10-13")
        self.assertTrue(SYNC_META["sync_observed_at_utc"].endswith("+00:00"))

    @patch("import_ogd_company_master.urlopen")
    def test_missing_source_vintage_is_not_filled_from_catalogue_date(self, mocked_urlopen):
        mocked_urlopen.return_value = FakeResponse({"status": "ok", "records": []})
        SYNC_META["source_dataset_date"] = ""
        SYNC_META["sync_observed_at_utc"] = ""
        request_records({"limit": "1"}, "test-key", timeout=5, retries=0)
        self.assertEqual(SYNC_META["source_dataset_date"], "")
        self.assertTrue(SYNC_META["sync_observed_at_utc"])


if __name__ == "__main__":
    unittest.main()

"""Offline tests for the CSE-to-MCA OGD candidate resolver."""
import csv
import tempfile
import unittest
from pathlib import Path
from research_cse_ogd_candidates import OUTPUT_FIELDS, completed_ids, failed_ids, load_checkpoint, map_candidate, save_checkpoint
from import_ogd_company_master import SYNC_META

class CSEOGDCandidateTests(unittest.TestCase):
    def test_candidate_mapping_excludes_personal_and_address_fields(self):
        issuer = {"cse_research_id":"CSE217-001","notice_date":"2023-03-23","notice_reference":"CSE/LD/15801/2023","notice_serial":"1","cse_scrip_code":"11064","historical_company_name":"A C E LABORATORIES LTD"}
        record = {"CIN":"L12345WB1990PLC012345","CompanyName":"A C E LABORATORIES LIMITED","CompanyStatus":"Active","Listingstatus":"Unlisted","Registered_Office_Address":"private","DirectorName":"private","PAN":"private"}
        mapped = map_candidate(issuer, record, "Alias-variant candidate", "A C E LABORATORIES LIMITED")
        self.assertEqual(mapped["cse_research_id"], "CSE217-001")
        self.assertEqual(mapped["cin"], "L12345WB1990PLC012345")
        self.assertEqual(mapped["source_api_updated_at"], SYNC_META["source_api_updated_at"])
        self.assertEqual(mapped["source_data_cutoff_as_published"], "2023-11-03")
        self.assertNotIn("Registered_Office_Address", mapped)
        self.assertNotIn("DirectorName", mapped)
        self.assertNotIn("PAN", mapped)
        self.assertEqual(tuple(mapped), OUTPUT_FIELDS)

    def test_checkpoint_skips_completed_and_retries_api_errors(self):
        rows = [
            {"cse_research_id":"CSE217-001","match_status":"Exact-name candidate"},
            {"cse_research_id":"CSE217-002","match_status":"No match across conservative name variants"},
            {"cse_research_id":"CSE217-003","match_status":"API unavailable — manual review"},
        ]
        self.assertEqual(completed_ids(rows), {"CSE217-001","CSE217-002"})
        self.assertEqual(failed_ids(rows), {"CSE217-003"})

    def test_checkpoint_round_trip_and_schema_guard(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "cse-candidates.csv"
            row = {field:"" for field in OUTPUT_FIELDS}
            row.update({"cse_research_id":"CSE217-001","match_status":"Exact-name candidate"})
            save_checkpoint(path,[row])
            loaded = load_checkpoint(path)
            self.assertEqual(len(loaded),1)
            self.assertEqual(loaded[0]["cse_research_id"],"CSE217-001")
            path.write_text("wrong,header\n1,2\n",encoding="utf-8")
            with self.assertRaises(ValueError):
                load_checkpoint(path)

    def test_official_cse_queue_has_expected_identity_columns(self):
        root = Path(__file__).resolve().parents[1]
        path = root / "data/forgotten-shareholders/cse-217-issuer-research-queue.csv"
        with path.open(encoding="utf-8-sig",newline="") as handle:
            reader = csv.DictReader(handle)
            self.assertIn("cse_research_id",reader.fieldnames)
            self.assertIn("historical_company_name",reader.fieldnames)
            first = next(reader)
        self.assertTrue(first["cse_research_id"])
        self.assertTrue(first["historical_company_name"])

    def test_unrelated_workflow_is_manual_only_while_finder_is_priority(self):
        root = Path(__file__).resolve().parents[1]
        workflow = (root / ".github/workflows/mca-cse-ogd-issuer-research.yml").read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", workflow)
        self.assertNotIn("\n  schedule:", workflow)
        self.assertNotIn("\n  push:", workflow)
        self.assertIn("secrets.DATA_GOV_IN_API_KEY", workflow)
        self.assertNotIn("echo $DATA_GOV_IN_API_KEY", workflow)
        self.assertIn("if: always()", workflow)
        self.assertIn("Publish candidate checkpoint for review", workflow)
        self.assertIn('git push origin "HEAD:refs/heads/$branch"', workflow)
        self.assertIn("gh pr create --base main --head", workflow)
        self.assertIn("steps.app_token.outputs.token", workflow)
        self.assertNotIn("git push origin HEAD:main", workflow)

if __name__ == "__main__":
    unittest.main()

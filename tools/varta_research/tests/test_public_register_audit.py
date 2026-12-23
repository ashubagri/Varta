from pathlib import Path
import unittest

from tools.varta_research.register_audit_runner import audit_public_register_files


class PublicRegisterSnapshotAuditTests(unittest.TestCase):
    def test_all_39_configured_registers_have_valid_headers_and_row_widths(self):
        repository_root = Path(__file__).resolve().parents[3]
        report = audit_public_register_files(repository_root)
        totals = report["totals"]
        self.assertEqual(totals["registers_expected"], 39)
        self.assertEqual(totals["registers_found"], 39)
        self.assertEqual(totals["schema_errors"], 0, [
            (row["register_file"], row["issues"])
            for row in report["registers"] if row["status"] == "schema_error"
        ])
        self.assertGreater(totals["rows_total"], 0)
        self.assertEqual(totals["recoverable_trailing_optional_omissions"], 1)
        self.assertEqual(totals["data_quality_review"], 1)
        historical = next(
            row for row in report["registers"]
            if row["register_file"] == "historical-listing-evidence.csv"
        )
        self.assertEqual(historical["status"], "data_quality_review")
        self.assertEqual(historical["recoverable_trailing_optional_omissions"], 1)

        alias_register = next(
            row for row in report["registers"]
            if row["register_file"] == "company-identity-aliases.csv"
        )
        identity_register = next(
            row for row in report["registers"]
            if row["register_file"] == "issuer-identity-evidence.csv"
        )
        self.assertEqual(alias_register["duplicate_candidate_key_rows"], 0)
        self.assertEqual(identity_register["duplicate_candidate_key_rows"], 0)
        # Evidence rows with different notice names or source citations are distinct
        # assertions; they are not collapsed into one issuer-level record.
        self.assertTrue(any("last_reviewed" in issue for issue in historical["issues"]))
        self.assertEqual(len(report["registers"]), 39)
        self.assertTrue(all(len(row["file_sha256"]) == 64 for row in report["registers"]))

    def test_snapshot_reports_duplicates_as_review_signals_without_dropping_rows(self):
        repository_root = Path(__file__).resolve().parents[3]
        report = audit_public_register_files(repository_root)
        for row in report["registers"]:
            self.assertGreaterEqual(row["row_count"], 0)
            self.assertGreaterEqual(row["duplicate_candidate_key_rows"], 0)
            self.assertGreaterEqual(row["exact_duplicate_full_rows"], 0)
        self.assertIn("does not prove source authority", report["warning"])


if __name__ == "__main__":
    unittest.main()

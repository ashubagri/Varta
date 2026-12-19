"""Offline synthetic tests for the MCA CIN/name-event normalizer."""
import csv
import tempfile
import unittest
from pathlib import Path

from normalize_mca_identity_events import normalize_rows, run, sha256_file

CIN = "L12345RJ2000PLC012345"


class IdentityEventNormalizerTests(unittest.TestCase):
    def normalize(self, rows):
        return normalize_rows(
            rows, source_sha256="a" * 64, source_title="Synthetic fixture",
            source_url="https://example.invalid/synthetic.csv",
            source_published_date="2026-11-20", retrieved_at_utc="2026-12-20T00:00:00+00:00",
            source_vintage="synthetic-2026-11",
        )

    def test_proposed_name_is_not_promoted_to_effective(self):
        rows, _ = self.normalize([{
            "cin": CIN, "company_name": "Example New Name Ltd",
            "event_type": "proposed_name", "event_date": "2026-01-01",
        }])
        self.assertEqual(rows[0]["event_type"], "proposed_name")
        self.assertEqual(rows[0]["date_type"], "proposal")
        self.assertEqual(rows[0]["verification_status"], "partial")

    def test_effective_name_change_requires_explicit_valid_date(self):
        rows, counts = self.normalize([{
            "cin": CIN, "company_name": "Example Ltd",
            "event_type": "effective_name_change", "event_date": "not a date",
        }])
        self.assertEqual(rows[0]["verification_status"], "unresolved")
        self.assertEqual(counts["invalid_effective_date"], 1)

    def test_date_parser_rejects_trailing_text_and_accepts_explicit_formats(self):
        rows, _ = self.normalize([
            {"cin": CIN, "company_name": "Example A Ltd", "event_type": "effective_name_change", "event_date": "2020-04-01garbage"},
            {"cin": CIN, "company_name": "Example B Ltd", "event_type": "effective_name_change", "event_date": "01-04-2020"},
            {"cin": CIN, "company_name": "Example C Ltd", "event_type": "effective_name_change", "event_date": "01/04/2020"},
        ])
        self.assertEqual(rows[0]["verification_status"], "unresolved")
        self.assertEqual(rows[0]["event_date_iso"], "")
        self.assertEqual(rows[1]["event_date_iso"], "2020-04-01")
        self.assertEqual(rows[2]["event_date_iso"], "2020-04-01")

    def test_missing_or_invalid_cin_is_not_joined(self):
        rows, counts = self.normalize([
            {"cin": "", "company_name": "Example Ltd", "event_type": "current_master_observation", "event_date": ""},
            {"cin": "BAD-CIN", "company_name": "Example Ltd", "event_type": "current_master_observation", "event_date": ""},
        ])
        self.assertEqual(rows[0]["cin"], "")
        self.assertEqual(rows[1]["cin"], "")
        self.assertEqual(counts["missing_cin"], 1)
        self.assertEqual(counts["invalid_cin"], 1)

    def test_conflicting_effective_names_are_flagged_not_selected(self):
        rows, counts = self.normalize([
            {"cin": CIN, "company_name": "Example Alpha Ltd", "event_type": "effective_name_change", "event_date": "2020-04-01"},
            {"cin": CIN, "company_name": "Example Beta Ltd", "event_type": "effective_name_change", "event_date": "2020-04-01"},
        ])
        self.assertEqual(counts["conflict_rows"], 2)
        self.assertEqual({x["verification_status"] for x in rows}, {"conflicting"})
        self.assertEqual(len({x["conflict_group_id"] for x in rows}), 1)

    def test_multiple_historical_names_on_different_dates_are_preserved(self):
        rows, _ = self.normalize([
            {"cin": CIN, "company_name": "Example Old Ltd", "event_type": "effective_name_change", "event_date": "2001-01-01"},
            {"cin": CIN, "company_name": "Example Current Ltd", "event_type": "effective_name_change", "event_date": "2010-06-01"},
        ])
        self.assertEqual([x["normalized_company_name"] for x in rows],
                         ["EXAMPLE OLD LTD", "EXAMPLE CURRENT LTD"])

    def test_source_hash_and_allowlisted_output_fields(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "input.csv"
            output = root / "output.csv"
            source.write_text(
                "cin,company_name,event_type,event_date,pan,director_name\n"
                f"{CIN},Example Ltd,current_master_observation,,PRIVATEPAN,PRIVATEPERSON\n",
                encoding="utf-8",
            )
            result = run(source, output, source_title="Synthetic", source_url="https://example.invalid",
                         source_published_date="", source_vintage="fixture")
            self.assertEqual(result["source_file_sha256"], sha256_file(source))
            with output.open(encoding="utf-8-sig", newline="") as handle:
                saved = list(csv.DictReader(handle))
            self.assertEqual(len(saved), 1)
            self.assertNotIn("pan", saved[0])
            self.assertNotIn("director_name", saved[0])
            self.assertEqual(saved[0]["source_file_sha256"], result["source_file_sha256"])


if __name__ == "__main__":
    unittest.main()

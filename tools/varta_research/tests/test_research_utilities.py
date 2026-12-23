import hashlib
import inspect
import json
import tempfile
import unittest
from pathlib import Path

import pandas as pd
from pypdf import PdfWriter

from tools.varta_research.document_extract import extract_pdf_pages, write_jsonl
from tools.varta_research.financial_indicators import daily_wap_moving_averages
from tools.varta_research.register_audit import audit_registers, normalise_column_names


class WapMovingAverageTests(unittest.TestCase):
    def test_uses_vavg_not_close_and_sorts_dates(self):
        frame = pd.DataFrame({
            "Date": ["2026-01-02", "2026-01-01", "2026-01-03"],
            "VAvg": [30, 10, 20],
            "Close": [300, 100, 200],
        })
        result = daily_wap_moving_averages(frame, windows=(2,))
        self.assertEqual(result["WAP_MA_2"].iloc[1], 20)
        self.assertEqual(result["WAP_MA_2"].iloc[2], 25)
        self.assertEqual(result["Date"].tolist(), sorted(result["Date"].tolist()))
        self.assertIn("VAvg", result.attrs["moving_average_basis"])

    def test_close_only_input_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "not a substitute for WAP"):
            daily_wap_moving_averages(pd.DataFrame({"Date": ["2026-01-01"], "Close": [10]}))

    def test_missing_or_non_numeric_wap_is_rejected(self):
        for value in (None, "not-a-price"):
            frame = pd.DataFrame({"Date": ["2026-01-01"], "VAvg": [value], "Close": [10]})
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "missing or non-numeric"):
                daily_wap_moving_averages(frame, windows=windows)

    def test_non_positive_wap_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "positive prices"):
            daily_wap_moving_averages(pd.DataFrame({"Date": ["2026-01-01"], "VAvg": [0]}))

    def test_invalid_windows_are_rejected(self):
        frame = pd.DataFrame({"Date": ["2026-01-01"], "VAvg": [10]})
        for windows in ((), (0,), (-2,)):
            with self.subTest(windows=windows), self.assertRaises(ValueError):
                daily_wap_moving_averages(frame)


class RegisterAuditTests(unittest.TestCase):
    def test_reports_structure_without_claiming_source_verification(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.csv"
            path.write_text("issuer,source\nA,official\nA,official\n", encoding="utf-8")
            result = audit_registers([path])
            self.assertEqual(int(result.iloc[0]["rows"]), 2)
            self.assertEqual(int(result.iloc[0]["duplicate_rows"]), 1)
            self.assertIn("SOURCE VALIDATION REQUIRED", result.iloc[0]["status"])

    def test_missing_file_is_reported_not_silently_skipped(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = audit_registers([Path(tmp) / "missing.csv"])
            self.assertFalse(bool(result.iloc[0]["exists"]))
            self.assertEqual(result.iloc[0]["status"], "MISSING FILE")

    def test_normalises_headers_and_reports_duplicate_business_keys(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "issuers.csv"
            path.write_text("Issuer Name,CIN,Source URL\nAlpha Ltd,CIN1,https://a.example\nBeta Ltd,CIN1,https://b.example\n", encoding="utf-8")
            result = audit_registers([path],
                required_columns={"issuers.csv": ["issuer_name", "cin", "source_url"]},
                key_columns={"issuers.csv": ["cin"]})
            row = result.iloc[0]
            self.assertEqual(row["normalised_columns"], ["issuer_name", "cin", "source_url"])
            self.assertEqual(int(row["duplicate_key_rows"]), 1)
            self.assertEqual(row["missing_required_columns"], [])
            self.assertIn("SOURCE VALIDATION REQUIRED", row["status"])

    def test_missing_required_schema_field_is_explicit(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "issuers.csv"
            path.write_text("Issuer Name,CIN\nAlpha Ltd,CIN1\n", encoding="utf-8")
            result = audit_registers([path],
                required_columns={"issuers.csv": ["issuer_name", "cin", "source_url"]})
            self.assertEqual(result.iloc[0]["missing_required_columns"], ["source_url"])
            self.assertIn("SCHEMA ERROR", result.iloc[0]["status"])

    def test_normalised_header_collision_is_not_silently_resolved(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "collision.csv"
            path.write_text("Issuer Name,issuer-name\nAlpha,Alpha\n", encoding="utf-8")
            result = audit_registers([path])
            self.assertEqual(result.iloc[0]["duplicate_normalised_columns"], ["issuer_name"])
            self.assertIn("SCHEMA ERROR", result.iloc[0]["status"])

    def test_column_normalisation_is_deterministic(self):
        self.assertEqual(normalise_column_names(["Issuer Name", " CIN ", "Source/URL"]),
                         ["issuer_name", "cin", "source_url"])


class PdfExtractionTests(unittest.TestCase):
    def test_page_text_hash_and_review_status_are_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source.pdf"
            writer = PdfWriter()
            writer.add_blank_page(width=300, height=300)
            with source.open("wb") as handle:
                writer.write(handle)
            rows = extract_pdf_pages(source)
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["page_number"], 1)
            self.assertEqual(rows[0]["source_sha256"], hashlib.sha256(source.read_bytes()).hexdigest())
            self.assertEqual(rows[0]["extraction_status"], "NO_TEXT_OCR_REVIEW_REQUIRED")
            self.assertEqual(rows[0]["review_status"], "NOT_HUMAN_VERIFIED")

    def test_jsonl_writer_round_trips_unicode(self):
        rows = [{"page_number": 1, "text": "IEPF दावा — परीक्षण"}]
        with tempfile.TemporaryDirectory() as tmp:
            destination = Path(tmp) / "nested" / "pages.jsonl"
            write_jsonl(rows, destination)
            self.assertEqual(json.loads(destination.read_text(encoding="utf-8")), rows[0])


class ProvenanceManifestTests(unittest.TestCase):
    def valid_manifest(self):
        return {
            "source_id": "SYNTH-001",
            "publisher": "Synthetic test publisher",
            "source_url": "https://example.org/synthetic.csv",
            "retrieved_at": "2026-12-23T10:00:00+05:30",
            "sha256": "a" * 64,
            "record_count": 3,
            "data_vintage": "2026-12-01",
            "verification_status": "partial",
            "review_note": "Synthetic fixture; not an official source.",
        }

    def test_accepts_complete_manifest(self):
        from tools.varta_research.provenance import validate_source_manifest
        self.assertEqual(validate_source_manifest(self.valid_manifest()), [])

    def test_rejects_missing_url_and_invalid_hash(self):
        from tools.varta_research.provenance import validate_source_manifest
        manifest = self.valid_manifest()
        del manifest["source_url"]
        manifest["sha256"] = "not-a-hash"
        errors = validate_source_manifest(manifest)
        self.assertIn("missing required field: source_url", errors)
        self.assertIn("sha256 must be 64 lowercase hexadecimal characters", errors)

    def test_rejects_invalid_dates_and_negative_count(self):
        from tools.varta_research.provenance import validate_source_manifest
        manifest = self.valid_manifest()
        manifest.update(retrieved_at="yesterday", data_vintage="2026/12/01", record_count=-1)
        errors = validate_source_manifest(manifest)
        self.assertIn("retrieved_at must be an ISO-8601 datetime", errors)
        self.assertIn("data_vintage must be an ISO-8601 date", errors)
        self.assertIn("record_count must be a non-negative integer", errors)

    def test_rejects_naive_timestamp_and_embedded_credentials(self):
        from tools.varta_research.provenance import validate_source_manifest
        manifest = self.valid_manifest()
        manifest.update(retrieved_at="2026-12-23T10:00:00", source_url="https://user:secret@example.org/file.csv")
        errors = validate_source_manifest(manifest)
        self.assertIn("retrieved_at must include an explicit timezone", errors)
        self.assertIn("source_url must be a valid HTTPS URL without embedded credentials", errors)

    def test_rejects_boolean_record_count_and_whitespace_only_note(self):
        from tools.varta_research.provenance import validate_source_manifest
        manifest = self.valid_manifest()
        manifest.update(record_count=True, review_note="   ")
        errors = validate_source_manifest(manifest)
        self.assertIn("missing required field: review_note", errors)
        self.assertIn("record_count must be a non-negative integer", errors)

    def test_binds_manifest_hash_to_exact_source_bytes(self):
        from tools.varta_research.provenance import sha256_file, validate_source_manifest
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "source.csv"
            path.write_bytes(b"issuer,amount\nSynthetic Ltd,10\n")
            manifest = self.valid_manifest()
            manifest["sha256"] = sha256_file(path)
            self.assertEqual(validate_source_manifest(manifest, source_path=path), [])
            manifest["sha256"] = "b" * 64
            self.assertIn("sha256 does not match source file bytes",
                          validate_source_manifest(manifest, source_path=path))

    def test_missing_source_file_is_not_treated_as_verified(self):
        from tools.varta_research.provenance import validate_source_manifest
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "missing.csv"
            errors = validate_source_manifest(self.valid_manifest(), source_path=path)
            self.assertIn("source file is missing; byte hash cannot be verified", errors)


if __name__ == "__main__":
    unittest.main()

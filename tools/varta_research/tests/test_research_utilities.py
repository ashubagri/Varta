import hashlib
import inspect
import json
import tempfile
import unittest
from pathlib import Path

import pandas as pd
from pypdf import PdfWriter

from tools.varta_research.document_extract import extract_pdf_pages, extract_pdf_pages_isolated, extract_pdf_evidence_bundle_isolated, write_jsonl
from tools.varta_research.manifest_chain import verify_evidence_chain
from tools.varta_research.financial_indicators import daily_wap_moving_averages, render_wap_chart_svg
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


    def test_svg_chart_uses_only_daily_wap_and_wap_moving_average_series(self):
        frame = pd.DataFrame({
            "Date": ["2026-01-02", "2026-01-01", "2026-01-03"],
            "VAvg": [20, 10, 30],
            "Close": [200, 100, 300],
            "WAP_MA_2": [None, 15, 20],
        })
        svg = render_wap_chart_svg(frame)
        self.assertIn("Daily WAP / VAvg", svg)
        self.assertIn("VAvg", svg)
        self.assertIn("WAP_MA_2", svg)
        self.assertNotIn("Close", svg)
        self.assertIn("2026-01-01", svg)

    def test_svg_chart_escapes_title_and_rejects_non_wap_series(self):
        frame = pd.DataFrame({
            "Date": ["2026-01-01", "2026-01-02"],
            "VAvg": [10, 20],
            "Close_MA_2": [100, 200],
        })
        svg = render_wap_chart_svg(frame, title="<script>alert(1)</script>")
        self.assertIn("&lt;script&gt;", svg)
        self.assertNotIn("<script>", svg)
        with self.assertRaisesRegex(ValueError, "WAP_MA"):
            render_wap_chart_svg(frame, ma_columns=["Close_MA_2"])

    def test_svg_chart_rejects_bad_wap_and_oversized_series(self):
        bad = pd.DataFrame({
            "Date": ["2026-01-01", "2026-01-02"],
            "VAvg": [10, None],
        })
        with self.assertRaisesRegex(ValueError, "positive numeric"):
            render_wap_chart_svg(bad)
        many = pd.DataFrame({
            "Date": pd.date_range("2020-01-01", periods=2001),
            "VAvg": [10] * 2001,
        })
        with self.assertRaisesRegex(ValueError, "2000 daily observations"):
            render_wap_chart_svg(many)

    def test_close_only_input_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "not a substitute for WAP"):
            daily_wap_moving_averages(pd.DataFrame({"Date": ["2026-01-01"], "Close": [10]}))

    def test_duplicate_daily_dates_are_rejected(self):
        frame = pd.DataFrame({
            "Date": ["2026-01-01", "2026-01-01"],
            "VAvg": [10, 20],
            "Close": [100, 200],
        })
        with self.assertRaisesRegex(ValueError, "one observation per date"):
            daily_wap_moving_averages(frame, windows=(2,))

    def test_missing_or_non_numeric_wap_is_rejected(self):
        for value in (None, "not-a-price"):
            frame = pd.DataFrame({"Date": ["2026-01-01"], "VAvg": [value], "Close": [10]})
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "missing or non-numeric"):
                daily_wap_moving_averages(frame)

    def test_non_positive_wap_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "positive prices"):
            daily_wap_moving_averages(pd.DataFrame({"Date": ["2026-01-01"], "VAvg": [0]}))

    def test_invalid_windows_are_rejected(self):
        frame = pd.DataFrame({"Date": ["2026-01-01"], "VAvg": [10]})
        for windows in ((), (0,), (-2,)):
            with self.subTest(windows=windows), self.assertRaises(ValueError):
                daily_wap_moving_averages(frame, windows=windows)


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
    @staticmethod
    def source_metadata():
        return {
            "source_id": "SYNTH-PDF-001",
            "publisher": "Synthetic test archive",
            "source_url": "https://example.org/synthetic/report.pdf",
            "retrieved_at": "2026-12-23T10:00:00+05:30",
        }

    def test_page_text_hash_and_review_status_are_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source.pdf"
            writer = PdfWriter()
            writer.add_blank_page(width=300, height=300)
            with source.open("wb") as handle:
                writer.write(handle)
            rows = extract_pdf_pages(source, **self.source_metadata())
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["page_number"], 1)
            self.assertEqual(rows[0]["source_sha256"], hashlib.sha256(source.read_bytes()).hexdigest())
            self.assertEqual(rows[0]["extraction_status"], "NO_TEXT_OCR_REVIEW_REQUIRED")
            self.assertEqual(rows[0]["review_status"], "needs_review")
            self.assertEqual(rows[0]["content_kind"], "extracted_text")
            self.assertEqual(rows[0]["source_id"], "SYNTH-PDF-001")
            self.assertEqual(rows[0]["citation_anchor"], "p1:text")
            self.assertEqual(rows[0]["confidence"], 0.0)
            self.assertIn("not a probability", rows[0]["review_note"])


    def test_rejects_non_pdf_and_oversized_source_before_parser(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "not.pdf"
            source.write_bytes(b"not a pdf")
            with self.assertRaisesRegex(ValueError, "PDF header"):
                extract_pdf_pages(source, **self.source_metadata())
            source.write_bytes(b"%PDF-" + b"x" * 100)
            with self.assertRaisesRegex(ValueError, "maximum file size"):
                extract_pdf_pages(source, **self.source_metadata(), max_file_bytes=32)

    def test_rejects_page_count_above_configured_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "two-pages.pdf"
            writer = PdfWriter()
            writer.add_blank_page(width=300, height=300)
            writer.add_blank_page(width=300, height=300)
            with source.open("wb") as handle:
                writer.write(handle)
            with self.assertRaisesRegex(ValueError, "maximum page count"):
                extract_pdf_pages(source, **self.source_metadata(), max_pages=1)

    def test_rejects_encrypted_pdf(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "encrypted.pdf"
            writer = PdfWriter()
            writer.add_blank_page(width=300, height=300)
            writer.encrypt("synthetic-password")
            with source.open("wb") as handle:
                writer.write(handle)
            with self.assertRaisesRegex(ValueError, "encrypted PDFs"):
                extract_pdf_pages(source, **self.source_metadata())

    def test_rejects_malformed_pdf_with_safe_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "malformed.pdf"
            source.write_bytes(b"%PDF-1.7\nnot-a-valid-xref")
            with self.assertRaisesRegex(ValueError, "could not be safely parsed"):
                extract_pdf_pages(source, **self.source_metadata())

    def test_source_metadata_is_mandatory_and_https_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source.pdf"
            writer = PdfWriter()
            writer.add_blank_page(width=300, height=300)
            with source.open("wb") as handle:
                writer.write(handle)
            invalid = self.source_metadata()
            invalid["source_url"] = "http://example.org/report.pdf"
            with self.assertRaisesRegex(ValueError, "HTTPS"):
                extract_pdf_pages(source, **invalid)

    def test_rejects_invalid_resource_limits(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source.pdf"
            writer = PdfWriter()
            writer.add_blank_page(width=300, height=300)
            with source.open("wb") as handle:
                writer.write(handle)
            for name in ("max_file_bytes", "max_pages", "max_page_text_chars"):
                with self.subTest(name=name), self.assertRaises(ValueError):
                    extract_pdf_pages(source, **self.source_metadata(), **{name: True})


    def test_isolated_worker_returns_validated_page_records(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source.pdf"
            writer = PdfWriter()
            writer.add_blank_page(width=300, height=300)
            with source.open("wb") as handle:
                writer.write(handle)
            rows = extract_pdf_pages_isolated(source, **self.source_metadata())
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["source_id"], "SYNTH-PDF-001")
            self.assertEqual(rows[0]["review_status"], "needs_review")

    def test_isolated_worker_enforces_page_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "two-pages.pdf"
            writer = PdfWriter()
            writer.add_blank_page(width=300, height=300)
            writer.add_blank_page(width=300, height=300)
            with source.open("wb") as handle:
                writer.write(handle)
            with self.assertRaisesRegex(ValueError, "maximum page count"):
                extract_pdf_pages_isolated(source, **self.source_metadata(), max_pages=1)

    def test_isolated_worker_rejects_invalid_timeout_and_memory_limits(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source.pdf"
            writer = PdfWriter()
            writer.add_blank_page(width=300, height=300)
            with source.open("wb") as handle:
                writer.write(handle)
            for options in ({"timeout_seconds": True}, {"memory_bytes": -1}):
                with self.subTest(options=options), self.assertRaises(ValueError):
                    extract_pdf_pages_isolated(source, **self.source_metadata(), **options)


    def test_isolated_pdf_extraction_returns_integrated_verified_manifest_chain(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source.pdf"
            writer = PdfWriter()
            writer.add_blank_page(width=300, height=300)
            with source.open("wb") as handle:
                writer.write(handle)
            bundle = extract_pdf_evidence_bundle_isolated(
                source, **self.source_metadata()
            )
            self.assertEqual(bundle["chain_status"], "verified_in_memory")
            self.assertEqual(len(bundle["pages"]), 1)
            self.assertEqual(bundle["chain_head"], bundle["manifest_chain"][-1]["chain_hash"])
            self.assertEqual(verify_evidence_chain(bundle["manifest_chain"]), [])
            self.assertIn("Store the chain head separately", bundle["warning"])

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

import unittest

from tools.varta_research.evidence_records import validate_page_evidence_record


class PageEvidenceRecordTests(unittest.TestCase):
    def valid_record(self):
        return {
            "source_id": "SYNTH-SOURCE-01",
            "publisher": "Synthetic public archive",
            "source_url": "https://example.org/archive/report.pdf",
            "retrieved_at": "2026-12-23T10:15:00+05:30",
            "source_sha256": "a" * 64,
            "page_number": 3,
            "content_kind": "extracted_text",
            "confidence": 0.92,
            "citation_anchor": "p3:para4",
            "review_status": "not_reviewed",
        }

    def test_valid_extraction_record_passes(self):
        self.assertEqual(validate_page_evidence_record(self.valid_record()), [])

    def test_all_content_origins_are_explicit_and_distinct(self):
        for kind in ("extracted_text", "model_inference", "human_annotation"):
            with self.subTest(kind=kind):
                record = self.valid_record()
                record["content_kind"] = kind
                self.assertEqual(validate_page_evidence_record(record), [])

    def test_source_hash_page_and_timestamp_fail_closed(self):
        record = self.valid_record()
        record.update(
            source_sha256="ABC123",
            page_number=True,
            retrieved_at="2026-12-23T10:15:00",
        )
        errors = validate_page_evidence_record(record)
        self.assertIn("source_sha256 must be 64 lowercase hexadecimal characters", errors)
        self.assertIn("page_number must be a positive integer", errors)
        self.assertIn("retrieved_at must include an explicit timezone", errors)

    def test_url_requires_https_and_rejects_credentials_or_malformed_authority(self):
        for url in (
            "http://example.org/report.pdf",
            "https://user:secret@example.org/report.pdf",
            "https://[broken/report.pdf",
        ):
            with self.subTest(url=url):
                record = self.valid_record()
                record["source_url"] = url
                self.assertIn(
                    "source_url must be HTTPS without embedded credentials",
                    validate_page_evidence_record(record),
                )

    def test_confidence_is_bounded_finite_numeric_and_not_boolean(self):
        for value in (-0.01, 1.01, float("nan"), float("inf"), True, "0.8"):
            with self.subTest(value=value):
                record = self.valid_record()
                record["confidence"] = value
                self.assertIn(
                    "confidence must be a finite number between 0 and 1",
                    validate_page_evidence_record(record),
                )

    def test_unknown_content_kind_and_review_state_are_rejected(self):
        record = self.valid_record()
        record.update(content_kind="conclusion", review_status="approved")
        errors = validate_page_evidence_record(record)
        self.assertIn(
            "content_kind must be extracted_text, model_inference or human_annotation",
            errors,
        )
        self.assertIn("review_status is not an allowed review state", errors)

    def test_missing_and_unexpected_fields_are_rejected(self):
        record = self.valid_record()
        del record["citation_anchor"]
        record["investor_pan"] = "synthetic-only-placeholder"
        errors = validate_page_evidence_record(record)
        self.assertIn("missing required fields: citation_anchor", errors)
        self.assertIn("unexpected fields: investor_pan", errors)

    def test_unhashable_enum_values_return_errors_not_exceptions(self):
        record = self.valid_record()
        record.update(content_kind=[], review_status={})
        errors = validate_page_evidence_record(record)
        self.assertIn(
            "content_kind must be extracted_text, model_inference or human_annotation",
            errors,
        )
        self.assertIn("review_status is not an allowed review state", errors)

    def test_non_dictionary_input_is_rejected(self):
        with self.assertRaises(TypeError):
            validate_page_evidence_record([])


if __name__ == "__main__":
    unittest.main()

import unittest

from case_intelligence import (
    leads_must_remain_separate,
    validate_evidence_item,
    validate_lead,
)


class CaseIntelligenceTests(unittest.TestCase):
    def test_private_evidence_with_valid_digest_passes(self):
        item = {
            "evidence_id": "EVD-TEST-01",
            "document_vault_ref": "vault://synthetic/document-01",
            "document_sha256": "a" * 64,
            "document_type": "issuer_letter",
            "source_class": "primary_issuer",
            "received_at": "2026-12-19T00:00:00Z",
            "verification_status": "partial",
            "access_scope": "private",
            "contains_personal_data": True,
        }
        self.assertEqual(validate_evidence_item(item), [])

    def test_public_source_document_can_be_non_personal_but_case_stored_privately(self):
        item = {
            "evidence_id": "EVD-TEST-03",
            "document_vault_ref": "vault://synthetic/public-issuer-report",
            "document_sha256": "c" * 64,
            "document_type": "annual_report",
            "source_class": "primary_issuer",
            "received_at": "2026-12-19T00:00:00Z",
            "verification_status": "verified",
            "access_scope": "private",
            "contains_personal_data": False,
        }
        self.assertEqual(validate_evidence_item(item), [])

    def test_case_record_rejects_unidentified_lead_with_issuer_reference(self):
        record = {
            "privacy_class": "private_client_case",
            "leads": [{"lead_id": "LEAD-UNIDENTIFIED", "lead_type": "mca_amount",
                       "amount_status": "reported", "issuer_status": "unidentified",
                       "issuer_entity_ref": "ISSUER-UNSUPPORTED", "evidence_ids": []}],
            "evidence": [], "issuer_links": [], "holding_events": [],
            "dividend_events": [], "objections": [], "actions": [],
        }
        self.assertIn(
            "identity:unidentified_lead_cannot_have_issuer_entity_ref",
            __import__("case_intelligence").validate_case_record(record),
        )

    def test_public_case_document_is_rejected(self):
        item = {
            "evidence_id": "EVD-TEST-02",
            "document_vault_ref": "public/path/document.pdf",
            "document_sha256": "b" * 64,
            "document_type": "share_certificate",
            "source_class": "claimant_supplied",
            "received_at": "2026-12-19T00:00:00Z",
            "verification_status": "unverified",
            "access_scope": "public",
            "contains_personal_data": True,
        }
        self.assertIn("privacy:case_evidence_must_be_private", validate_evidence_item(item))

    def test_unidentified_amount_cannot_be_assigned_to_issuer(self):
        lead = {
            "lead_id": "LEAD-SYN-01",
            "lead_type": "mca_amount",
            "amount": 12345,
            "amount_status": "reported",
            "issuer_status": "unidentified",
            "evidence_ids": ["EVD-SYN-01"],
            "issuer_entity_ref": "ISSUER-BASED-ON-NAME-SIMILARITY",
        }
        self.assertIn(
            "identity:unidentified_lead_cannot_have_issuer_entity_ref",
            validate_lead(lead),
        )

    def test_identified_lead_requires_issuer_evidence_link(self):
        lead = {
            "lead_id": "LEAD-SYN-02",
            "lead_type": "unpaid_dividend",
            "amount_status": "reconciled",
            "issuer_status": "identified",
            "evidence_ids": ["EVD-SYN-02"],
        }
        self.assertIn("identity:identified_lead_requires_issuer_entity_ref", validate_lead(lead))

    def test_distinct_lead_ids_are_preserved_as_separate_records(self):
        leads = [
            {"lead_id": "LEAD-SYN-03", "issuer_status": "unidentified"},
            {"lead_id": "LEAD-SYN-04", "issuer_status": "identified"},
            {"lead_id": "LEAD-SYN-05", "issuer_status": "identified"},
        ]
        self.assertEqual(leads_must_remain_separate(leads), [])

    def test_duplicate_lead_id_is_rejected(self):
        leads = [{"lead_id": "LEAD-1"}, {"lead_id": "LEAD-1"}]
        self.assertIn("leads:duplicate_lead_id", leads_must_remain_separate(leads))


if __name__ == "__main__":
    unittest.main()

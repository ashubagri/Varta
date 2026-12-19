import unittest

from case_dossier import DossierValidationError, render_dossier


def base_record():
    return {
        "case_ref": "CASE-SYN-0001",
        "case_type": "combined_recovery",
        "case_status": "drafting",
        "created_at": "2026-12-19T00:00:00Z",
        "privacy_class": "private_client_case",
        "leads": [],
        "evidence": [],
        "issuer_links": [],
        "holding_events": [],
        "dividend_events": [],
        "objections": [],
        "actions": [],
    }


class DossierRendererTests(unittest.TestCase):
    def test_renders_review_only_and_human_approval_gate(self):
        draft = render_dossier(base_record())
        self.assertIn("review draft", draft)
        self.assertIn("External submission: **not performed**", draft)
        self.assertIn("Human approval: **required", draft)

    def test_unidentified_lead_stays_unidentified(self):
        record = base_record()
        record["leads"] = [{
            "lead_id": "LEAD-SYN-01",
            "lead_type": "mca_amount",
            "amount": 17019,
            "amount_status": "reported",
            "issuer_status": "unidentified",
            "evidence_ids": [],
        }]
        draft = render_dossier(record)
        self.assertIn("LEAD-SYN-01", draft)
        self.assertIn("unidentified", draft)
        self.assertIn("original company-wise filing", draft)

    def test_calculated_entitlement_is_never_described_as_allotment(self):
        record = base_record()
        record["holding_events"] = [{
            "event_id": "HOLD-SYN-01",
            "quantity_status": "calculated_only",
            "calculated_quantity": 12,
            "confirmed_allotted_quantity": None,
            "evidence_ids": [],
        }]
        draft = render_dossier(record)
        self.assertIn("calculated entitlement is not proof", draft)
        self.assertIn("independently confirmed allotment: None", draft)

    def test_invalid_record_is_rejected(self):
        record = base_record()
        record["privacy_class"] = "public"
        with self.assertRaises(DossierValidationError):
            render_dossier(record)

    def test_private_identifiers_and_ocr_text_are_not_rendered(self):
        record = base_record()
        record["claimant_name"] = "SYNTHETIC PRIVATE NAME"
        record["folio_number"] = "DO-NOT-RENDER"
        record["evidence"] = [{
            "evidence_id": "EVD-SYN-01",
            "document_vault_ref": "private-vault://opaque",
            "document_sha256": "a" * 64,
            "document_type": "issuer_letter",
            "source_class": "primary_issuer",
            "received_at": "2026-12-19T00:00:00Z",
            "verification_status": "partial",
            "access_scope": "private",
            "contains_personal_data": True,
            "ocr_text": "PRIVATE OCR TEXT",
        }]
        draft = render_dossier(record)
        self.assertNotIn("SYNTHETIC PRIVATE NAME", draft)
        self.assertNotIn("DO-NOT-RENDER", draft)
        self.assertNotIn("PRIVATE OCR TEXT", draft)


if __name__ == "__main__":
    unittest.main()

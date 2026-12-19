import unittest

from case_dossier import DossierValidationError, render_dossier


def base_record():
    return {
        "case_ref": "CASE-SYN-0001", "case_type": "combined_recovery",
        "case_status": "drafting", "created_at": "2026-12-19T00:00:00Z",
        "privacy_class": "private_client_case", "leads": [], "evidence": [],
        "issuer_links": [], "holding_events": [], "dividend_events": [],
        "objections": [], "actions": [],
    }


class DossierRendererTests(unittest.TestCase):
    def test_draft_requires_human_approval(self):
        draft = render_dossier(base_record())
        self.assertIn("Human approval: REQUIRED", draft)
        self.assertIn("External submission: NOT_PERFORMED", draft)

    def test_unidentified_lead_does_not_receive_guessed_issuer(self):
        record = base_record()
        record["leads"] = [{
            "lead_id": "LEAD-SYN-01", "lead_type": "mca_amount",
            "amount": 17019, "amount_status": "reported",
            "issuer_status": "unidentified", "evidence_ids": [],
            "missing_link": "PRIVATE FREE TEXT MUST NOT APPEAR",
        }]
        draft = render_dossier(record)
        self.assertIn("LEAD-SYN-01", draft)
        self.assertIn("unidentified", draft)
        self.assertIn("Original company-wise filing", draft)
        self.assertNotIn("PRIVATE FREE TEXT", draft)

    def test_calculation_is_not_allotment(self):
        record = base_record()
        record["holding_events"] = [{
            "event_id": "HOLD-SYN-01", "quantity_status": "calculated_only",
            "calculated_quantity": 12, "confirmed_allotted_quantity": None,
            "evidence_ids": [],
        }]
        draft = render_dossier(record)
        self.assertIn("calculated entitlement is not proof", draft)
        self.assertIn("independently confirmed allotment not recorded", draft)

    def test_invalid_public_case_is_rejected(self):
        record = base_record()
        record["privacy_class"] = "public"
        with self.assertRaises(DossierValidationError):
            render_dossier(record)

    def test_free_text_and_private_fields_are_never_rendered(self):
        record = base_record()
        record["claimant_name"] = "SYNTHETIC PRIVATE NAME"
        record["folio_number"] = "PRIVATE-FOLIO"
        record["evidence"] = [{
            "evidence_id": "EVD-SYN-01", "document_vault_ref": "private://secret",
            "document_sha256": "a" * 64, "document_type": "issuer_letter",
            "source_class": "primary_issuer", "received_at": "2026-12-19T00:00:00Z",
            "verification_status": "partial", "access_scope": "private",
            "contains_personal_data": True, "ocr_text": "PRIVATE OCR TEXT",
        }]
        record["objections"] = [{
            "authority_ref": "OBJ-SYN-01", "status": "open",
            "next_action": "PRIVATE OBJECTION TEXT MUST NOT APPEAR",
        }]
        draft = render_dossier(record)
        for secret in ("SYNTHETIC PRIVATE NAME", "PRIVATE-FOLIO",
                       "PRIVATE OCR TEXT", "private://secret",
                       "PRIVATE OBJECTION TEXT"):
            self.assertNotIn(secret, draft)

    def test_unsafe_token_is_replaced(self):
        record = base_record()
        record["case_ref"] = "CASE-1\nINJECTED"
        draft = render_dossier(record)
        self.assertNotIn("INJECTED", draft)
        self.assertIn("NOT_RECORDED", draft)


if __name__ == "__main__":
    unittest.main()

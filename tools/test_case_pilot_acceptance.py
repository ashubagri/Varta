"""Synthetic end-to-end acceptance checks for VARTA Case Intelligence pilots.

All entities and evidence references in this module are fictitious. No claimant
information, issuer-specific client records or private source extracts belong
in the public repository.
"""
import unittest

from case_dossier import render_dossier
from case_intelligence import validate_case_record


def evidence(evidence_id, source_class="primary_issuer"):
    return {
        "evidence_id": evidence_id,
        "document_vault_ref": "private://synthetic-placeholder",
        "document_sha256": "a" * 64,
        "document_type": "synthetic_record",
        "source_class": source_class,
        "received_at": "2026-12-19T00:00:00Z",
        "verification_status": "partial",
        "access_scope": "private",
        "contains_personal_data": True,
    }


def case_record():
    return {
        "case_ref": "CASE-SYN-PILOT", "case_type": "combined_recovery",
        "case_status": "drafting", "created_at": "2026-12-19T00:00:00Z",
        "privacy_class": "private_client_case", "leads": [],
        "evidence": [], "issuer_links": [], "holding_events": [],
        "dividend_events": [], "objections": [], "actions": [],
    }


class SyntheticPilotAcceptanceTests(unittest.TestCase):
    def test_case_a_keeps_registrar_objection_and_missing_dividend_proof_open(self):
        record = case_record()
        record["evidence"] = [
            evidence("EVD-MERGER"), evidence("EVD-CERT"),
            evidence("EVD-BANK-VERIFY", "primary_bank"),
            evidence("EVD-OLD-ADDRESS"), evidence("EVD-RTA-OBJECTION"),
        ]
        record["holding_events"] = [
            {
                "event_id": "HOLD-CALC", "quantity_status": "calculated_only",
                "calculated_quantity": 24, "confirmed_allotted_quantity": None,
                "evidence_ids": ["EVD-MERGER", "EVD-CERT"],
            },
            {
                "event_id": "HOLD-ALLOTMENT", "quantity_status": "issuer_confirmed",
                "calculated_quantity": 24, "confirmed_allotted_quantity": 24,
                "evidence_ids": ["EVD-MERGER", "EVD-CERT"],
            },
        ]
        record["dividend_events"] = [{
            "event_id": "DIV-MISSING-ACK", "status": "unverified",
            "paid_amount": None, "unpaid_amount": None, "evidence_ids": [],
        }]
        record["objections"] = [{
            "authority_ref": "OBJ-SPECIMEN", "status": "open",
            "next_action": "Request exact mismatch and registrar ledger reconciliation.",
            "evidence_ids": ["EVD-BANK-VERIFY", "EVD-RTA-OBJECTION"],
        }]
        self.assertEqual(validate_case_record(record), [])
        draft = render_dossier(record)
        self.assertIn("calculated entitlement is not proof", draft)
        self.assertIn("Event HOLD-ALLOTMENT: status issuer_confirmed", draft)
        self.assertIn("independently confirmed allotment 24", draft)
        self.assertIn("status OPEN", draft)
        self.assertIn("NOT_PERFORMED", draft)
        self.assertNotIn("dividend acknowledgement received", draft.lower())

    def test_case_b_keeps_three_amounts_separate_and_17019_unidentified(self):
        record = case_record()
        record["leads"] = [
            {
                "lead_id": "LEAD-AMOUNT-17019", "lead_type": "mca_amount",
                "amount": 17019, "amount_status": "reported",
                "issuer_status": "unidentified", "evidence_ids": [],
                "missing_link": "Synthetic test: company-wise filing absent.",
            },
            {
                "lead_id": "LEAD-AMOUNT-620", "lead_type": "issuer_record",
                "amount": 620, "amount_status": "reported",
                "issuer_status": "identified", "issuer_entity_ref": "SYN-ISSUER-A",
                "evidence_ids": [],
            },
            {
                "lead_id": "LEAD-AMOUNT-36", "lead_type": "issuer_record",
                "amount": 36, "amount_status": "reported",
                "issuer_status": "identified", "issuer_entity_ref": "SYN-ISSUER-B",
                "evidence_ids": [],
            },
        ]
        self.assertEqual(validate_case_record(record), [])
        self.assertEqual(len({x["lead_id"] for x in record["leads"]}), 3)
        unknown = record["leads"][0]
        self.assertEqual(unknown["issuer_status"], "unidentified")
        self.assertNotIn("issuer_entity_ref", unknown)
        draft = render_dossier(record)
        self.assertIn("LEAD-AMOUNT-17019", draft)
        self.assertIn("unidentified", draft)
        self.assertIn("Original company-wise filing", draft)

    def test_similar_names_or_amounts_cannot_merge_lead_ids(self):
        record = case_record()
        record["leads"] = [
            {"lead_id": "LEAD-ONE", "lead_type": "mca_amount",
             "amount_status": "reported", "issuer_status": "unidentified",
             "evidence_ids": []},
            {"lead_id": "LEAD-ONE", "lead_type": "mca_amount",
             "amount_status": "reported", "issuer_status": "unidentified",
             "evidence_ids": []},
        ]
        self.assertIn("leads:duplicate_lead_id", validate_case_record(record))


if __name__ == "__main__":
    unittest.main()

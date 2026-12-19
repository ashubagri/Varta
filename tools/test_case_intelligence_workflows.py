import unittest

from case_intelligence import (
    validate_authority_route,
    validate_case_record,
    validate_dividend_event,
    validate_holding_event,
    validate_objection,
)


class CaseWorkflowValidationTests(unittest.TestCase):
    def test_calculated_entitlement_is_not_confirmed_allotment(self):
        event = {
            "quantity_status": "calculated_only",
            "calculated_quantity": 310,
            "confirmed_allotted_quantity": 310,
            "evidence_ids": ["EVD-SYN-01"],
        }
        self.assertIn(
            "holding:calculation_is_not_allotment_confirmation",
            validate_holding_event(event),
        )

    def test_issuer_confirmed_holding_requires_quantity_and_evidence(self):
        event = {"quantity_status": "issuer_confirmed"}
        errors = validate_holding_event(event)
        self.assertIn("holding:confirmed_status_requires_confirmed_quantity", errors)
        self.assertIn("holding:confirmed_status_requires_evidence", errors)

    def test_paid_dividend_requires_payment_evidence(self):
        event = {"status": "paid", "paid_amount": 250, "evidence_ids": []}
        self.assertIn("dividend:paid_status_requires_evidence", validate_dividend_event(event))

    def test_iepf_transfer_requires_date_filing_reference_and_evidence(self):
        event = {"status": "transferred_to_iepfa", "evidence_ids": []}
        errors = validate_dividend_event(event)
        self.assertIn("dividend:iepfa_transfer_requires_transfer_date", errors)
        self.assertIn("dividend:iepfa_transfer_requires_filing_reference", errors)
        self.assertIn("dividend:iepfa_transfer_requires_evidence", errors)

    def test_rta_objection_cannot_be_closed_without_disposition_evidence(self):
        objection = {
            "authority_ref": "AUTH-SYN-01",
            "next_action": "Request exact signature discrepancy",
            "status": "accepted",
            "evidence_ids": [],
        }
        self.assertIn(
            "objection:closed_status_requires_disposition_evidence",
            validate_objection(objection),
        )

    def test_verified_authority_route_requires_official_source(self):
        route = {"authority_type": "rta", "status": "verified", "official_source_evidence_ids": []}
        self.assertIn(
            "authority:verified_route_requires_official_source",
            validate_authority_route(route),
        )

    def test_case_record_rejects_unknown_evidence_reference(self):
        record = {
            "privacy_class": "private_client_case",
            "leads": [{"lead_id": "LEAD-01"}],
            "evidence": [],
            "issuer_links": [],
            "holding_events": [{"evidence_ids": ["EVD-MISSING"], "quantity_status": "not_verified"}],
            "dividend_events": [],
            "objections": [],
            "actions": [],
        }
        self.assertTrue(
            any(error.startswith("case:unknown_evidence_reference:holding_events")
                for error in validate_case_record(record))
        )

    def test_external_submission_requires_human_approval_reference(self):
        record = {
            "privacy_class": "private_client_case",
            "leads": [],
            "evidence": [],
            "issuer_links": [],
            "holding_events": [],
            "dividend_events": [],
            "objections": [],
            "actions": [{
                "action_type": "send_letter",
                "status": "completed",
                "human_approval_required": True,
            }],
        }
        self.assertIn(
            "action:external_submission_requires_approval_reference",
            validate_case_record(record),
        )

    def test_unresolved_objection_remains_open_until_authority_response(self):
        objection = {
            "authority_ref": "AUTH-SYN-02",
            "next_action": "Ask registrar to inspect its historical ledger",
            "status": "open",
            "evidence_ids": ["EVD-SYN-02"],
        }
        self.assertEqual(validate_objection(objection), [])


if __name__ == "__main__":
    unittest.main()

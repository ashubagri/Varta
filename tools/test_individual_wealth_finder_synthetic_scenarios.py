"""Schema and privacy checks for synthetic Individual Wealth Finder scenarios.

These tests validate the scenario catalogue only. They do not claim that the
browser UI performs personal investor matching or that each route is end-to-end
integrated with an official service.
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tools" / "fixtures" / "individual-wealth-finder-synthetic-scenarios.json"

REQUIRED_SCENARIOS = {
    "exact_company_name",
    "company_name_variant",
    "father_name_distinct_from_husband_name",
    "old_address_clue",
    "joint_holders",
    "duplicate_common_names",
    "former_company_name_and_merger",
    "physical_folio",
    "iepf_transferred_shares",
    "issuer_held_unpaid_dividend",
    "demat_handoff",
    "missing_or_restricted_source",
    "false_positive_candidate",
    "deceased_holder_legal_heir",
}
REQUIRED_FIELDS = {
    "id", "scenario", "private_clues", "expected_public_behavior",
    "result_category", "verification_route", "evidence_state",
    "false_positive_control",
}
FORBIDDEN_KEYS = {
    "pan", "aadhaar", "otp", "bank_account", "signature",
    "full_folio", "folio_number", "dp_client_id", "certificate_number",
    "distinctive_numbers", "certificate_image",
}


class IndividualWealthFinderSyntheticScenarioTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_all_required_scenarios_are_explicit_and_unique(self):
        names = [row["scenario"] for row in self.rows]
        self.assertEqual(set(names), REQUIRED_SCENARIOS)
        self.assertEqual(len(names), len(REQUIRED_SCENARIOS))
        ids = [row["id"] for row in self.rows]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(ids), 14)

    def test_each_scenario_has_expected_behavior_and_verification_route(self):
        for row in self.rows:
            with self.subTest(scenario=row.get("scenario")):
                self.assertTrue(REQUIRED_FIELDS.issubset(row))
                for field in ("expected_public_behavior", "result_category",
                              "verification_route", "false_positive_control"):
                    self.assertTrue(str(row[field]).strip(), field)
                self.assertIn(row["evidence_state"], {
                    "verified", "partial", "unresolved", "conflicting",
                    "restricted", "not_checked"
                })

    def test_fixture_contains_no_sensitive_identifier_fields(self):
        def walk(value, path="root"):
            if isinstance(value, dict):
                for key, child in value.items():
                    self.assertNotIn(key.lower(), FORBIDDEN_KEYS, f"{path}.{key}")
                    walk(child, f"{path}.{key}")
            elif isinstance(value, list):
                for index, child in enumerate(value):
                    walk(child, f"{path}[{index}]")
            elif isinstance(value, str):
                self.assertNotRegex(value, r"(?i)\\b(?:PAN|Aadhaar|OTP)\\s*[:=]")
                self.assertNotRegex(value, r"\\b[A-Z]{5}[0-9]{4}[A-Z]\\b")
        walk(self.rows)

    def test_father_and_husband_are_not_collapsed(self):
        row = next(r for r in self.rows
                   if r["scenario"] == "father_name_distinct_from_husband_name")
        self.assertEqual(row["private_clues"]["family_relation"], "father")
        self.assertIn("interchangeable", row["expected_public_behavior"])

    def test_restricted_and_missing_data_never_mean_no_holding(self):
        row = next(r for r in self.rows
                   if r["scenario"] == "missing_or_restricted_source")
        self.assertIn("never convert missing data to no holding",
                      row["expected_public_behavior"])

    def test_personal_routes_remain_official_handoffs(self):
        by_name = {r["scenario"]: r for r in self.rows}
        self.assertEqual(by_name["iepf_transferred_shares"]["verification_route"],
                         "official_mca_iepfa_search")
        self.assertEqual(by_name["demat_handoff"]["verification_route"],
                         "investor_authorised_dp_nsdl_cdsl")
        self.assertIn("official_issuer_or_rta",
                      by_name["physical_folio"]["verification_route"])


if __name__ == "__main__":
    unittest.main()

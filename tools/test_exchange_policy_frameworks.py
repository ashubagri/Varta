import json
import re
import unittest
from pathlib import Path


class ExchangePolicyFrameworkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).resolve().parents[1] / "data" / "forgotten-shareholders" / "exchange-policy-frameworks.json"
        cls.dataset = json.loads(path.read_text(encoding="utf-8"))

    def test_nse_framework_has_primary_provenance(self):
        self.assertEqual(self.dataset["dataset_status"], "partial_primary_evidence")
        self.assertEqual(len(self.dataset["frameworks"]), 1)
        record = self.dataset["frameworks"][0]
        self.assertEqual(record["framework_id"], "XPF-0001")
        self.assertEqual(record["circular_reference"], "NSE/CML/2026/26")
        self.assertEqual(record["document_date"], "2026-12-14")
        self.assertEqual(record["evidence_status"], "verified_primary")
        self.assertIn("nsearchives.nseindia.in", record["source_url"])

    def test_policy_framework_is_not_an_issuer_lifecycle_event(self):
        record = self.dataset["frameworks"][0]
        self.assertNotIn("issuer_id", record)
        self.assertNotIn("security_id", record)
        self.assertTrue(record["lifecycle_interpretation"]["notice_is_not_suspension"])
        self.assertTrue(record["lifecycle_interpretation"]["suspension_is_not_delisting"])
        self.assertTrue(record["lifecycle_interpretation"]["possible_compulsory_delisting_is_not_effective_delisting"])
        self.assertTrue(record["lifecycle_interpretation"]["revocation_is_distinct_from_trading_restoration"])
        self.assertTrue(record["lifecycle_interpretation"]["issuer_specific_event_requires_separate_exchange_notice"])

    def test_procedure_and_privacy_boundaries(self):
        record = self.dataset["frameworks"][0]
        procedure = " ".join(record["procedure"])
        for phrase in ("21 days", "30 days", "15 days", "six months", "seven days"):
            self.assertIn(phrase, procedure)
        serialized = json.dumps(record).lower()
        for prohibited in ("pan", "aadhaar", "folio", "bank account", "dp/client", "investor name"):
            self.assertNotRegex(serialized, rf"\\b{re.escape(prohibited)}\\b")


if __name__ == "__main__":
    unittest.main()

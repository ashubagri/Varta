import unittest

from tools.varta_research.register_contracts import audit_csv_text, normalise_csv_records
from tools.varta_research.register_catalogue import public_register_contracts, SOURCE_REVISION


CONTRACT = {
    "schema_id": "synthetic_issuer_register",
    "schema_version": 1,
    "required_columns": ["issuer_name", "isin", "record_date"],
    "optional_columns": ["exchange"],
    "key_columns": ["isin", "record_date"],
    "allow_extra_columns": False,
}


class RegisterContractTests(unittest.TestCase):

    def test_catalogue_contracts_match_captured_main_register_headers(self):
        catalogue = public_register_contracts()
        self.assertEqual(len(catalogue), 30)
        self.assertEqual(SOURCE_REVISION, "28dd4cfd42024044f71437b6bbca292653bd181e")
        for filename, contract in catalogue.items():
            with self.subTest(filename=filename):
                header = ",".join(contract["columns"]) + "\n"
                result = audit_csv_text(header, contract)
                self.assertEqual(result["status"], "schema_valid", result["errors"])
                self.assertEqual(result["schema_id"], contract["schema_id"])
                self.assertEqual(result["row_count"], 0)
                self.assertEqual(result["header"], contract["columns"])

    def test_catalogue_contracts_reject_header_drift(self):
        catalogue = public_register_contracts()
        contract = catalogue["issuer-dividend-disclosures.csv"]
        wrong_header = ",".join(contract["columns"][:1] + ["unexpected_field"] + contract["columns"][2:]) + "\n"
        result = audit_csv_text(wrong_header, contract)
        self.assertEqual(result["status"], "review_required")
        self.assertIn("required columns are missing", result["errors"])
        self.assertIn("unexpected columns are present", result["errors"])

    def test_catalogue_returns_defensive_copies(self):
        first = public_register_contracts()
        first["issuer-dividend-disclosures.csv"]["required_columns"].append("tampered")
        second = public_register_contracts()
        self.assertNotIn("tampered", second["issuer-dividend-disclosures.csv"]["required_columns"])

    def test_valid_rows_are_normalised_and_hashed(self):
        result = audit_csv_text(
            "Issuer Name, ISIN,Record Date,Exchange\nAcme Ltd,INE123A01016,2026-01-01,NSE\n",
            CONTRACT,
        )
        self.assertEqual(result["status"], "schema_valid")
        self.assertEqual(result["row_count"], 1)
        self.assertEqual(len(result["source_sha256"]), 64)
        self.assertEqual(result["header"][0], "issuer_name")

    def test_header_collision_fails_closed(self):
        result = audit_csv_text("Issuer Name,issuer-name,ISIN,Record Date\nA,A,X,2026\n", CONTRACT)
        self.assertEqual(result["status"], "review_required")
        self.assertEqual(result["normalised_header_collisions"], ["issuer_name"])

    def test_missing_required_column_is_reported(self):
        result = audit_csv_text("Issuer Name,ISIN\nA,X\n", CONTRACT)
        self.assertIn("record_date", result["missing_columns"])

    def test_unexpected_column_rejected_when_contract_is_closed(self):
        result = audit_csv_text(
            "Issuer Name,ISIN,Record Date,Unexpected\nA,X,2026,Y\n", CONTRACT
        )
        self.assertEqual(result["status"], "review_required")
        self.assertEqual(result["unexpected_columns"], ["unexpected"])

    def test_duplicate_business_key_is_reported(self):
        result = audit_csv_text(
            "Issuer Name,ISIN,Record Date\nA,X,2026\nB,X,2026\n", CONTRACT
        )
        self.assertEqual(result["duplicate_key_rows"], 1)
        self.assertEqual(result["status"], "review_required")

    def test_blank_business_key_is_reported(self):
        result = audit_csv_text("Issuer Name,ISIN,Record Date\nA,,2026\n", CONTRACT)
        self.assertEqual(result["blank_key_rows"], 1)
        self.assertEqual(result["status"], "review_required")

    def test_malformed_row_width_is_reported(self):
        result = audit_csv_text("Issuer Name,ISIN,Record Date\nA,X\n", CONTRACT)
        self.assertEqual(result["malformed_rows"], 1)
        self.assertEqual(result["status"], "review_required")

    def test_contract_requires_keys_to_be_required(self):
        invalid = {**CONTRACT, "key_columns": ["not_required"]}
        with self.assertRaises(ValueError):
            audit_csv_text("Issuer Name,ISIN,Record Date\nA,X,2026\n", invalid)

    def test_contract_rejects_duplicate_or_noncanonical_fields(self):
        for invalid in (
            {**CONTRACT, "required_columns": ["isin", "isin"]},
            {**CONTRACT, "required_columns": ["Issuer Name"]},
        ):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                audit_csv_text("Issuer Name,ISIN,Record Date\nA,X,2026\n", invalid)


    def test_record_normalisation_trims_edges_and_preserves_case(self):
        result = normalise_csv_records(
            "Issuer Name,ISIN,Record Date\n  Acme Ltd  ,ineX, 2026 \n",
            CONTRACT,
        )
        self.assertEqual(result["status"], "normalised")
        self.assertEqual(result["records"][0]["values"]["issuer_name"], "Acme Ltd")
        self.assertEqual(result["records"][0]["values"]["isin"], "ineX")

    def test_duplicate_key_groups_are_reported_without_dropping_rows(self):
        result = normalise_csv_records(
            "Issuer Name,ISIN,Record Date\nA,X,2026\nB,X,2026\n",
            CONTRACT,
        )
        self.assertEqual(result["status"], "normalised_with_duplicates")
        self.assertEqual(len(result["records"]), 2)
        self.assertEqual(result["duplicate_key_groups"], [
            {"key": ["X", "2026"], "source_rows": [2, 3]}
        ])

    def test_schema_errors_prevent_record_normalisation(self):
        result = normalise_csv_records(
            "Issuer Name,ISIN\nA,X\n",
            CONTRACT,
        )
        self.assertEqual(result["status"], "review_required")
        self.assertEqual(result["records"], [])

    def test_unicode_values_are_nfc_normalised(self):
        result = normalise_csv_records(
            "Issuer Name,ISIN,Record Date\nCafe\u0301,X,2026\n",
            CONTRACT,
        )
        self.assertEqual(result["records"][0]["values"]["issuer_name"], "Café")

    def test_identical_records_remain_separate(self):
        result = normalise_csv_records(
            "Issuer Name,ISIN,Record Date\nA,X,2026\nA,X,2026\n",
            CONTRACT,
        )
        self.assertEqual(len(result["records"]), 2)
        self.assertEqual(result["duplicate_key_groups"][0]["source_rows"], [2, 3])

    def test_maximum_row_limit_is_enforced(self):
        result = audit_csv_text(
            "Issuer Name,ISIN,Record Date\nA,X,2026\nB,Y,2027\n",
            {**CONTRACT, "max_rows": 1},
        )
        self.assertEqual(result["status"], "review_required")
        self.assertIn("maximum row count exceeded", result["errors"])


if __name__ == "__main__":
    unittest.main()

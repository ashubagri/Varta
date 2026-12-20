"""Synthetic offline tests for corporate-action entitlement arithmetic."""
import unittest

from corporate_action_entitlement import calculate_entitlement


class EntitlementTests(unittest.TestCase):
    def calc(self, **overrides):
        args = dict(action_type="bonus", eligible_quantity=100,
                    ratio_numerator=1, ratio_denominator=2,
                    effective_date="2020-01-31", rounding="floor",
                    evidence_ids=("EVID-SYN-1",))
        args.update(overrides)
        return calculate_entitlement(**args)

    def test_bonus_ratio_exact(self):
        result = self.calc()
        self.assertEqual(result.whole_share_entitlement, 50)
        self.assertEqual(result.fractional_numerator, 0)

    def test_fraction_is_preserved_without_float(self):
        result = self.calc(eligible_quantity=3, ratio_numerator=1,
                           ratio_denominator=2)
        self.assertEqual(result.whole_share_entitlement, 1)
        self.assertEqual((result.fractional_numerator, result.fractional_denominator), (1, 2))

    def test_half_up_rounding(self):
        result = self.calc(eligible_quantity=3, rounding="half_up")
        self.assertEqual(result.whole_share_entitlement, 2)

    def test_ceiling_rounding(self):
        result = self.calc(eligible_quantity=3, rounding="ceiling")
        self.assertEqual(result.whole_share_entitlement, 2)

    def test_calculation_never_confirms_allotment(self):
        result = self.calc()
        self.assertEqual(result.quantity_status, "calculated_only")
        self.assertFalse(result.actual_allotment_confirmed)

    def test_requires_primary_evidence_reference(self):
        with self.assertRaisesRegex(ValueError, "primary evidence"):
            self.calc(evidence_ids=())

    def test_rejects_invalid_denominator_and_date(self):
        with self.assertRaises(ValueError):
            self.calc(ratio_denominator=0)
        with self.assertRaises(ValueError):
            self.calc(effective_date="2020-02-31")

    def test_action_type_and_quantity_are_validated(self):
        with self.assertRaises(ValueError):
            self.calc(action_type="buyback")
        with self.assertRaises(ValueError):
            self.calc(eligible_quantity=-1)


if __name__ == "__main__":
    unittest.main()

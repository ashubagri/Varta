import unittest
from decimal import Decimal

from tools.varta_research.dividend_statistics import summarise_dividend_amounts


class DividendStatisticsTests(unittest.TestCase):
    def test_summary_for_synthetic_amount_series(self):
        result = summarise_dividend_amounts(["100.00", "200", "300"])
        self.assertEqual(result["count"], 3)
        self.assertEqual(result["total"], "600")
        self.assertEqual(result["mean"], "200")
        self.assertEqual(result["median"], "200")
        self.assertEqual(result["minimum"], "100")
        self.assertEqual(result["maximum"], "300")
        self.assertIn("does not establish individual ownership", result["warning"])

    def test_even_median_and_decimal_inputs(self):
        result = summarise_dividend_amounts([Decimal("10.25"), "20.50"])
        self.assertEqual(result["median"], "15.375")
        self.assertEqual(result["mean"], "15.375")

    def test_mean_rounding_is_explicit(self):
        result = summarise_dividend_amounts(["1", "2", "2"])
        self.assertEqual(result["mean"], "1.6667")

    def test_empty_and_invalid_amounts_fail_closed(self):
        for values, error in [
            ([], ValueError),
            (["NaN"], ValueError),
            (["Infinity"], ValueError),
            (["-1"], ValueError),
            ([True], TypeError),
            ([1.5], TypeError),
        ]:
            with self.subTest(values=values), self.assertRaises(error):
                summarise_dividend_amounts(values)


if __name__ == "__main__":
    unittest.main()

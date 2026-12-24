import unittest

from tools.varta_research.freshness import evaluate_source_freshness


class SourceFreshnessTests(unittest.TestCase):
    def test_fresh_within_exact_age_boundary(self):
        result = evaluate_source_freshness(
            "2026-12-01T00:00:00+00:00",
            "2026-12-31T00:00:00+00:00",
            30,
        )
        self.assertEqual(result["status"], "fresh")
        self.assertEqual(result["age_seconds"], 30 * 24 * 60 * 60)

    def test_stale_after_age_boundary(self):
        result = evaluate_source_freshness(
            "2026-12-01T00:00:00+00:00",
            "2027-01-01T00:00:00+00:00",
            30,
        )
        self.assertEqual(result["status"], "stale")

    def test_future_timestamp_is_not_fresh(self):
        result = evaluate_source_freshness(
            "2027-01-02T00:00:00+00:00",
            "2027-01-01T00:00:00+00:00",
            30,
        )
        self.assertEqual(result["status"], "future_timestamp")
        self.assertLess(result["age_seconds"], 0)

    def test_invalid_or_naive_timestamps_fail_closed(self):
        for retrieved, as_of in [
            ("yesterday", "2027-01-01T00:00:00+00:00"),
            ("2026-12-01T00:00:00", "2027-01-01T00:00:00+00:00"),
            ("2026-12-01T00:00:00+00:00", "2027-01-01T00:00:00"),
        ]:
            with self.subTest(retrieved=retrieved, as_of=as_of), self.assertRaises(ValueError):
                evaluate_source_freshness(retrieved, as_of, 30)

    def test_age_policy_must_be_positive_integer(self):
        for age in (0, -1, True, 1.5):
            with self.subTest(age=age), self.assertRaises(ValueError):
                evaluate_source_freshness(
                    "2026-12-01T00:00:00+00:00",
                    "2026-12-02T00:00:00+00:00",
                    age,
                )


if __name__ == "__main__":
    unittest.main()

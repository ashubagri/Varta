import unittest

from tools.varta_research.ocr_evaluation import evaluate_synthetic_ocr


class SyntheticOcrEvaluationTests(unittest.TestCase):
    def test_reports_cer_wer_overall_and_by_language(self):
        result = evaluate_synthetic_ocr([
            {"language": "eng", "reference": "annual report", "hypothesis": "annual report"},
            {"language": "hin", "reference": "दस्तावेज़", "hypothesis": "दस्तावेज"},
            {"language": "marathi", "reference": "मालकीचा पुरावा", "hypothesis": "मालकीचा पुरावा"},
            {"language": "marwari", "reference": "खातो री जानकारी", "hypothesis": "खातो जानकारी"},
        ])
        self.assertEqual(result["overall"]["samples"], 4)
        self.assertEqual(result["by_language"]["eng"]["cer"], 0.0)
        self.assertEqual(result["by_language"]["marathi"]["wer"], 0.0)
        self.assertGreater(result["by_language"]["hin"]["cer"], 0.0)
        self.assertGreater(result["by_language"]["marwari"]["wer"], 0.0)
        self.assertIn("does not measure any OCR engine", result["warning"])

    def test_unicode_nfc_and_whitespace_normalisation(self):
        result = evaluate_synthetic_ocr([
            {"language": "eng", "reference": "  Cafe\u0301   Report ",
             "hypothesis": "café report"},
        ])
        self.assertEqual(result["overall"]["cer"], 0.0)
        self.assertEqual(result["overall"]["wer"], 0.0)

    def test_output_contains_metrics_not_document_text(self):
        secret_like = "SYNTHETIC-REFERENCE-ONLY"
        result = evaluate_synthetic_ocr([
            {"language": "eng", "reference": secret_like, "hypothesis": "synthetic"},
        ])
        self.assertNotIn(secret_like, str(result))
        self.assertNotIn("reference", result["overall"])

    def test_invalid_cases_fail_closed(self):
        for cases in (
            [],
            [{"language": "mar", "reference": "x", "hypothesis": "x"}],
            [{"language": "eng", "reference": " ", "hypothesis": "x"}],
            [{"language": "hin", "reference": "x", "hypothesis": None}],
        ):
            with self.subTest(cases=cases), self.assertRaises(ValueError):
                evaluate_synthetic_ocr(cases)


if __name__ == "__main__":
    unittest.main()

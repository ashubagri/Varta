import tempfile
import unittest
from pathlib import Path

import pandas as pd

from tools.varta_research.financial_indicators import daily_wap_moving_averages
from tools.varta_research.register_audit import audit_registers


class WapMovingAverageTests(unittest.TestCase):
    def test_uses_vavg_not_close(self):
        frame = pd.DataFrame({"Date": ["2026-01-02", "2026-01-01", "2026-01-03"],
                              "VAvg": [30, 10, 20], "Close": [300, 100, 200]})
        result = daily_wap_moving_averages(frame, windows=(2,))
        self.assertEqual(result["WAP_MA_2"].iloc[1], 20)
        self.assertEqual(result["WAP_MA_2"].iloc[2], 25)
        self.assertIn("VAvg", result.attrs["moving_average_basis"])

    def test_close_only_input_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "not a substitute for WAP"):
            daily_wap_moving_averages(pd.DataFrame({"Date": ["2026-01-01"], "Close": [10]}))

    def test_missing_wap_is_not_filled_from_close(self):
        frame = pd.DataFrame({"Date": ["2026-01-01"], "VAvg": [None], "Close": [10]})
        with self.assertRaisesRegex(ValueError, "missing"):
            daily_wap_moving_averages(frame)


class RegisterAuditTests(unittest.TestCase):
    def test_reports_structure_without_claiming_source_verification(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.csv"
            path.write_text("issuer,source\\nA,official\\nA,official\\n", encoding="utf-8")
            result = audit_registers([path])
            self.assertEqual(int(result.iloc[0]["rows"]), 2)
            self.assertEqual(int(result.iloc[0]["duplicate_rows"]), 1)
            self.assertIn("SOURCE VALIDATION REQUIRED", result.iloc[0]["status"])


if __name__ == "__main__":
    unittest.main()

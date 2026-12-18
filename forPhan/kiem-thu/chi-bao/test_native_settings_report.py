# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
from pathlib import Path
import json
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import native_settings_report as report


class NativeSettingsReportTests(unittest.TestCase):
    def test_duplicate_market_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            plan = Path(d) / "plan.json"
            plan.write_text(json.dumps(dict(criteria=dict(cost_bps_round_trip=10))))
            row = dict(symbol="TEST:ABC", tf="45")
            with (patch.object(report, "verify", return_value={}),
                  patch.object(report, "read_capture", return_value=[row]),
                  patch.object(report, "analyze", return_value={}),
                  patch.object(report, "evaluate", return_value=dict(bars=0))):
                with self.assertRaisesRegex(ValueError, "Duplicate market"):
                    report.build(plan, [(Path("s"), Path("f"))] * 2, "2026-12-18T20:29:00+07:00")

    def test_receipt_failure_stops_report(self):
        with tempfile.TemporaryDirectory() as d:
            plan = Path(d) / "plan.json"
            plan.write_text(json.dumps(dict(criteria=dict(cost_bps_round_trip=10))))
            with patch.object(report, "verify", side_effect=ValueError("invalid receipt")):
                with self.assertRaisesRegex(ValueError, "invalid receipt"):
                    report.build(plan, [(Path("s"), Path("f"))], "2026-12-18T20:29:00+07:00")


if __name__ == "__main__":
    unittest.main()

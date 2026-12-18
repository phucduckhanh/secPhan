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
    def test_multiple_captures_merge_for_one_market(self):
        with tempfile.TemporaryDirectory() as d:
            plan = Path(d) / "plan.json"
            plan.write_text(json.dumps(dict(criteria=dict(cost_bps_round_trip=10),
                                            markets=[dict(symbol="TEST:ABC", timeframe="45")])))
            row = dict(symbol="TEST:ABC", tf="45", time=1)
            with (patch.object(report, "verify", return_value={}),
                  patch.object(report, "read_capture", return_value=[row]),
                  patch.object(report, "analyze", return_value={}),
                  patch.object(report, "evaluate", return_value=dict(eligible_for_review=False)) as gate):
                pairs = [(Path("s1"), Path("f1")), (Path("s2"), Path("f2"))]
                result = report.build(plan, pairs, "2026-12-18T20:29:00+07:00")
                self.assertEqual(result["results"][0]["capture_count"], 2)
                self.assertEqual(gate.call_args.args[1], pairs)
                self.assertFalse(result["coverage"]["eligible_for_review"])

    def test_coverage_requires_every_registered_market(self):
        plan = dict(markets=[dict(symbol="A", timeframe="45"), dict(symbol="B", timeframe="1D")])
        a = dict(symbol="A", timeframe="45", future_holdout=dict(eligible_for_review=True))
        b = dict(symbol="B", timeframe="1D", future_holdout=dict(eligible_for_review=False))
        partial = report.coverage_status(plan, [a])
        self.assertFalse(partial["eligible_for_review"])
        self.assertEqual(partial["missing_markets"], [["B", "1D"]])
        self.assertFalse(report.coverage_status(plan, [a, b])["eligible_for_review"])
        b["future_holdout"]["eligible_for_review"] = True
        complete = report.coverage_status(plan, [a, b])
        self.assertTrue(complete["eligible_for_review"])
        self.assertFalse(complete["release_eligible"])
        with self.assertRaises(ValueError):
            report.coverage_status(plan, [a, a])

    def test_receipt_failure_stops_report(self):
        with tempfile.TemporaryDirectory() as d:
            plan = Path(d) / "plan.json"
            plan.write_text(json.dumps(dict(criteria=dict(cost_bps_round_trip=10))))
            with patch.object(report, "verify", side_effect=ValueError("invalid receipt")):
                with self.assertRaisesRegex(ValueError, "invalid receipt"):
                    report.build(plan, [(Path("s"), Path("f"))], "2026-12-18T20:29:00+07:00")


if __name__ == "__main__":
    unittest.main()

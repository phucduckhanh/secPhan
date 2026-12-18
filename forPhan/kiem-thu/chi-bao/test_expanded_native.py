# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
from historical_pine_fixture import setUpModule, tearDownModule
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
import expand_native_pairs as pairs
import native_expanded_holdout as holdout
from research_matrix_status import build


class ExpandedNativeTests(unittest.TestCase):
    def test_archive_rejects_changed_content_and_is_idempotent(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            source = root / "capture.csv"
            source.write_bytes(b"native capture")
            digest = hashlib.sha256(source.read_bytes()).hexdigest()
            target = pairs.archive(source, "for", root / "archive", digest)
            self.assertEqual(target.read_bytes(), source.read_bytes())
            self.assertEqual(pairs.archive(source, "for", root / "archive", digest), target)
            target.write_bytes(b"changed")
            with self.assertRaises(ValueError):
                pairs.archive(source, "for", root / "archive", digest)
            source.write_bytes(b"changed")
            with self.assertRaises(ValueError):
                pairs.archive(source, "for", root / "archive", digest)

    def test_rejects_one_sided_receipt(self):
        with tempfile.TemporaryDirectory() as d:
            sec, candidate = Path(d) / "sec", Path(d) / "for"
            sec.write_text("FPSET1|receipt")
            candidate.write_text("no receipt")
            row = dict(symbol="BINANCE:BTCUSDT", tf="45")
            with patch.object(pairs, "read_capture", return_value=[row]), \
                 patch.object(pairs, "analyze", return_value={"limitations": []}):
                with self.assertRaises(ValueError):
                    pairs.build_pair(dict(sec=str(sec), **{"for": str(candidate)},
                                          symbol=row["symbol"], timeframe="45"), 10)

    def test_rejects_wrong_chart_before_scoring(self):
        with tempfile.TemporaryDirectory() as d:
            source = Path(d) / "capture"
            source.write_text("capture")
            with patch.object(pairs, "read_capture", return_value=[dict(symbol="OTHER:ABC", tf="45")]):
                with self.assertRaises(ValueError):
                    pairs.build_pair(dict(sec=str(source), **{"for": str(source)},
                                          symbol="BINANCE:BTCUSDT", timeframe="45"), 10)

    def test_frozen_plan_covers_all_inspected_contexts(self):
        plan = json.loads((ROOT / "forPhan/kiem-thu/native-expanded-plan-20261218.json").read_text())
        self.assertEqual(plan, holdout.registration(plan["cutoff_ms"]))
        self.assertTrue(all(m["last_inspected_time"] < plan["cutoff_ms"] for m in plan["markets"]))
        self.assertFalse(plan["release_eligible"])
        with self.assertRaises(ValueError):
            holdout.registration(min(m["last_inspected_time"] for m in plan["markets"]))
        plan["criteria"]["min_closed_trades_each"] = 0
        with self.assertRaises(ValueError):
            holdout.evaluate(plan, [], "BINANCE:BTCUSDT", "45")

    def test_matrix_distinguishes_settings_receipts(self):
        report = build()
        rows = report["rows"]
        self.assertEqual(report["coverage"]["expected"], len(rows))
        self.assertEqual(report["coverage"]["native_pairs"], sum(bool(r["native_pair_report"]) for r in rows))
        for row in rows:
            if row["native_settings_receipt"]:
                self.assertTrue(row["native_pair_report"])
                data = json.loads((ROOT / "nghien-cuu-chung/doi-chieu" / row["native_pair_report"]).read_text())
                if row["native_settings_overlap_report"]:
                    review = json.loads((ROOT / "nghien-cuu-chung/doi-chieu" / row["native_settings_overlap_report"]).read_text())
                    self.assertTrue(any(r["reference_report"] == row["native_pair_report"] and r["overlap"]["bars"] >= 250
                                        for r in review["results"]))
                else:
                    self.assertTrue(data["settings_receipt_verified"])
        self.assertEqual(report["coverage"]["promoted"], 0)


if __name__ == "__main__":
    unittest.main()

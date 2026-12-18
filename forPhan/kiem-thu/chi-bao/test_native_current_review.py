# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
from historical_pine_fixture import setUpModule, tearDownModule
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
import native_review_current as current
import native_settings_fast_probe as fast
from tv_audit_capture import SOURCES, sha


class CurrentNativeReviewTests(unittest.TestCase):
    def test_fast_probe_checks_inputs_once_and_keeps_original_capture_schema(self):
        for tag in ("sec", "for"):
            source, digest = fast.generate(tag)
            self.assertEqual(source.count("    fpDefaultsMatch := "), len(fast.original.defaults(tag)))
            self.assertIn("bar_index >= last_bar_index - 599", source)
            self.assertIn("FPSET2|" + tag + "|" + sha(SOURCES[tag]) + "|" + digest, source)
            self.assertIn("FPAUDIT1|" + tag + "|" + sha(SOURCES[tag]), source)

    def test_fast_receipt_requires_matching_source_and_default_inputs(self):
        _, digest = fast.generate("for")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "log.csv"
            lines = [f"FPAUDIT1|for|{sha(SOURCES['for'])}|TEST:ABC|45|{i*60}|{i*60+60}|1|2|1|2|0|na|na|na|{i*60+60}|END"
                     for i in range(300)]
            receipt = f"FPSET2|for|{sha(SOURCES['for'])}|{digest}|{299*60}|1|END"
            path.write_text("\n".join(lines + [receipt]))
            self.assertEqual(fast.verify(path, "for")["probe"], "fast_600")
            path.write_text("\n".join(lines + [receipt.replace("|1|END", "|0|END")]))
            with self.assertRaises(ValueError):
                fast.verify(path, "for")
            path.write_text("\n".join(lines + [receipt, receipt]))
            with self.assertRaises(ValueError):
                fast.verify(path, "for")

    def test_new_plan_follows_all_inspected_data(self):
        plan = json.loads((ROOT / "forPhan/kiem-thu/native-current-plan-20261218.json").read_text())
        self.assertEqual(plan, current.registration(plan["cutoff_ms"]))
        self.assertEqual(len(plan["markets"]), 24)
        self.assertTrue(all(m["last_inspected_time"] < plan["cutoff_ms"] for m in plan["markets"]))
        with self.assertRaises(ValueError):
            current.registration(max(m["last_inspected_time"] for m in plan["markets"]))
        plan["criteria"]["min_closed_trades_each"] = 0
        with self.assertRaises(ValueError):
            current.evaluate(plan, [], "BINANCE:BTCUSDT", "60")


if __name__ == "__main__":
    unittest.main()

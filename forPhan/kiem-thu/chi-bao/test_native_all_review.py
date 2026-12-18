# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
from historical_pine_fixture import setUpModule, tearDownModule
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
from native_window_pairs import common_window
import native_review_all as current


def bar(t):
    return dict(symbol="TEST:ABC", tf="45", time=t, close_time=t+1,
                o=1, h=2, l=1, c=2, code=0, entry=None, stop=None, exit=None, event_time=t+1)


class NativeAllReviewTests(unittest.TestCase):
    def test_trims_only_edges_and_records_them(self):
        a = [bar(i) for i in range(300)]
        b = [bar(i) for i in range(2, 303)]
        windows, edges = common_window(a, b)
        self.assertEqual(windows[0], windows[1])
        self.assertEqual(len(windows[0]), 298)
        self.assertEqual(edges["sec"]["dropped_start"], 2)
        self.assertEqual(edges["for"]["dropped_end"], 3)

    def test_rejects_internal_gap_and_ohlc_change(self):
        a = [bar(i) for i in range(300)]
        b = [bar(i) for i in range(300) if i != 150]
        with self.assertRaises(ValueError):
            common_window(a, b)
        b = [bar(i) for i in range(300)]
        b[150]["h"] = 3
        with self.assertRaises(ValueError):
            common_window(a, b)

    def test_registration_covers_all_and_rejects_tampering(self):
        plan = json.loads((ROOT / "forPhan/kiem-thu/native-all-plan-20261218.json").read_text())
        self.assertEqual(plan, current.registration(plan["cutoff_ms"]))
        self.assertEqual(len(plan["markets"]), 96)
        self.assertTrue(all(m["last_inspected_time"] < plan["cutoff_ms"] for m in plan["markets"]))
        with self.assertRaises(ValueError):
            current.registration(max(m["last_inspected_time"] for m in plan["markets"]))
        plan["criteria"]["min_closed_trades_each"] = 0
        with self.assertRaises(ValueError):
            current.evaluate(plan, [], "BINANCE:BTCUSDT", "1")


if __name__ == "__main__":
    unittest.main()

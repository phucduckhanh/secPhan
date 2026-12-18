# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
from historical_pine_fixture import setUpModule, tearDownModule
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import native_holdout_gate as gate


def metrics(trades=30, expectancy=.2, dd=2, precision=.6, recall=.6):
    return dict(trade=dict(trades=trades, expectancy_r=expectancy, drawdown_r=dd),
                signals=dict(precision=precision, recall=recall))


class NativeHoldoutGateTests(unittest.TestCase):
    def test_requires_all_criteria(self):
        sec, candidate = metrics(expectancy=.1), metrics()
        folds = [dict(sec=sec, **{"for": candidate}) for _ in range(3)]
        self.assertEqual(gate.decision(sec, candidate, folds), [])
        self.assertIn("insufficient_folds", gate.decision(sec, candidate, folds[:2]))
        self.assertIn("insufficient_closed_trades", gate.decision(sec, metrics(trades=29), folds))
        self.assertIn("drawdown_above_limit", gate.decision(sec, metrics(dd=2.3), folds))
        self.assertIn("recall_below_limit_or_unavailable",
                      gate.decision(sec, metrics(recall=None), folds))
        self.assertIn("expectancy_not_above_sec", gate.decision(sec, sec, folds))

    def test_registration_follows_inspected_bars_and_detects_changes(self):
        ref = json.loads(gate.REFERENCE.read_text())
        last = max(r["last_time"] for r in ref["results"])
        with self.assertRaises(ValueError):
            gate.make_plan(gate.REFERENCE, last)
        plan = gate.make_plan(gate.REFERENCE, last+1)
        plan["criteria"]["min_closed_trades_each"] = 1
        with self.assertRaises(ValueError):
            gate.evaluate(plan, [], "BINANCE:BTCUSDT", "45")

    def test_committed_registration_matches_sources(self):
        path = gate.ROOT / "forPhan/kiem-thu/native-holdout-plan-20261218.json"
        plan = json.loads(path.read_text())
        self.assertEqual(plan, gate.make_plan(gate.REFERENCE, plan["cutoff_ms"]))

    def test_historical_bars_do_not_count_and_unmatched_future_is_rejected(self):
        market = dict(symbol="TEST:ABC", timeframe="45")
        def row(t):
            return dict(symbol="TEST:ABC", tf="45", time=t, close_time=t+1,
                        o=1, h=2, l=1, c=2, code=0)
        with patch.object(gate, "read_capture", side_effect=[ [row(1)], [row(1)] ]):
            self.assertEqual(gate.merge_pairs([(Path("s"), Path("f"))], market, 10), ([], []))
        with patch.object(gate, "read_capture", side_effect=[ [row(11)], [row(12)] ]):
            with self.assertRaises(ValueError):
                gate.merge_pairs([(Path("s"), Path("f"))], market, 10)


if __name__ == "__main__":
    unittest.main()

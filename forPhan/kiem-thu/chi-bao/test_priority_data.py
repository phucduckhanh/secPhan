import math
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from priority_coverage import aggregate
from pilot_priority_st import supertrend, replay, metrics, evaluate


def candles(n):
    result = []
    for i in range(n):
        c = 100 + 10 * math.sin(i / 6)
        result.append((i * 60000, c, c + 0.5, c - 0.5, c, 1.0))
    return result


class PriorityDataTests(unittest.TestCase):
    def test_complete_buckets_only(self):
        bars = candles(16)
        result = list(aggregate(bars[1:], 5))
        self.assertEqual([r[0] for r in result], [300000, 600000])
        self.assertEqual(result[0][5], 5)

    def test_supertrend_is_causal(self):
        bars = candles(700)
        self.assertEqual(supertrend(bars, 10, 3)[:400], supertrend(bars[:400], 10, 3))

    def test_cost_reduces_returns(self):
        bars = candles(700)
        free, paid = replay(bars, 10, 3, 0), replay(bars, 10, 3, 5)
        self.assertTrue(free)
        self.assertEqual(len(free), len(paid))
        self.assertTrue(all(a["r"] > b["r"] for a, b in zip(free, paid)))

    def test_fold_boundaries_and_crossing_trades(self):
        bars = candles(1000)
        folds = evaluate(bars)
        self.assertEqual(len(folds), 4)
        for fold in folds:
            self.assertEqual(fold["train"][1], fold["validation"][0])
            self.assertEqual(fold["validation"][1], fold["oos"][0])
        self.assertTrue(all(a["oos"][1] == b["oos"][0] for a, b in zip(folds, folds[1:])))
        crossing = [dict(entry_bar=4, exit_bar=6, r=1, mfe=2, mae=1)]
        self.assertEqual(metrics(crossing, 5, 10)["trades"], 0)


if __name__ == "__main__":
    unittest.main()

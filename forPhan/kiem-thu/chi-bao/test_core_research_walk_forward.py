# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from core_research_walk_forward import features, replay, metrics, evaluate, VARIANTS


def bars(n):
    out = []
    for i in range(n):
        c = 100 + i * .02 + 3 * __import__("math").sin(i / 8)
        out.append((i * 60000, c - .1, c + .5, c - .5, c, 100))
    return out


class CoreResearchTests(unittest.TestCase):
    def test_features_do_not_use_future_bars(self):
        data = bars(800)
        full, ema, atr = features(data, 10, 3)
        prefix, pe, pa = features(data[:500], 10, 3)
        for key in VARIANTS:
            self.assertEqual(full[key][:500], prefix[key])
        self.assertEqual(ema[:500], pe)
        self.assertEqual(atr[:500], pa)
        self.assertIsNone(atr[12])
        self.assertIsNotNone(atr[13])

    def test_next_open_and_costs(self):
        data = bars(500)
        signals, ema, atr = features(data, 10, 3)
        manual = [0] * len(data)
        manual[220] = 1
        trades = replay(data, manual, ema, atr, 200, 500)
        self.assertEqual(trades[0]["entry_bar"], 221)
        self.assertEqual(trades[0]["entry"], data[221][1])
        self.assertLess(metrics(trades, 20)["expectancy_r"], metrics(trades, 5)["expectancy_r"])
        self.assertEqual(replay(data, manual, ema, atr, 200, 221), [])

    def test_oos_is_chronological_and_disjoint(self):
        folds = evaluate(bars(1200), 10, 3, 10)
        self.assertEqual(len(folds), 4)
        last = 0
        for f in folds:
            self.assertLess(f["train"][1], f["validation"][0])
            self.assertLess(f["validation"][1], f["oos"][0])
            self.assertGreaterEqual(f["oos"][0], last)
            last = f["oos"][1]


if __name__ == "__main__":
    unittest.main()

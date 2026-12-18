# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
from breakout_entry_proxy import replay, summarize


def fixture():
    bars, st, mom, children = [], [], [], []
    for i in range(240):
        direction = 1 if i < 210 or i >= 225 else -1
        price = 100 + i * 0.1 if direction == 1 else 150 - i * 0.1
        bars.append([i * 2700000, price, price + 1, price - 1, price, 10])
        st.append((direction, price - direction * 2))
        mom.append(float(direction) * (1 + i / 100))
        children.append([])
    return bars, st, mom, children


class BreakoutProxyTests(unittest.TestCase):
    def test_cost_reduces_expectancy(self):
        trades = [dict(entry=100, exit=102, direction=1, risk=2, mfe=1, mae=0)]
        self.assertLess(summarize(trades, 20)["expectancy_r"],
                        summarize(trades, 5)["expectancy_r"])

    def test_prefix_is_causal_and_crossing_trades_excluded(self):
        features = fixture()
        short = replay(features, 20, False, 200, 230, False)
        long = replay(features, 20, False, 200, 240, False)
        self.assertEqual(short, long[:len(short)])
        self.assertTrue(short)
        self.assertEqual(replay(features, 20, False, 211, 240, False), [])

    def test_chart_exit_does_not_add_reentries_after_each_flip(self):
        features = fixture()
        self.assertEqual(replay(features, 20, False, 200, 240, False),
                         replay(features, 20, True, 200, 240, False))


if __name__ == "__main__":
    unittest.main()

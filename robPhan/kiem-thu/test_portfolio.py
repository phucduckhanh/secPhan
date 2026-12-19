import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from research_portfolio import rank, simulate


def trade(start, end, exit_price=110):
    return dict(time=start, exit_time=end, entry=100, stop=90, side=1, exit=exit_price)


class PortfolioTests(unittest.TestCase):
    def test_ranking_excludes_unclosed_training_trades(self):
        data = {"A": ([], [trade(1, 2), trade(3, 4), trade(5, 6), trade(7, 20, 1000)])}
        self.assertEqual(rank(data, 0, 10, 0), [("A", 3.0, 3)])

    def test_slot_limit_and_exit_before_entry(self):
        data = {"A": ([], [trade(1, 3)]), "B": ([], [trade(2, 4)]),
                "C": ([], [trade(3, 5)])}
        result = simulate(data, ["A", "B", "C"], 0, 6, 1, 0, 100)
        self.assertEqual(result["closed_trades"], 2)
        self.assertAlmostEqual(result["return_pct"], 2.01)

    def test_group_cap_blocks_third_same_group(self):
        symbols = ["BINANCE:BTCUSDT", "BINANCE:ETHUSDT", "BINANCE:SOLUSDT"]
        data = {s: ([], [trade(1, 5)]) for s in symbols}
        result = simulate(data, symbols, 0, 6, 4, 0, 100, .02)
        self.assertEqual(result["closed_trades"], 2)

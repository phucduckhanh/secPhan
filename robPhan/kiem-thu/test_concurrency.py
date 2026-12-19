import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from research_concurrency import replay, stop_replay


class ConcurrencyTests(unittest.TestCase):
    def test_stop_uses_worse_gap_and_ignores_prices_after_exit(self):
        trade = dict(time=1, entry=100, stop=90, side=1, exit_time=8, exit=105)
        rows = [dict(time=1, close_time=4, o=85, l=80, h=95)]
        self.assertEqual(stop_replay(rows, [trade])[0]["exit"], 85)
        trade["exit_time"] = 3
        self.assertEqual(stop_replay(rows, [trade])[0]["exit"], 105)

    def test_group_limit_blocks_correlated_entry(self):
        t = dict(time=1, entry=100, stop=90, side=1, exit_time=2, exit=110)
        events = [(1, 2, 0, "BINANCE:BTCUSDT", 0, t),
                  (1, 2, 1, "BINANCE:ETHUSDT", 0, t),
                  (2, 1, 0, "BINANCE:BTCUSDT", 0, t),
                  (2, 1, 1, "BINANCE:ETHUSDT", 0, t)]
        result = replay(events, 2, .5, 10, 100, 1, 1, .5)
        self.assertEqual((result["closed"], result["skipped"]), (1, 1))

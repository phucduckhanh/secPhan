"""Tests for the exploratory fixed-window labels and signal matching."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from measure_priority_moves import atr_series, move_blocks, signal_metrics


class PriorityMoves(unittest.TestCase):
    def test_atr_uses_only_past_bars(self):
        bars = [(i, 100, 101, 99, 100, 1) for i in range(20)]
        self.assertEqual(atr_series(bars)[:13], [None]*13)
        self.assertEqual(atr_series(bars)[13:], [2.0]*7)
        self.assertEqual(atr_series(bars[:16]), atr_series(bars)[:16])

    def test_target_and_ambiguous_bar(self):
        bars = [(i, 100, 101, 99, 100, 1) for i in range(20)]
        bars[15] = (15, 100, 105, 99, 104, 1)
        self.assertEqual(move_blocks(bars, 13, 17, horizon=3), [(13, 17, 1, 15)])
        bars[15] = (15, 100, 105, 97, 100, 1)
        self.assertEqual(move_blocks(bars, 13, 17, horizon=3), [])

    def test_late_and_duplicate_signals_do_not_match(self):
        states = [(-1, 0), (1, 0), (-1, 0), (1, 0), (-1, 0), (1, 0)]
        m = signal_metrics(states, [(1, 6, 1, 3)])
        self.assertEqual(m["signals"], 5)
        self.assertEqual(m["matched"], 1)
        self.assertEqual(m["precision"], 0.2)
        self.assertEqual(m["recall"], 1)
        self.assertEqual(m["latency_bars"], 0)

    def test_watchlist_matches_research_catalog(self):
        root = Path(__file__).resolve().parents[2]
        sys.path.insert(0, str(root / "nghien-cuu"))
        from forphan_research_catalog import INSTRUMENTS
        expected = [f"{x.feed}:{x.ticker}" for x in INSTRUMENTS]
        self.assertEqual((root / "tradingview/forPhan-watchlist.txt").read_text().strip().split(","), expected)
        self.assertEqual((root.parent / "secPhan/tradingview/secPhan-watchlist.txt").read_text().strip().split(","), expected)


if __name__ == "__main__":
    unittest.main()

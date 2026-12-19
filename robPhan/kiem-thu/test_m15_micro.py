import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from research_m15_micro import exit_trade, MINUTE


class MicroExitTests(unittest.TestCase):
    def test_confirmation_uses_only_closed_bars(self):
        raw = [(i*MINUTE, 100, 101, 99, 100, 1) for i in range(6)]
        states = {MINUTE: (-1, 105), 2*MINUTE: (-1, 105)}
        result = exit_trade(raw, 0, 5, 1, 90, states, 1, 2)
        self.assertEqual((result["time"], result["reason"]), (2*MINUTE, "micro"))

    def test_stop_precedes_later_signal(self):
        raw = [(0, 100, 101, 89, 95, 1), (MINUTE, 95, 100, 94, 99, 1)]
        result = exit_trade(raw, 0, 1, 1, 90, {MINUTE: (-1, 105)}, 1, 1)
        self.assertEqual((result["price"], result["reason"]), (90, "stop"))

    def test_gap_fills_at_open(self):
        raw = [(0, 100, 101, 99, 100, 1), (MINUTE, 85, 90, 80, 88, 1)]
        result = exit_trade(raw, 0, 1, 1, 90, {})
        self.assertEqual((result["price"], result["reason"]), (85, "gap_stop"))

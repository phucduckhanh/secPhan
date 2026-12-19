import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from research_four_symbols import SYMBOLS, simulate


class FourSymbolTests(unittest.TestCase):
    def test_four_positions_can_overlap_with_shared_crypto_budget(self):
        t = dict(entry=100, stop=90, side=1)
        events = [(60000, 2, i, s, 0, t) for i, s in enumerate(SYMBOLS)]
        events += [(120000, 0, i, s, 101, None) for i, s in enumerate(SYMBOLS)]
        r = simulate(events, 4, .25, 1, .5, 20, 100)
        self.assertEqual(r["max_positions"], 4)
        self.assertEqual(r["max_entries_same_timestamp"], 4)
        self.assertGreater(r["four_positions_minutes"], 0)
        self.assertLessEqual(r["max_reserved_risk_pct"], 1.01)

    def test_two_slots_block_extra_entries(self):
        t = dict(entry=100, stop=90, side=1)
        events = [(60000, 2, i, s, 0, t) for i, s in enumerate(SYMBOLS)]
        r = simulate(events, 2, .25, 1, .5, 20, 100)
        self.assertEqual((r["max_positions"], r["blocked"]), (2, 2))

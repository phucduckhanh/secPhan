import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from research_partial_exit import MINUTE, outcome, triggers


class PartialExitTests(unittest.TestCase):
    def test_profit_gate_waits_for_open_and_never_after_base(self):
        raw = [(i*MINUTE, p, p+1, p-1, p, 1)
               for i, p in enumerate((100, 103, 106, 111, 120))]
        states = {1: {i*MINUTE: (-1, 110) for i in range(1, 5)}, 5: {}}
        found = triggers(raw, 0, dict(time=3*MINUTE), 1, 90, states)
        self.assertEqual(found["M1x1", "any"]["time"], MINUTE)
        self.assertEqual(found["M1x1", "profit_0.5R"]["time"], 2*MINUTE)
        self.assertNotIn(("M1x1", "profit_1R"), found)

    def test_partial_cost_and_remainder(self):
        t = dict(entry=100, stop=90, side=1, base=dict(price=120),
                 triggers={("M1x1", "any"): dict(price=110)})
        r, base, hit = outcome(t, "M1x1", "any", .5, 0, 0)
        self.assertTrue(hit)
        self.assertAlmostEqual(r, 1.5)
        self.assertEqual(base, 2)
        r_cost, _, _ = outcome(t, "M1x1", "any", .5, 0, 2)
        self.assertLess(r_cost, r)

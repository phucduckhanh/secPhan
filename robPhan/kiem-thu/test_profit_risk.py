import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from research_four_symbols import SYMBOLS, simulate as reference
from research_profit_risk import simulate


class ProfitRiskTests(unittest.TestCase):
    def test_matches_reference_and_counts_turnover(self):
        trades = [dict(entry=100, stop=90, side=1, exit=110),
                  dict(entry=100, stop=110, side=-1, exit=95)]
        events = [(60000, 2, i, SYMBOLS[i], 0, t) for i, t in enumerate(trades)]
        events += [(120000, 1, i, SYMBOLS[i], 0, t) for i, t in enumerate(trades)]
        got = simulate(events, 2, .5, 1, .5, 20, 100)
        expected = reference(events, 2, .5, 1, .5, 20, 100)
        self.assertAlmostEqual(got["return_pct"], expected["return_pct"])
        self.assertAlmostEqual(got["mtm_dd_pct"], expected["mtm_dd_pct"])
        self.assertEqual((got["buys"], got["sells"], got["closed"]), (1, 1, 2))
        self.assertGreater(got["turnover_initial_equity"], 0)

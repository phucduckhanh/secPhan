import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "nghien-cuu"))
from sizing import size_lots, scenario


class SizingTests(unittest.TestCase):
    def test_risk_and_margin_both_limit(self):
        self.assertEqual(size_lots(100, 100, 0, 50, 100, .01, 10, .01), .5)
        self.assertEqual(size_lots(100, 100, 25, 1000, 100, .01, 10, .01), .8)

    def test_minimum_and_invalid(self):
        self.assertEqual(size_lots(1, 1000, 0, 100, 10, .01, 10, .01), 0)
        self.assertEqual(size_lots(float("nan"), 100, 0, 100, 10, .01, 10, .01), 0)

    def test_portfolio_limits(self):
        for leverage in (20, 50, 100):
            row = scenario(leverage, .25, 1, 12, 10)
            self.assertLessEqual(row["risk_pct_total"], 4+1e-9)
            self.assertLessEqual(row["margin_pct_total"], 20+1e-9)
            self.assertLessEqual(row["opened"], 12)

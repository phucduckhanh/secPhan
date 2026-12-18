import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "nghien-cuu"))
from forphan_stock_exit_references import STOCK_EXIT_REFERENCES, find_stock_reference

PINE = (ROOT / "tradingview/forPhan.pine").read_text()


class StockReferenceTests(unittest.TestCase):
    def test_reference_context(self):
        self.assertEqual(find_stock_reference("BATS", "AMZN", "240")[3], 1)
        self.assertEqual(find_stock_reference("HOSE", "FPT", "1D")[3], 0)
        self.assertIsNone(find_stock_reference("NASDAQ", "AAPL", "D"))
        self.assertIsNone(find_stock_reference("BATS", "AAPL", "240"))

    def test_references_are_not_live_rules(self):
        self.assertEqual(len({r[:3] for r in STOCK_EXIT_REFERENCES}), len(STOCK_EXIT_REFERENCES))
        for name in ("stockExitRules", "stockExitRule", "f_stockExitRule", "forphan_stock_exit_references"):
            self.assertNotIn(name, PINE)
        self.assertIn('activeProfile >= 3 ? " · ST theo nhóm"', PINE)
        self.assertIn('activeProfile != 0 ? " · ST riêng mã"', PINE)


if __name__ == "__main__":
    unittest.main()

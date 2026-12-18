import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "nghien-cuu"))
from forphan_stock_exit_profiles import STOCK_EXIT_PROFILES, find_stock_exit, pine_rules

PINE = (ROOT / "tradingview/forPhan.pine").read_text()


class StockExitProfilesTests(unittest.TestCase):
    def test_exact_context(self):
        self.assertEqual(find_stock_exit("BATS", "AMZN", "240")[3], 1)
        self.assertEqual(find_stock_exit("HOSE", "FPT", "1D")[3], 0)
        self.assertIsNone(find_stock_exit("NASDAQ", "AAPL", "D"))
        self.assertIsNone(find_stock_exit("BATS", "AAPL", "240"))
        self.assertIsNone(find_stock_exit("BATS", "AMZN", "5"))

    def test_pine_matches_catalog(self):
        rules = re.search(r'string stockExitRules = "([^"]+)"', PINE).group(1)
        self.assertEqual(rules, pine_rules())
        self.assertEqual(len({r[:3] for r in STOCK_EXIT_PROFILES}), len(STOCK_EXIT_PROFILES))

    def test_scope_and_panel(self):
        context = re.search(r'bool stockExitContext = (.*)', PINE).group(1)
        for guard in ('personalOn', 'isStock', 'chart.is_standard', 'syminfo.session == "regular"',
                      'side == "Chỉ BUY"', 'not filterRef', 'not m1Buy', 'not m1Sell', 'not m1Exit'):
            self.assertIn(guard, context)
        self.assertIn('bool stockExitActive = ltfByGroup and stockExitRule != -1', PINE)
        self.assertIn('stockExitActive ? " · riêng mã"', PINE)
        self.assertIn('Học từ secPhan, khảo sát chưa xác nhận ngoài mẫu.', PINE)


if __name__ == "__main__":
    unittest.main()

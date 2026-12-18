# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
from build_breakout_lab import build, SOURCE, OUTPUT


class BreakoutLabTests(unittest.TestCase):
    def test_generated_file_is_current(self):
        self.assertEqual(OUTPUT.read_text(), build(SOURCE.read_text()))

    def test_opt_in_and_isolated(self):
        lab = OUTPUT.read_text()
        self.assertIn('fpBreakEntryOn = input.bool(false', lab)
        self.assertIn('"forPhanBreakLab:" + kind', lab)
        self.assertNotIn('fpBreakEntryOn', SOURCE.read_text())
        self.assertIn('if fpBreakEntryOn and (m1Buy or m1Sell or m1Exit)', lab)

    def test_entry_uses_existing_risk_engine(self):
        lab = OUTPUT.read_text()
        self.assertIn('(flip or fpBreakEntry) and sideOk and chartSideOn and f_agree(trend)', lab)
        self.assertIn('not exitEvent and not flip', lab)
        self.assertIn('(close - stLine) * trend > 0', lab)
        self.assertIn('initialSL := stLine', lab)
        self.assertIn('earlyBuyEvent := earlyBuyEvent and not fpBreakEntry', lab)


if __name__ == "__main__":
    unittest.main()

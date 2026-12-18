# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from build_filter_lab import build, SOURCE, OUTPUT, replace_once


class FilterLabTests(unittest.TestCase):
    def test_generated_source_matches(self):
        self.assertEqual(build(SOURCE.read_text()), OUTPUT.read_text())

    def test_lab_is_separate_and_off_by_default(self):
        lab = build(SOURCE.read_text())
        self.assertIn('indicator("forPhan Lab"', lab)
        self.assertIn('fpLabFilter = input.string("Tắt"', lab)
        self.assertEqual(lab.count("and f_fpLabGate(trend)"), 1)
        self.assertNotIn("f_fpLabGate", SOURCE.read_text())
        self.assertIn("Copyright", lab)

    def test_changed_anchor_fails_closed(self):
        with self.assertRaises(ValueError):
            replace_once("a a", "a", "b")


if __name__ == "__main__":
    unittest.main()

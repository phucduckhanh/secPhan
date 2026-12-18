import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("forphan_risk_model", ROOT / "nghien-cuu/forphan_risk_model.py")
MODEL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODEL)


class ForPhanRiskModelTests(unittest.TestCase):
    def test_all_groups_have_profiles(self):
        self.assertEqual(set(MODEL.PROFILES), set(range(5)))

    def test_sl_stays_on_correct_side(self):
        self.assertLess(MODEL.simulated_sl(1, 1, 100, 96, 95, 2), 100)
        self.assertGreater(MODEL.simulated_sl(1, -1, 100, 104, 105, 2), 100)

    def test_tp_is_independent_from_sl(self):
        self.assertEqual(MODEL.tp_max(1, 100, 2, 110, 108, 0.1), 110)
        self.assertEqual(MODEL.tp_max(-1, 100, 2, 90, 92, 0.1), 90)

    def test_ladder_is_ordered_for_both_directions(self):
        long_tp = MODEL.tp_ladder(1, 1, 100, 120)
        short_tp = MODEL.tp_ladder(1, -1, 100, 80)
        self.assertLess(long_tp[0], long_tp[1]); self.assertLess(long_tp[1], long_tp[2])
        self.assertGreater(short_tp[0], short_tp[1]); self.assertGreater(short_tp[1], short_tp[2])

    def test_trailing_waits_for_tp1_and_never_crosses_entry(self):
        active, level = MODEL.trailing(1, 1, 100, 105, 2, 108, True)
        self.assertFalse(active); self.assertEqual(level, 100)
        active, level = MODEL.trailing(1, 1, 100, 115, 2, 108, True)
        self.assertTrue(active); self.assertGreaterEqual(level, 100)

    def test_updates_are_monotonic_for_long_and_short(self):
        self.assertEqual(MODEL.monotonic_update(1, 95, 93, 120, 118), (95, 120))
        self.assertEqual(MODEL.monotonic_update(1, 95, 97, 120, 125), (97, 125))
        self.assertEqual(MODEL.monotonic_update(-1, 105, 107, 80, 82), (105, 80))
        self.assertEqual(MODEL.monotonic_update(-1, 105, 103, 80, 75), (103, 75))


if __name__ == "__main__":
    unittest.main()

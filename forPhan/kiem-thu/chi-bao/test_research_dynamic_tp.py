# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import research_dynamic_tp as lab


class DynamicTPTests(unittest.TestCase):
    def test_aggregate_requires_complete_buckets(self):
        bars = [(i * 60000, 100, 102, 99, 101) for i in range(11)]
        self.assertEqual(len(lab.aggregate(bars, 5)), 2)
        self.assertEqual(lab.features_5m(bars), {})

    def test_features_do_not_use_future_bars(self):
        bars = [(i * 60000, 100+i, 102+i, 99+i, 101+i) for i in range(100)]
        prefix = lab.features_5m(bars[:50])
        full = lab.features_5m(bars)
        self.assertEqual(prefix, {t: v for t, v in full.items() if t <= 50*60000})

    @patch.object(lab, "COST", 0)
    @patch.object(lab, "HORIZON", 20)
    def test_stop_wins_ambiguous_minute_and_gap(self):
        bars = [(i*60000, 100, 130, 89, 100) for i in range(20)]
        self.assertAlmostEqual(lab.simulate(bars, 0, 10, {}, "fixed_2R"), -1)
        # A later gap below the stop fills at the worse open.
        bars[0] = (0, 100, 105, 95, 100)
        bars[1] = (60000, 85, 90, 80, 85)
        self.assertAlmostEqual(lab.simulate(bars, 0, 10, {}, "fixed_2R"), -1.5)

    @patch.object(lab, "COST", 0)
    @patch.object(lab, "HORIZON", 20)
    def test_wait_uses_next_open_after_closed_features(self):
        bars = [(i*60000, 105 if i < 10 else 103 if i < 15 else 102,
                 106, 101, 104) for i in range(20)]
        bars[0] = (0, 100, 110, 99, 105)
        features = {0: (100, 90, True), 5*60000: (105, 106, False),
                    10*60000: (104, 106, False), 15*60000: (103, 106, False)}
        self.assertAlmostEqual(lab.simulate(bars, 0, 10, features, "dynamic_0"), .6)
        self.assertAlmostEqual(lab.simulate(bars, 0, 10, features, "dynamic_1"), .44)
        self.assertAlmostEqual(lab.simulate(bars, 0, 10, features, "dynamic_2"), .36)


if __name__ == "__main__":
    unittest.main()

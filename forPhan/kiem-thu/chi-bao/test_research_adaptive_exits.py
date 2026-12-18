# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import research_adaptive_exits as lab


class AdaptiveExitTests(unittest.TestCase):
    def test_features_are_causal(self):
        bars = [(i*60000, 100+i, 102+i, 99+i, 101+i) for i in range(100)]
        prefix = lab.features(bars[:75])
        self.assertEqual(prefix, {t: f for t, f in lab.features(bars).items() if t <= 75*60000})

    @patch.object(lab.base, "HORIZON", 20)
    @patch.object(lab.base, "COST", 0)
    def test_adaptive_wait_distinguishes_weak_and_strong_break(self):
        bars = [(i*60000, 105 if i < 10 else 103, 106, 101, 104) for i in range(20)]
        bars[0] = (0, 100, 110, 99, 105)
        def feature(close, level, strong=False):
            return dict(close=close, open=110, level=level, atr=10,
                        strong=strong, projection=130)
        feats = {0: feature(100, 90, True), 5*60000: feature(104, 105),
                 10*60000: feature(103, 105)}
        self.assertAlmostEqual(lab.simulate(bars, 0, 10, feats, "adaptive_delay"), .44)
        feats[5*60000] = feature(104, 108)
        self.assertAlmostEqual(lab.simulate(bars, 0, 10, feats, "adaptive_delay"), .6)

    @patch.object(lab.base, "HORIZON", 20)
    @patch.object(lab.base, "COST", 0)
    def test_static_policies_match_previous_lab(self):
        bars = [(i*60000, 105 if i < 10 else 103, 106, 101, 104) for i in range(20)]
        bars[0] = (0, 100, 110, 99, 105)
        feats = {0: dict(close=100, level=90, strong=True, atr=10, open=100, projection=130),
                 5*60000: dict(close=104, level=105, strong=False, atr=10, open=110, projection=130),
                 10*60000: dict(close=103, level=105, strong=False, atr=10, open=110, projection=130)}
        old = {t: (f["close"], f["level"], f["strong"]) for t, f in feats.items()}
        for new, previous in (("fixed_2R", "fixed_2R"), ("fixed_ladder", "fixed_ladder"),
                              ("adaptive_allocation", "adaptive_targets"),
                              ("fixed_delay0", "dynamic_0"), ("fixed_delay1", "dynamic_1")):
            self.assertAlmostEqual(lab.simulate(bars, 0, 10, feats, new),
                                   lab.base.simulate(bars, 0, 10, old, previous), msg=new)


if __name__ == "__main__":
    unittest.main()

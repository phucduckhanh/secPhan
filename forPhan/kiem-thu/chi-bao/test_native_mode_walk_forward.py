import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from native_mode_walk_forward import select, windows


def metric(signals, precision, recall, latency=1):
    return dict(signals=signals, precision=precision, recall=recall, mean_latency_bars=latency)


class WalkForwardTests(unittest.TestCase):
    def test_windows_are_chronological_and_oos_disjoint(self):
        folds = list(windows(1200))
        self.assertEqual(len(folds), 4)
        for train, validation, oos in folds:
            self.assertEqual(train[0], 200)
            self.assertEqual(train[1], validation[0])
            self.assertEqual(validation[1], oos[0])
            self.assertLess(oos[0], oos[1])
        for left, right in zip(folds, folds[1:]):
            self.assertEqual(left[2][1], right[2][0])

    def test_short_data_has_no_folds(self):
        self.assertEqual(list(windows(250)), [])

    def test_selection_uses_validation_and_rejects_risk_to_recall(self):
        train = {m: metric(10, .5, .5) for m in ("strong", "balanced", "protect")}
        validation = dict(strong=metric(5, .8, .7), balanced=metric(5, .5, .5),
                          protect=metric(5, .9, .4))
        self.assertEqual(select(train, validation), ("strong", False))

    def test_fallback_for_insufficient_data(self):
        train = {m: metric(1, None, None) for m in ("strong", "balanced", "protect")}
        self.assertEqual(select(train, train), ("balanced", True))


if __name__ == "__main__":
    unittest.main()

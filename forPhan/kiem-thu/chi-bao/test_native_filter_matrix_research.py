# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
from historical_pine_fixture import setUpModule, tearDownModule
from pathlib import Path
import json
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import native_filter_matrix_research as matrix


class FilterMatrixTests(unittest.TestCase):
    def test_published_matrix_is_research_only(self):
        path = matrix.wf.SHARED / "doi-chieu/forphan-native-filter-matrix-20261218.json"
        report = json.loads(path.read_text())
        self.assertEqual(report["script_sha256"], matrix.wf.sha(Path(matrix.__file__)))
        self.assertEqual(report["source_sha256"], {k: matrix.wf.sha(p) for k, p in matrix.SOURCES.items()})
        self.assertFalse(report["release_eligible"])
        self.assertIsNone(report["default"])
        self.assertEqual(len(report["results"]), 96)
        self.assertEqual(sum(report["summary"]["selections"].values()),
                         sum(len(r["folds"]) for r in report["results"]))

    def test_selection_uses_validation_and_training(self):
        def score(e):
            return dict(trade=dict(trades=12, expectancy_r=e, drawdown_r=1, invalid_entries=0),
                        signals=dict(precision=.6, recall=.6))
        train = {k: score(.1) for k in ("sec", "for", *matrix.filters.VARIANTS[1:])}
        val = {k: score(.1) for k in train}
        val["adx14"] = score(.2)
        self.assertEqual(matrix.choose(train, val), "adx14")
        train["adx14"]["trade"]["trades"] = 2
        self.assertEqual(matrix.choose(train, val), "for")

    def test_historical_thresholds_require_sample_and_risk(self):
        base = dict(trades=30, expectancy_r=.1, drawdown_r=2, precision=.6, recall=.6)
        candidate = dict(base, expectancy_r=.2)
        self.assertTrue(matrix.meets_historical_thresholds(candidate, base, 3))
        self.assertFalse(matrix.meets_historical_thresholds(candidate, base, 2))
        self.assertFalse(matrix.meets_historical_thresholds(dict(candidate, trades=29), base, 3))
        self.assertFalse(matrix.meets_historical_thresholds(dict(candidate, drawdown_r=3), base, 3))


if __name__ == "__main__":
    unittest.main()

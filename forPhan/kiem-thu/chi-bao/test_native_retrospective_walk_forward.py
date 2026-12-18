# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
from historical_pine_fixture import setUpModule, tearDownModule
from pathlib import Path
import json
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import native_retrospective_walk_forward as wf


class RetrospectiveTests(unittest.TestCase):
    def test_published_report_matches_sources_and_chronology(self):
        path = wf.SHARED / "doi-chieu/forphan-native-retrospective-wf-20261218.json"
        report = json.loads(path.read_text())
        self.assertEqual(report["script_sha256"], wf.sha(Path(wf.__file__)))
        self.assertEqual(report["matrix_sha256"], wf.sha(wf.SHARED / "ma-tran-nghien-cuu.json"))
        self.assertEqual(report["source_sha256"], {k: wf.sha(p) for k, p in wf.SOURCES.items()})
        self.assertFalse(report["release_eligible"])
        self.assertEqual(len(report["results"]), 96)
        for row in report["results"]:
            previous = -1
            for fold in row["folds"]:
                train, val, oos = (fold[k] for k in ("train", "validation", "oos"))
                self.assertTrue(0 <= train[0] < train[1] == val[0] < val[1] == oos[0] < oos[1] <= row["bars"])
                self.assertGreaterEqual(oos[0], previous)
                previous = oos[1]

    def test_windows_are_chronological_and_disjoint(self):
        windows = list(wf.windows(600))
        self.assertEqual(len(windows), 4)
        previous = 0
        for train, validation, oos in windows:
            self.assertEqual(train[1], validation[0])
            self.assertEqual(validation[1], oos[0])
            self.assertGreaterEqual(oos[0], previous)
            previous = oos[1]
        self.assertEqual(len(list(wf.windows(331))), 2)

    def test_selection_uses_only_training_and_validation(self):
        def score(e):
            return dict(trade=dict(trades=10, invalid_entries=0, expectancy_r=e, drawdown_r=1),
                        signals=dict(precision=.5, recall=.5))
        train = {k: score(.1) for k in ("sec", "for")}
        val = dict(sec=score(.1), **{"for": score(.2)})
        self.assertEqual(wf.select(train, val), "for")
        val["for"]["trade"]["invalid_entries"] = 1
        self.assertEqual(wf.select(train, val), "sec")

    def test_returns_and_pooled_drawdown(self):
        rows = [dict(code=1, entry=100, stop=95, exit=None),
                dict(code=6, entry=100, stop=105, exit=110),
                dict(code=4, entry=None, stop=None, exit=105)]
        rs = wf.returns(rows, 0, 3, 0)
        self.assertEqual(rs, [2, -1])
        result = wf.pooled([dict(returns=rs, score=dict(signals=dict(
            signals=2, strong_moves=2, matched=1, mean_latency_bars=3)))])
        self.assertEqual(result["drawdown_r"], 1)
        self.assertEqual(result["pf"], 2)
        self.assertEqual(result["expectancy_r"], .5)


if __name__ == "__main__":
    unittest.main()

# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from native_entry_filter_research import features, accepts, filtered_rows, eligible


def bars(n):
    return [dict(h=101+i, l=99+i, c=100+i, code=0, entry=0, stop=0)
            for i in range(n)]


class NativeEntryFilterTests(unittest.TestCase):
    def test_features_are_causal(self):
        self.assertEqual(features(bars(60)), tuple(x[:60] for x in features(bars(100))))

    def test_direction_and_warmup(self):
        f = features(bars(60))
        self.assertTrue(accepts("native", -1, 0, f))
        self.assertFalse(accepts("adx14", 1, 0, f))
        self.assertTrue(accepts("both", 1, 40, f))
        self.assertFalse(accepts("both", -1, 40, f))

    def test_rejected_trade_and_reversal(self):
        rows = [dict(code=1, entry=100, stop=90),
                dict(code=6, entry=100, stop=110),
                dict(code=4, entry=100, stop=110)]
        f = ([25]*3, [30]*3, [10]*3, [.5]*3)
        self.assertEqual([r["code"] for r in filtered_rows(rows, "native", f)], [1, 6, 4])
        self.assertEqual([r["code"] for r in filtered_rows(rows, "adx14", f)], [1, 4, 0])
        self.assertEqual([r["code"] for r in filtered_rows(rows, "efficiency10", f)], [1, 4, 0])

    def test_rejects_sparse_or_riskier_candidate(self):
        def metric(trades, expectancy, dd):
            return dict(trade=dict(trades=trades, expectancy_r=expectancy, drawdown_r=dd),
                        signals=dict(precision=.6, recall=.6))
        base = metric(20, .1, 5)
        self.assertFalse(eligible(metric(4, .5, 4), base, base))
        self.assertFalse(eligible(metric(20, .5, 6), base, base))
        self.assertTrue(eligible(metric(20, .2, 5), base, base))


if __name__ == "__main__":
    unittest.main()

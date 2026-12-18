import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "nghien-cuu"))
from forphan_research_catalog import FRAMES, can_promote, group_summary, matrix, profile


def evidence():
    return dict(exact_feed=True, native_parity=True, raw_ohlc=True, costs_recorded=True,
                untouched_oos=True, reviewed=True, oos_trades=40, oos_folds=3,
                expectancy=0.2, baseline_expectancy=0.1, drawdown=10,
                baseline_drawdown=10, precision=0.6, baseline_precision=0.6,
                recall=0.6, baseline_recall=0.6)


class CatalogTests(unittest.TestCase):
    def test_matrix_and_frames(self):
        self.assertEqual(list(FRAMES), ["1", "5", "15", "45", "60", "240", "D", "W"])
        rows = matrix()
        self.assertEqual(len(rows), 96)
        self.assertEqual(len({(r["feed"], r["ticker"], r["frame"]) for r in rows}), 96)
        self.assertNotIn("40", FRAMES)

    def test_exact_context_and_status(self):
        self.assertEqual(profile("oanda", "xauusd", "45")["status"], "surveyed_not_oos")
        self.assertEqual(profile("OANDA", "XAUUSD", "15")["status"], "hypothesis")
        self.assertEqual(profile("BATS", "AAPL", "240")["direction"], "buy_exit")
        with self.assertRaises(ValueError):
            profile("FX_IDC", "XAUUSD", "45")
        with self.assertRaises(ValueError):
            profile("OANDA", "XAUUSD", "40")

    def test_promotion_requires_evidence(self):
        e = evidence()
        self.assertTrue(can_promote(e))
        for key in ("exact_feed", "native_parity", "raw_ohlc", "costs_recorded", "untouched_oos", "reviewed"):
            self.assertFalse(can_promote(dict(e, **{key: False})))
        self.assertFalse(can_promote(dict(e, drawdown=12)))
        self.assertFalse(can_promote(dict(e, expectancy=float("nan"))))
        self.assertFalse(can_promote(dict(e, oos_folds=2)))

    def test_group_does_not_apply_defaults(self):
        row = dict(feed="OANDA", ticker="XAUUSD", frame="45", group="metal", evidence=evidence())
        summary = group_summary("metal", "45", [row])
        self.assertEqual(summary["reviewed_candidates_passing"], 1)
        self.assertFalse(summary["group_default_enabled"])
        with self.assertRaises(ValueError):
            group_summary("metal", "45", [row, row])
        with self.assertRaises(ValueError):
            group_summary("metal", "60", [row])


if __name__ == "__main__":
    unittest.main()

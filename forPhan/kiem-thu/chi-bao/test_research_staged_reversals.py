# © 2026 @phucduckhanh · forPhan · Bảo lưu mọi quyền.
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import research_staged_reversals as lab


class StagedReversalTests(unittest.TestCase):
    def test_sizing_caps_risk_including_cost(self):
        p = lab.new_position(0, 100, 2, .0005)
        p.buy(100, p.target_qty*.2, .0005)
        p.buy(105, p.target_qty, .0005)
        self.assertLessEqual(p.max_risk, 1+1e-12)
        self.assertLess(p.qty, p.target_qty)

    def test_stop_precedes_ambiguous_touch(self):
        bars = [(0, 100, 106, 94, 101), (60000, 101, 102, 100, 101)]
        contexts = {0: (-1, 105, 2)}
        trades = lab.replay(bars, "touch_full", contexts, {}, start=0, end=120000, cost=0)
        self.assertEqual(len(trades), 1)
        self.assertEqual(trades[0]["reason"], "ambiguous_touch_stop")
        self.assertAlmostEqual(trades[0]["r"], -1)

    def test_early_steps_use_only_closed_signals_and_stop_after_end(self):
        bars = [(i*60000, 100, 101, 99, 100) for i in range(10)]
        contexts = {0: (-1, 110, 2)}
        signals = {60000: (101, 100, True, False, True),
                   120000: (102, 101, False, False, True),
                   180000: (99, 102, False, True, False)}
        trades = lab.replay(bars, "stage_entry", contexts, signals, start=0, end=300000, cost=0)
        self.assertEqual(trades[0]["start"], 60000)
        self.assertEqual(trades[0]["reason"], "early_invalidated")
        self.assertEqual(trades[0]["adds"], 2)

    def test_signals_are_causal(self):
        bars = [(i*60000, 100+i/10, 102+i/10, 99+i/10, 101+i/10)
                for i in range(220*45)]
        cutoff = 210*45
        for fn in (lab.st_context, lab.small_signals):
            prefix = fn(bars[:cutoff])
            self.assertEqual(prefix, {t: x for t, x in fn(bars).items() if t <= cutoff*60000})

    def test_st_flip_matches_research_baseline(self):
        bars = [(i*60000, 100+8*__import__("math").sin(i/500),
                 101+8*__import__("math").sin(i/500), 99+8*__import__("math").sin(i/500),
                 100+8*__import__("math").sin(i/500)) for i in range(260*45)]
        ctx = lab.st_context(bars)
        by_time = {b[0]: i for i, b in enumerate(bars)}
        flips = {(by_time[t]) for t, v in ctx.items() if v[0] == 1
                 and t in by_time and ctx.get(t-45*60000, (0,))[0] == -1}
        baseline = {i for i, _ in lab.base.entries_45m(bars)}
        self.assertTrue(flips)
        self.assertTrue(baseline <= flips)


if __name__ == "__main__":
    unittest.main()

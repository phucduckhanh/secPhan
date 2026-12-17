import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("forphan_evaluator", ROOT / "nghien-cuu/forphan_evaluator.py")
EVAL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(EVAL)


class ForPhanEvaluatorTests(unittest.TestCase):
    def test_core_metrics(self):
        result = EVAL.evaluate([
            EVAL.TradeResult(2.0, True),
            EVAL.TradeResult(-1.0, False),
            EVAL.TradeResult(1.0, True),
        ])
        self.assertEqual(result["trades"], 3.0)
        self.assertAlmostEqual(result["win_rate"], 2 / 3)
        self.assertAlmostEqual(result["expectancy_r"], 2 / 3)
        self.assertEqual(result["profit_factor"], 3.0)
        self.assertEqual(result["max_drawdown_r"], 1.0)
        self.assertAlmostEqual(result["avg_mfe_r"], 0.0)
        self.assertAlmostEqual(result["avg_mae_r"], 0.0)
        self.assertEqual(result["strong_moves_missed"], 0.0)

    def test_empty_and_all_winners_are_defined(self):
        self.assertEqual(EVAL.evaluate([])["trades"], 0.0)
        self.assertEqual(EVAL.evaluate([EVAL.TradeResult(1.0)])['profit_factor'], float('inf'))

    def test_optimization_score_protects_recall_and_drawdown(self):
        baseline = {"max_drawdown_r": 4.0, "win_rate": 0.55, "strong_move_recall": 0.60}
        good = {"expectancy_r": 0.20, "strong_move_recall": 0.75, "win_rate": 0.57,
                "avg_signal_latency_bars": 1.0, "max_drawdown_r": 4.0}
        risky = {"expectancy_r": 0.30, "strong_move_recall": 0.50, "win_rate": 0.48,
                 "avg_signal_latency_bars": 0.5, "max_drawdown_r": 6.0}
        self.assertGreater(EVAL.optimization_score(good, baseline), EVAL.optimization_score(risky, baseline))


if __name__ == "__main__":
    unittest.main()

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("forphan_experiment", ROOT / "nghien-cuu/forphan_experiment.py")
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)


class ExperimentGuardTests(unittest.TestCase):
    def test_rejects_aggregate_table(self):
        with self.assertRaises(ValueError):
            MOD.validate_ohlc_columns(["model", "sum_r", "dd_r"])

    def test_accepts_complete_spec(self):
        self.assertTrue(MOD.validate_experiment_spec({
            "feed": "BINANCE", "symbol": "ETHUSDT", "timeframe": "45",
            "start": "2024-01-01", "end": "2024-06-30", "warmup_bars": 250,
            "lookahead": False,
        }))

    def test_rejects_lookahead_and_short_warmup(self):
        base = {"feed": "BINANCE", "symbol": "ETHUSDT", "timeframe": "45",
                "start": "2024-01-01", "end": "2024-06-30", "warmup_bars": 250}
        with self.assertRaises(ValueError):
            MOD.validate_experiment_spec(dict(base, lookahead=True))
        with self.assertRaises(ValueError):
            MOD.validate_experiment_spec(dict(base, warmup_bars=10))


if __name__ == "__main__":
    unittest.main()

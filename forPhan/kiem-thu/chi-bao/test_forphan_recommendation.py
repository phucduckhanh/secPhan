import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("recommendation", ROOT / "nghien-cuu/forphan_recommendation.py")
MOD = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MOD
SPEC.loader.exec_module(MOD)


class RecommendationTests(unittest.TestCase):
    def test_proxy_can_never_open_default(self):
        row = MOD.ContextResult("BINANCE:BTCUSDT:45m", "Bắt nhịp mạnh", 1.0, 2.0, 1.0, False, False, True)
        result = MOD.recommend([row])
        self.assertFalse(result["ready"])
        self.assertIsNone(result["default"])

    def test_all_contexts_must_pass_same_mode(self):
        rows = [
            MOD.ContextResult("BTC", "Cân bằng", 0.2, 1.2, 3.0, True, True, False),
            MOD.ContextResult("ETH", "Cân bằng", 0.1, 1.1, 4.0, True, True, False),
        ]
        self.assertEqual(MOD.recommend(rows)["default"], "Cân bằng")

    def test_mixed_mode_contexts_do_not_choose_global_default(self):
        rows = [
            MOD.ContextResult("BTC", "Cân bằng", 0.2, 1.2, 3.0, True, True, False),
            MOD.ContextResult("ETH", "Bảo toàn", 0.2, 1.2, 3.0, True, True, False),
        ]
        self.assertFalse(MOD.recommend(rows)["ready"])


if __name__ == "__main__":
    unittest.main()

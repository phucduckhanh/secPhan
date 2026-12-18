import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "forphan_proxy_backtest", ROOT / "nghien-cuu/forphan_proxy_backtest.py"
)
PROXY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PROXY)


class ForPhanProxyTests(unittest.TestCase):
    def test_linreg_endpoint_matches_pine_linreg_at_zero_offset(self):
        self.assertAlmostEqual(PROXY.linreg_endpoint([1, 2, 3, 4]), 4.0)
        self.assertAlmostEqual(PROXY.linreg_endpoint([4, 3, 2, 1]), 1.0)

    def test_momentum_uses_a_causal_rolling_base_for_each_sample(self):
        close = [100 + i * 0.7 for i in range(45)]
        high = [x + 1 for x in close]
        low = [x - 1 for x in close]
        value = PROXY.momentum_at(close, high, low, 44)
        self.assertIsNotNone(value)
        self.assertGreater(value, 0)
        self.assertIsNone(PROXY.momentum_at(close, high, low, 37))
        self.assertAlmostEqual(PROXY.momentum_series(close, high, low)[44], value)

    def test_proxy_output_is_explicitly_non_release(self):
        rows = []
        for i in range(100):
            price = 100 + i * 0.1
            rows.append({"time": i, "open": price, "high": price + 1, "low": price - 1,
                         "close": price + 0.2, "volume": 10})
        result = PROXY.run(rows, 20, True)
        self.assertEqual(result["label"], "PROXY")


if __name__ == "__main__":
    unittest.main()

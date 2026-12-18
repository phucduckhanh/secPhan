import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("forphan_exit_policy", ROOT / "nghien-cuu/forphan_exit_policy.py")
POLICY = importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(POLICY)


class ForPhanExitPolicyTests(unittest.TestCase):
    def test_symbol_rule_has_priority(self):
        symbol = POLICY.ExitRule(True, "symbol")
        asset = POLICY.ExitRule(False, "asset")
        chart = POLICY.ExitRule(False, "chart")
        self.assertEqual(POLICY.select_exit_rule(symbol, asset, chart).source, "symbol")

    def test_asset_rule_is_fallback_when_symbol_is_unmeasured(self):
        asset = POLICY.ExitRule(True, "asset")
        chart = POLICY.ExitRule(False, "chart")
        self.assertEqual(POLICY.select_exit_rule(None, asset, chart).source, "asset")

    def test_chart_rule_is_final_fallback(self):
        chart = POLICY.ExitRule(False, "chart")
        self.assertEqual(POLICY.select_exit_rule(None, None, chart), chart)


if __name__ == "__main__":
    unittest.main()

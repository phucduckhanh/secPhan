import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "nghien-cuu"))
from reference import bars45, directions, risk_volume


class ReferenceTests(unittest.TestCase):
    def test_complete_utc_groups_with_server_offset(self):
        offset = 7200
        rows = [(offset+i*900, 10, 12+i, 9, 11) for i in range(7)]
        result = bars45(rows, 120)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0], (7200, 10, 14, 9, 11))
        self.assertEqual(result[1][0], 9900)

    def test_missing_minute_group_is_discarded(self):
        rows = [(i*900, 10, 12, 9, 11) for i in (0, 2, 3, 4, 5)]
        self.assertEqual([r[0] for r in bars45(rows, 0)], [2700])

    def test_bad_order_and_prices_rejected(self):
        with self.assertRaises(ValueError):
            bars45([(0, 10, 12, 9, 11), (0, 10, 12, 9, 11)], 0)
        with self.assertRaises(ValueError):
            bars45([(0, 10, 9, 8, 11)], 0)

    def test_supertrend_warmup_and_reversal(self):
        bars = [(i, p, p+1, p-1, p) for i, p in enumerate([10]*5+[20]*5+[5]*5)]
        result = directions(bars, 3, 1)
        self.assertIsNone(result[0])
        self.assertEqual(result[4][0], -1)
        self.assertEqual(result[9][0], 1)
        self.assertEqual(result[-1][0], -1)

    def test_risk_never_rounds_up(self):
        self.assertEqual(risk_volume(9, 10, .01, 1, .01), 0)
        self.assertEqual(risk_volume(26, 10, .01, 1, .01), .02)
        self.assertEqual(risk_volume(float("nan"), 10, .01, 1, .01), 0)

class SourceContractTests(unittest.TestCase):
    def test_native_receipt_matches_source(self):
        import hashlib
        import json
        root = Path(__file__).resolve().parents[1]
        receipt = json.loads((root / "kiem-thu/native-1.0.3.json").read_text())
        source = (root / "mt5/robPhan.mq5").read_bytes()
        self.assertEqual(receipt["source_sha256"], hashlib.sha256(source).hexdigest())
        self.assertEqual((receipt["errors"], receipt["warnings"]), (0, 0))

    def test_demo_and_opt_in_guards(self):
        source = (Path(__file__).resolve().parents[1] / "mt5/robPhan.mq5").read_text()
        self.assertIn("input bool EnableDemoOrders = false", source)
        self.assertIn("AccountInfoInteger(ACCOUNT_TRADE_MODE)!=ACCOUNT_TRADE_MODE_DEMO", source)
        self.assertIn("!EnableDemoOrders || !ConfirmBrokerSymbols", source)
        self.assertIn("CopyRates(s,PERIOD_M15,1,600,bars)", source)
        self.assertNotIn("Build45", source)
        self.assertNotIn("2700", source)


if __name__ == "__main__":
    unittest.main()

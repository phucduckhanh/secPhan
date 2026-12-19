import sys
import hashlib
import json
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import native_parity
from audit_bar_aggregation import compare_prices


class NativeParityTests(unittest.TestCase):
    def test_historical_native_receipt_matches_archived_source(self):
        root = Path(__file__).resolve().parents[2]
        receipt = json.loads((root / "nghien-cuu-chung/doi-chieu/robphan-native-core-20261218.json").read_text())
        archived = root / "robPhan/kiem-thu/fixtures/robPhan-1.0.0.mq5"
        self.assertEqual(receipt["ea_sha256"], native_parity.sha(archived))
        self.assertEqual(receipt["script_sha256"], native_parity.sha(root / "robPhan/kiem-thu/fixtures/native_parity-1.0.0.py"))
        with patch.object(native_parity, "EA", archived):
            self.assertEqual(receipt["generated_mql_sha256"],
                             hashlib.sha256(native_parity.generated_source().encode()).hexdigest())
        self.assertTrue(receipt["passed"])
        self.assertTrue(all(r["observed"] > 0 and r["missing"] == r["mismatches"] == 0
                            for r in receipt["results"]))

    def test_generated_script_uses_archived_m45_core_without_trade_calls(self):
        archived = Path(__file__).resolve().parent / "fixtures/robPhan-1.0.1.mq5"
        with patch.object(native_parity, "EA", archived):
            source = native_parity.generated_source()
        ea = archived.read_text()
        core = ea[ea.index("// Build complete UTC-aligned"):ea.index("double Drawdown()")]
        self.assertIn(core, source)
        for call in ("OrderSend(", "OrderSendAsync(", "trade.Buy(", "trade.Sell("):
            self.assertNotIn(call, source)

    def test_changed_source_receipt_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)
            (path / "source_sha256.txt").write_text("invalid\n")
            with self.assertRaisesRegex(ValueError, "EA changed"):
                native_parity.compare(path)

    def test_ohlc_comparison_counts_only_shared_timestamps(self):
        a = {1: (1, 2, 1, 2), 2: (2, 3, 1, 2)}
        b = {2: (2, 3, 1, 3), 3: (1, 2, 1, 2)}
        result = compare_prices(a, b)
        self.assertEqual((result["overlap"], result["mismatches"]), (1, 1))


if __name__ == "__main__":
    unittest.main()

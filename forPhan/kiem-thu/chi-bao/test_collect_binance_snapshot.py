# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import collect_binance_snapshot as snapshot


def kline(start):
    return [start, "10", "12", "9", "11", "2", start+59999, "0", 1, "0", "0", "0"]


class BinanceSnapshotTests(unittest.TestCase):
    def test_open_candles_excluded_and_gaps_rejected(self):
        rows = [kline(0), kline(60000), kline(120000)]
        stats = snapshot.inspect(json.dumps(rows), "1m", 130000, 0)
        self.assertEqual(stats["closed_bars"], 2)
        self.assertEqual(stats["excluded_open_bars"], 1)
        self.assertEqual(stats["closed_open_after_cutoff"], 1)
        with self.assertRaises(ValueError):
            snapshot.inspect(json.dumps([rows[0], rows[2]]), "1m", 130000, 0)
        with self.assertRaises(ValueError):
            snapshot.inspect(json.dumps(rows[:1]), "1m", 180000, 0)

    def test_invalid_prices_rejected(self):
        row = kline(0)
        row[2] = "nan"
        with self.assertRaises(ValueError):
            snapshot.inspect(json.dumps([row]), "1m", 60000, 0)

    def test_archived_snapshot(self):
        root = Path(__file__).resolve().parents[3]
        result = snapshot.audit(root / "du-lieu/binance/forphan-snapshot-20261218",
                                root / "forPhan/kiem-thu/native-all-plan-20261218.json")
        self.assertEqual(len(result["snapshots"]), 21)
        self.assertFalse(result["release_eligible"])


if __name__ == "__main__":
    unittest.main()

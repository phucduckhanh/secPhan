# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
from pathlib import Path
import json
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import audit_binance_tv_overlap as audit


class BinanceTradingViewOverlapTests(unittest.TestCase):
    def test_published_report_is_bound_to_snapshot_and_script(self):
        root = audit.wf.ROOT
        report = json.loads((root / "nghien-cuu-chung/doi-chieu/forphan-binance-tv-overlap-20261218.json").read_text())
        manifest = root / "du-lieu/binance/forphan-snapshot-20261218/manifest.json"
        self.assertEqual(report["snapshot_manifest_sha256"], audit.wf.sha(manifest))
        self.assertEqual(report["script_sha256"], audit.wf.sha(Path(audit.__file__)))
        self.assertEqual(len(report["results"]), 21)
        self.assertFalse(report["release_eligible"])
        for row in report["results"]:
            self.assertEqual(row["common_bars"] - row["matched_bars"], len(row["differing_bars"]))

    def test_reports_differences_and_excludes_open_candles(self):
        raw = [[0, "10", "12", "9", "11", "1", 59999],
               [60000, "11", "13", "10", "12", "1", 119999]]
        tv = [dict(time=0, close_time=60000, o=10, h=12, l=9, c=11),
              dict(time=60000, close_time=120000, o=10, h=13, l=10, c=12)]
        result = audit.compare(raw, tv, 120000)
        self.assertEqual(result["matched_bars"], 1)
        result = audit.compare(raw, tv, 120001)
        self.assertEqual(result["common_bars"], 2)
        self.assertEqual(result["mismatches"]["o"], 1)
        self.assertEqual(result["differing_bars"][0]["fields"]["o"], dict(tradingview=10, binance=11))


if __name__ == "__main__":
    unittest.main()

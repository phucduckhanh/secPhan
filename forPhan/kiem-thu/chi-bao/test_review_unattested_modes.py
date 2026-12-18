# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
from historical_pine_fixture import setUpModule, tearDownModule
from pathlib import Path
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
import review_unattested_modes as review


class UnattestedModesTests(unittest.TestCase):
    def test_published_report_cannot_promote(self):
        path = ROOT / "nghien-cuu-chung/doi-chieu/forphan-btc45-modes-unattested-20261218.json"
        data = json.loads(path.read_text())
        self.assertEqual(data["script_sha256"], review.sha(Path(review.__file__)))
        self.assertEqual(data["source_sha256"], review.sha(review.SOURCES["for"]))
        self.assertFalse(data["settings_verified"])
        self.assertFalse(data["release_eligible"])
        self.assertTrue(data["confirmed_trade_streams_identical"])
        self.assertEqual(set(data["fixed_modes"]), set(review.MODES))
        previous = -1
        for fold in data["walk_forward"]:
            self.assertTrue(0 <= fold["train"][0] < fold["train"][1] == fold["validation"][0]
                            < fold["validation"][1] == fold["oos"][0] < fold["oos"][1] <= data["bars"])
            self.assertGreaterEqual(fold["oos"][0], previous)
            previous = fold["oos"][1]


if __name__ == "__main__":
    unittest.main()

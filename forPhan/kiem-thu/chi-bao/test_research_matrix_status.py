import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from research_matrix_status import build


class MatrixStatusTests(unittest.TestCase):
    def test_coverage_and_no_unreviewed_promotion(self):
        rows = build()["rows"]
        self.assertEqual(len(rows), 96)
        self.assertEqual(len({(r["feed"], r["frame"]) for r in rows}), 96)
        self.assertTrue(all(not r["oos_promoted"] for r in rows))
        # Historical Pine reports must not be promoted to a new source hash.
        import hashlib, json
        root = Path(__file__).resolve().parents[3]
        hashes = {k: hashlib.sha256((root / p).read_bytes()).hexdigest() for k, p in
                  (("sec", "secPhan/tradingview/secPhan.pine"), ("for", "forPhan/tradingview/forPhan.pine"))}
        for row in rows:
            if row["native_pair_report"]:
                report = json.loads((root / "nghien-cuu-chung/doi-chieu" / row["native_pair_report"]).read_text())
                self.assertEqual(report["source_sha256"], hashes)
        self.assertFalse(any(r["oos_promoted"] for r in rows))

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
        self.assertEqual(sum(bool(r["native_pair_report"]) for r in rows), 7)
        self.assertFalse(any(r["oos_promoted"] for r in rows))

# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import multimarket_filter_walk_forward as wf


def chart(n):
    return [dict(symbol="TEST:ABC", tf="45", time=i*1000, close_time=i*1000+999,
                 o=100+i*.01, h=101+i*.01, l=99+i*.01, c=100+i*.01,
                 code=0, entry=None, stop=None, exit=None, event_time=i*1000+999)
            for i in range(n)]


class MultiMarketWalkForwardTests(unittest.TestCase):
    def test_sparse_windows_keep_native_and_do_not_overlap(self):
        rows = chart(1000)
        with patch.object(wf, "read_capture", return_value=rows), patch.object(wf, "sha", return_value="hash"):
            result = wf.evaluate_pair(Path("sec"), Path("for"), 10)
        a, b = result["folds"]
        self.assertEqual([a["selected"], b["selected"]], ["native", "native"])
        self.assertLess(a["train"][1], a["validation"][0])
        self.assertLess(a["validation"][1], a["oos"][0])
        self.assertEqual(a["oos"][1], b["oos"][0])

    def test_rejects_mismatched_feed_and_short_history(self):
        a, b = chart(1000), chart(1000)
        b[900]["symbol"] = "OTHER:ABC"
        with patch.object(wf, "read_capture", side_effect=[a, b]):
            with self.assertRaises(ValueError):
                wf.evaluate_pair(Path("sec"), Path("for"), 10)
        with patch.object(wf, "read_capture", return_value=chart(700)):
            with self.assertRaises(ValueError):
                wf.evaluate_pair(Path("sec"), Path("for"), 10)


if __name__ == "__main__":
    unittest.main()

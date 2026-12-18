import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import check
from download_binance_ohlc import aggregate_45m
from forphan_release_gate import release_status


class Integration(unittest.TestCase):
    def test_panel_capacity(self):
        source = check.PINE.read_text()
        columns = int(re.search(r"table.new\(posName, (\d+)", source)[1])
        frames = re.findall(r'^fTf\d = input.timeframe\("([^"]+)"', source, re.M)
        self.assertEqual(frames, ["1", "5", "15", "45", "240", "1D", "1W"])
        self.assertEqual(columns, 1 + len(frames))
        self.assertIn("nOn < 7", source)

    def test_export_mask_is_unambiguous(self):
        line = next(l for l in check.PINE.read_text().splitlines() if l.startswith("int exportCode"))
        flags = [int(x) for x in re.findall(r"\? (\d+) : 0", line)]
        self.assertEqual(flags, [1 << i for i in range(10)])

    def test_numeric_extrema_and_gaps(self):
        rows = [dict(time=i*900000, open="9", close="9", high=h, low="8", volume="1")
                for i,h in enumerate(["9", "10", "11"])]
        self.assertEqual(aggregate_45m(rows)[0]["high"], "11")
        self.assertEqual(aggregate_45m(rows[1:]), [])

    def test_unverified_reports_block_release(self):
        self.assertFalse(release_status(dict.fromkeys(check.release_status({})["blocked_by"], "false"))["ready"])
        self.assertFalse(check.valid_result({"source":"PROXY"}, "BTCUSDT", "walk_forward"))

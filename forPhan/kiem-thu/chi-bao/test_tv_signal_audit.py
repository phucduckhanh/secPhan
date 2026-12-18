import csv
import tempfile
import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from tv_signal_audit import (read_chart, compare, make_probe, SEC_CODE, SEC_PRICE,
                             SEC_TIME, FOR_CODE, FOR_PRICE, FOR_TIME, timestamp)


class AuditTests(unittest.TestCase):
    def test_decode_and_compare(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "chart.csv"
            with path.open("w", newline="") as f:
                w = csv.writer(f)
                w.writerow(["time", SEC_CODE, SEC_PRICE, SEC_TIME, FOR_CODE, FOR_PRICE, FOR_TIME])
                w.writerow([1700000000, 1, 100, 1700002700000, "", "", ""])
                w.writerow([1700002700, "", "", "", 17, 101, 1700005400000])
                w.writerow([1700005400, 2, 99, 1700008100000, 2, 99, 1700008100000])
            bars, streams = read_chart(path)
            r = compare(*streams, 1)
            self.assertEqual(len(bars), 3)
            self.assertEqual(r["matched"], 2)
            self.assertEqual([p["lag_bars"] for p in r["pairs"]], [1, 0])
            self.assertEqual(len(compare(*streams, 0)["sec_unmatched"]), 1)

    def test_ambiguous_entry_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "chart.csv"
            path.write_text(",".join(["time", SEC_CODE, SEC_PRICE, SEC_TIME, FOR_CODE, FOR_PRICE, FOR_TIME]) +
                            "\n1700000000,3,100,1700002700000,,,\n")
            with self.assertRaises(ValueError):
                read_chart(path)

    def test_naive_time_rejected(self):
        with self.assertRaises(ValueError):
            timestamp("2026-12-18T12:00:00")

    def test_source_protection(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "source.pine"
            path.write_text("source")
            with self.assertRaises(ValueError):
                make_probe(path, path)
            self.assertEqual(path.read_text(), "source")

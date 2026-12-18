# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
import csv
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from audit_native_pair import run
from tv_audit_capture import SOURCES, sha


class NativePairTests(unittest.TestCase):
    def test_pair_requires_same_feed_and_complete_advisory(self):
        with tempfile.TemporaryDirectory() as d:
            paths = []
            for tag in ("sec", "for"):
                p = Path(d) / (tag + ".csv")
                paths.append(p)
                h = sha(SOURCES[tag])
                with p.open("w", newline="") as f:
                    writer = csv.writer(f)
                    for i in range(300):
                        t = i * 2700
                        writer.writerow([f"FPAUDIT1|{tag}|{h}|TEST:X|45|{t}|{t+2700}|10|12|9|11|0|na|na|na|{t+2700}|END"])
                        if tag == "for":
                            writer.writerow([f"FPAADV1|balanced|{h}|{t}|0|END"])
            result = run(*paths, 10)
            self.assertEqual(result["common_bars"], 300)
            self.assertFalse(result["promotion"])
            paths[1].write_text(paths[1].read_text().replace("|TEST:X|", "|OTHER:X|"))
            with self.assertRaises(ValueError):
                run(*paths, 10)


if __name__ == "__main__":
    unittest.main()

import csv
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from audit_native_validation import run, write_subset
from tv_audit_capture import MODES, SOURCES, sha


class NativeValidationTests(unittest.TestCase):
    def test_aligned_capture_and_reject_changed_feed(self):
        with tempfile.TemporaryDirectory() as d:
            paths = {}
            for mode in ("sec", *MODES):
                tag = "sec" if mode == "sec" else "for"
                digest = sha(SOURCES[tag])
                p = Path(d) / (mode + ".csv")
                paths[mode] = p
                with p.open("w", newline="") as f:
                    writer = csv.writer(f)
                    for i in range(300):
                        t = i * 2700
                        writer.writerow([str(t), f"FPAUDIT1|{tag}|{digest}|TEST:X|45|{t}|{t+2700}|10|12|9|11|0|na|na|na|{t+2700}|END"])
                        if mode != "sec":
                            writer.writerow([str(t), f"FPAADV1|{mode}|{digest}|{t}|0|END"])
            report = run(paths, 10)
            self.assertEqual(report["common_bars"], 300)
            self.assertFalse(report["promotion"])
            target = Path(d) / "subset.txt"
            write_subset(target, paths["strong"], {2700})
            self.assertEqual(len(target.read_text().splitlines()), 2)
            p = paths["strong"]
            p.write_text(p.read_text().replace("|TEST:X|", "|OTHER:X|"))
            with self.assertRaises(ValueError):
                run(paths, 10)


if __name__ == "__main__":
    unittest.main()

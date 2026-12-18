# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from native_filter_lab_probe import LAB_HASH, analyze_features, feature_probe, probe
from native_entry_filter_research import features


class NativeFilterLabProbeTests(unittest.TestCase):
    def test_probes_are_separate_and_mode_specific(self):
        for mode, label in (("off", "Tắt"), ("adx14", "ADX14 + DI"),
                            ("efficiency10", "Hiệu quả 10 nến"), ("both", "Cả hai")):
            text = probe(mode)
            self.assertIn('fpLabFilter = input.string("' + label + '"', text)
            self.assertIn("FPLAB1|" + LAB_HASH + "|" + mode + "|", text)
            self.assertIn("last_bar_index - 499", text)
        self.assertIn("FPFEAT1|" + LAB_HASH, feature_probe())

    def test_feature_analysis_detects_mismatch(self):
        bars = [dict(o=100+i, h=102+i, l=99+i, c=101+i) for i in range(499)]
        values = features(bars)
        lines = []
        for i, r in enumerate(bars):
            nums = ["na" if v[i] is None else str(v[i]) for v in values]
            fields = ["FPFEAT1", LAB_HASH, "TEST:ABC", "45", str(i*1000),
                      str(i*1000+999), *(str(r[k]) for k in ("o", "h", "l", "c")), *nums, "END"]
            lines.append("|".join(fields))
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "log.txt"
            path.write_text("\n".join(lines))
            result = analyze_features(path)
            self.assertTrue(result["feature_parity"])
            lines[-1] = lines[-1].replace("|100.0|", "|90.0|")
            fields = lines[-1].split("|")
            fields[10] = "0"
            lines[-1] = "|".join(fields)
            path.write_text("\n".join(lines))
            self.assertFalse(analyze_features(path)["feature_parity"])
            fields[10] = "nan"
            lines[-1] = "|".join(fields)
            path.write_text("\n".join(lines))
            with self.assertRaises(ValueError):
                analyze_features(path)


if __name__ == "__main__":
    unittest.main()

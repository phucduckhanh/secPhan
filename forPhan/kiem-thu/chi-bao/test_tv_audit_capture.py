import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("tv_audit_capture", ROOT / "scripts/tv_audit_capture.py")
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


class CaptureTests(unittest.TestCase):
    def test_probe_protects_sources_and_sets_mode(self):
        with self.assertRaises(ValueError):
            audit.probe("for", audit.SOURCES["for"])
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "probe.pine"
            audit.probe("for", p, "strong")
            s = p.read_text()
            self.assertIn("© 2026", s)
            self.assertIn('forphanMode = input.string("Bắt nhịp mạnh"', s)
            self.assertIn("earlySignalOn = input.bool(true", s)
            self.assertIn("FPAADV1|strong|" + audit.sha(audit.SOURCES["for"]), s)
        with self.assertRaises(ValueError):
            audit.probe("sec", Path("/tmp/unused.pine"), "strong")

    def test_capture_rejects_mismatch_and_missing_risk(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "capture.csv"
            digest = audit.sha(audit.SOURCES["for"])
            lines = [f"FPAUDIT1|for|{digest}|TEST:X|45|{i*2700}|{(i+1)*2700}|10|12|9|11|0|na|na|na|{(i+1)*2700}|END" for i in range(250)]
            p.write_text("\n".join(lines))
            rows = audit.read_capture(p, "for")
            self.assertEqual(len(rows), 250)
            with self.assertRaises(ValueError):
                audit.read_capture(p, "sec")
            lines[0] = lines[0].replace("|0|na|na|na|", "|1|na|na|na|")
            p.write_text("\n".join(lines))
            with self.assertRaises(ValueError):
                audit.read_capture(p, "for")
            other = [dict(r) for r in rows]
            other[1]["h"] = 13
            with self.assertRaises(ValueError):
                audit.align(rows, other)

    def test_trade_cost_and_boundary(self):
        rows = [dict(o=100, h=101, l=99, c=100, code=1, entry=100, stop=95, exit=None),
                dict(o=100, h=110, l=98, c=108, code=0, entry=None, stop=None, exit=None),
                dict(o=108, h=109, l=107, c=108, code=4, entry=None, stop=None, exit=108)]
        result = audit.trade_metrics(rows, 0, 3, 10)
        self.assertEqual(result["trades"], 1)
        self.assertAlmostEqual(result["expectancy_r"], 1.58)
        self.assertEqual(result["mfe_r"], 2)
        self.assertEqual(result["mae_r"], 0.4)
        self.assertTrue(audit.trade_metrics(rows, 0, 2, 10)["open_at_end"])
        self.assertEqual(audit.trade_metrics(rows, 1, 3, 10)["orphan_exits"], 1)

    def test_nonfinite_cost_rejected(self):
        rows = [dict(symbol="X", tf="45", time=i, close_time=i+1, o=1, h=2, l=1, c=2,
                     code=0, entry=None, stop=None, exit=None) for i in range(250)]
        with self.assertRaises(ValueError):
            audit.analyze(rows, rows, float("nan"))

    def test_advisory_requires_full_matching_timestamps(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "capture.csv"
            digest = audit.sha(audit.SOURCES["for"])
            p.write_text(f"FPAADV1|strong|{digest}|10|5|END")
            self.assertEqual(audit.read_advisory(p, "strong", [{"time": 10}]), {10: 5})
            with self.assertRaises(ValueError):
                audit.read_advisory(p, "balanced", [{"time": 10}])
            with self.assertRaises(ValueError):
                audit.read_advisory(p, "strong", [{"time": 11}])

    def test_strong_move_scoring_excludes_late_signals(self):
        rows = [dict(time=i, o=100, h=101, l=99, c=100, code=0) for i in range(60)]
        rows[25]["h"] = 110
        rows[25]["code"] = 1
        result = audit.strong_move_metrics(rows, 22, 44, 10)
        self.assertEqual(result["strong_moves"], 1)
        self.assertEqual(result["matched"], 0)
        rows[24]["code"] = 1
        result = audit.strong_move_metrics(rows, 22, 44, 10)
        self.assertEqual(result["matched"], 1)


if __name__ == "__main__":
    unittest.main()

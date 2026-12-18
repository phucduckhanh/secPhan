# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
import native_mode_verified as mode
from tv_audit_capture import SOURCES, sha


def synthetic(path, name, first=0, count=599, conflicting=False, changed=False):
    """Synthetic fixtures test the parser only. They are never market evidence."""
    _, digest = mode.generate(name)
    source = sha(SOURCES["for"])
    lines = []
    for i in range(first, first+count):
        t = i*60
        high = 3 if changed and i == 250 else 2
        lines.append(f"FPAUDIT1|for|{source}|TEST:ABC|45|{t}|{t+60}|1|{high}|1|2|0|na|na|na|{t+60}|END")
        code = 3 if conflicting and i == 250 else 0
        lines.append(f"FPAADV1|{name}|{source}|{t}|{code}|END")
    lines.append(f"FPAMSET1|{name}|{source}|{digest}|{(first+count-1)*60}|1|END")
    path.write_text("\n".join(lines))


class NativeModeVerifiedTests(unittest.TestCase):
    def test_probe_attests_each_mode_and_enabled_advisories(self):
        for name, label in mode.MODES.items():
            source, digest = mode.generate(name)
            self.assertIn(f'forphanMode = input.string("{label}"', source)
            self.assertIn(f'FPAMSET1|{name}|', source)
            self.assertIn(digest, source)
            for flag in ("earlySignalOn", "continuationSignalOn", "reEntrySignalOn"):
                self.assertIn(flag + " = input.bool(true", source)
                self.assertIn(flag + " == true", source)
        with self.assertRaises(ValueError):
            mode.generate("unknown")

    def test_common_edges_and_no_promotion(self):
        with tempfile.TemporaryDirectory() as d:
            paths = {name: Path(d)/name for name in mode.MODES}
            for i, (name, path) in enumerate(paths.items()):
                synthetic(path, name, first=i)
            result = mode.evaluate(paths, 10)
            self.assertEqual(result["bars"], 597)
            self.assertEqual(len(result["folds"]), 4)
            self.assertFalse(result["promotion"])
            self.assertTrue(all(f["fallback"] for f in result["folds"]))

    def test_cutoff_excludes_previously_seen_bars(self):
        with tempfile.TemporaryDirectory() as d:
            paths = {name: Path(d)/name for name in mode.MODES}
            for name, path in paths.items():
                synthetic(path, name)
            result = mode.evaluate(paths, 10, after_ms=20*60)
            self.assertGreater(result["first_time"], 20*60)
            self.assertEqual(result["bars"], 578)
            with self.assertRaises(ValueError):
                mode.evaluate(paths, 10, after_ms=590*60)

    def test_rejects_conflicting_directions_and_changed_ohlc(self):
        with tempfile.TemporaryDirectory() as d:
            paths = {name: Path(d)/name for name in mode.MODES}
            for name, path in paths.items():
                synthetic(path, name)
            synthetic(paths["strong"], "strong", conflicting=True)
            with self.assertRaises(ValueError):
                mode.evaluate(paths, 10)
            synthetic(paths["strong"], "strong", changed=True)
            with self.assertRaises(ValueError):
                mode.evaluate(paths, 10)

    def test_inventory_does_not_promote_stale_source(self):
        result = mode.status()
        self.assertEqual(result["expected_contexts"], 96)
        self.assertFalse(result["promotion"])
        for entry in result["current"]:
            self.assertEqual(entry["source_sha256"], result["source_sha256"])

    def test_receipt_cannot_be_reused_for_another_mode(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/"capture"
            synthetic(path, "strong")
            with self.assertRaises(ValueError):
                mode.capture(path, "balanced")


if __name__ == "__main__":
    unittest.main()

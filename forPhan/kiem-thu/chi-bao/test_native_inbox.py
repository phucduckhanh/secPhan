# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
import native_inbox as inbox


class NativeInboxTests(unittest.TestCase):
    def test_roles_require_unambiguous_receipts(self):
        self.assertEqual(inbox.role_of("FPSET2|sec|abc"), "sec")
        self.assertEqual(inbox.role_of("FPSET2|for|abc FPAMSET1|strong|abc"), "strong")
        for text in ("", "FPSET1|sec|a FPSET2|for|b", "FPAMSET1|unknown|a",
                     "FPAMSET1|strong|a FPAMSET1|protect|b"):
            with self.assertRaises(ValueError):
                inbox.role_of(text)

    def test_latest_deduplicates_content_and_blocks_ties(self):
        a = dict(last_time=20, sha256="a", path="a")
        self.assertEqual(inbox.latest([a, dict(a), dict(last_time=10, sha256="b")])[0], a)
        self.assertEqual(inbox.latest([a, dict(a, sha256="b")])[1], "ambiguous_latest")

    def test_discovery_requires_all_roles_and_alignment(self):
        plan = dict(cutoff_ms=10, markets=[dict(symbol="BINANCE:BTCUSDT", timeframe="45")])
        with tempfile.TemporaryDirectory() as d:
            directory = Path(d)
            for role in inbox.ROLES:
                (directory / (role + ".csv")).touch()
            def inspect(path):
                return path.stem, ("BINANCE:BTCUSDT", "45"), 20, path.stem
            with patch.object(inbox, "inspect_file", side_effect=inspect), \
                 patch.object(inbox.batch, "aligned_mode_times", return_value=[11]):
                report, manifest = inbox.discover(directory, plan)
                self.assertEqual(report["manifest_contexts"], 1)
                self.assertEqual(set(manifest[0]["modes"]), set(inbox.MODES))
            with patch.object(inbox, "inspect_file", side_effect=inspect), \
                 patch.object(inbox.batch, "aligned_mode_times", side_effect=ValueError("mismatch")):
                report, manifest = inbox.discover(directory, plan)
                self.assertFalse(manifest)
                self.assertEqual(report["results"][0]["blocked_by"], ["captures_do_not_align"])
            with patch.object(inbox, "inspect_file", side_effect=lambda p: (*inspect(p)[:2], 10, "x")):
                report, manifest = inbox.discover(directory, plan)
                self.assertFalse(manifest)
                self.assertEqual(report["rejection_reasons"], {"no_post_cutoff_bars": 5})


if __name__ == "__main__":
    unittest.main()

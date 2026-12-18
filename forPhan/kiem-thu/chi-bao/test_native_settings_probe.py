# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import native_settings_probe as settings


class NativeSettingsProbeTests(unittest.TestCase):
    def test_generated_checks_cover_all_inputs(self):
        for tag in ("sec", "for"):
            source, digest = settings.generate(tag)
            defaults = settings.defaults(tag)
            self.assertGreater(len(defaults), 60)
            for name, value in defaults:
                self.assertIn(f"fpDefaultsMatch := fpDefaultsMatch and {name} == {value}", source)
            self.assertIn("FPSET1|" + tag + "|" + settings.sha(settings.SOURCES[tag]) + "|" + digest, source)

    def test_receipt_rejects_missing_changed_or_duplicate_settings(self):
        _, digest = settings.generate("for")
        receipt = f"FPSET1|for|{settings.sha(settings.SOURCES['for'])}|{digest}|1000|1|END"
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "logs.txt"
            with patch.object(settings, "read_capture", return_value=[dict(time=1000)]):
                path.write_text('timestamp,"' + receipt + '"\n')
                self.assertEqual(settings.verify(path, "for")["checked_inputs"], 74)
                for invalid in ("", receipt.replace("|1|END", "|0|END"), receipt + "\n" + receipt,
                                receipt.replace("|1000|", "|1001|")):
                    path.write_text(invalid)
                    with self.assertRaises(ValueError):
                        settings.verify(path, "for")


if __name__ == "__main__":
    unittest.main()

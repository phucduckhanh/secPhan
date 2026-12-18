# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import native_alert_probe as probe


class AlertProbeTests(unittest.TestCase):
    def test_probe_only_allows_test_notifications(self):
        source = probe.generate()
        self.assertIn('indicator("forPhan alert TEST"', source)
        self.assertIn('if str.startswith(key, "forPhan:DELIVERY_TEST:") and barstate.isrealtime', source)
        self.assertIn('varip bool deliveryTestSent = false', source)
        self.assertIn('TEST forPhan delivery only | ' + probe.sha(probe.SOURCES["for"]), source)
        self.assertEqual(source.count('deliveryTestSent := true'), 1)


if __name__ == "__main__":
    unittest.main()

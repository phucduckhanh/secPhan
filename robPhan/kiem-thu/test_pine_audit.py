import sys
from pathlib import Path
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import audit_pine_reference as audit


class AuditTests(unittest.TestCase):
    def test_feed_mismatch_rejected(self):
        rows = [dict(symbol="OTHER", tf="45")]
        with patch.object(audit, "read_capture", return_value=rows):
            with self.assertRaises(ValueError):
                audit.audit(Path("unused"), "BINANCE:BTCUSDT", "45", 10, 3, "both")

    def test_raw_flips_match_only_after_warmup(self):
        import tempfile
        rows = [dict(symbol="TEST:X", tf="45", time=i, close_time=i+1,
                     o=10, h=11, l=9, c=10, code=1 if i == 202 else 0,
                     event_time=i+1) for i in range(205)]
        states = [(-1, 11)]*202 + [(1, 9)]*3
        with tempfile.NamedTemporaryFile() as log:
            with patch.object(audit, "read_capture", return_value=rows), patch.object(audit, "directions", return_value=states):
                r = audit.audit(Path(log.name), "TEST:X", "45", 10, 3, "both")
        self.assertEqual(r["exact"], dict(sec=1, reference=1, matched=1, sec_only=0, reference_only=0))

    def test_buy_only_excludes_short_flips(self):
        import tempfile
        rows = [dict(symbol="TEST:X", tf="45", time=i, close_time=i+1,
                     o=10, h=11, l=9, c=10, code=2 if i == 202 else 0,
                     event_time=i+1) for i in range(205)]
        states = [(1, 9)]*202 + [(-1, 11)]*3
        with tempfile.NamedTemporaryFile() as log:
            with patch.object(audit, "read_capture", return_value=rows), patch.object(audit, "directions", return_value=states):
                r = audit.audit(Path(log.name), "TEST:X", "45", 10, 3, "buy")
        self.assertEqual(r["exact"]["reference"], 0)
        self.assertEqual(r["exact"]["sec"], 0)

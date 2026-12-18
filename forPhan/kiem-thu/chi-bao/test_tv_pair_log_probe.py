import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from tv_pair_log_probe import make_probe, read_events


class PairProbeTests(unittest.TestCase):
    def test_production_sources_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            for tag, source in (("for", ROOT / "tradingview/forPhan.pine"),
                                ("sec", ROOT.parent / "secPhan/tradingview/secPhan.pine")):
                before = source.read_bytes()
                output = Path(tmp) / (tag + ".pine")
                make_probe(source, output, tag)
                self.assertEqual(source.read_bytes(), before)
                self.assertIn("© 2026", output.read_text())
                self.assertIn("PAIR " + tag + "|", output.read_text())
                with self.assertRaises(ValueError):
                    make_probe(source, source, tag)

    def test_log_parser_rejects_duplicate_bars(self):
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "log.txt"
            log.write_text("PAIR sec|5|123|BUY\nPAIR sec|6|456|SELL\n")
            self.assertEqual(read_events(log, "sec")[1]["direction"], -1)
            log.write_text("PAIR sec|5|123|BUY\nPAIR sec|5|123|BUY\n")
            with self.assertRaises(ValueError):
                read_events(log, "sec")


if __name__ == "__main__":
    unittest.main()

import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class CompareSignalExportsTests(unittest.TestCase):
    def test_cli_compares_matching_specs(self):
        fields = ["event_id", "event_type", "direction", "bar_time", "price", "version", "engine"]
        with tempfile.TemporaryDirectory() as tmp:
            base, cand, out = [Path(tmp) / x for x in ("base.csv", "cand.csv", "out.json")]
            for path, engine, t in ((base, "secPhan", 100), (cand, "forPhan", 90)):
                with path.open("w", newline="") as f:
                    writer = csv.DictWriter(f, fieldnames=fields); writer.writeheader()
                    writer.writerow(dict(event_id="e", event_type="CONFIRMED_ENTRY", direction="1", bar_time=t, price="100", version="1", engine=engine))
            subprocess.run([sys.executable, "scripts/compare_signal_exports.py", "--baseline", str(base), "--candidate", str(cand), "--feed", "BINANCE_SPOT", "--symbol", "BTCUSDT", "--timeframe", "45m", "--start", "a", "--end", "b", "--bar-index", "--output", str(out)], cwd=ROOT, check=True, capture_output=True)
            self.assertEqual(__import__("json").loads(out.read_text())["status"], "TIMING_ONLY")

    def test_cli_calendar_handles_session_gaps(self):
        fields = ["event_id", "event_type", "direction", "bar_time", "price", "version", "engine"]
        with tempfile.TemporaryDirectory() as tmp:
            base, cand, bars, out = [Path(tmp) / x for x in ("base.csv", "cand.csv", "bars.csv", "out.json")]
            times = [1700000000000, 1700014400000, 1700250000000]
            bars.write_text("time\n" + "\n".join(map(str, times)) + "\n")
            for path, engine, t in ((base, "secPhan", times[2]), (cand, "forPhan", times[1])):
                with path.open("w", newline="") as f:
                    writer = csv.DictWriter(f, fieldnames=fields)
                    writer.writeheader()
                    writer.writerow(dict(event_id="e", event_type="CONFIRMED_ENTRY", direction="1",
                                         bar_time=t, price="100", version="1", engine=engine))
            cmd = [sys.executable, "scripts/compare_signal_exports.py", "--baseline", str(base),
                   "--candidate", str(cand), "--feed", "BATS", "--symbol", "AAPL",
                   "--timeframe", "240", "--start", "a", "--end", "b", "--bars", str(bars),
                   "--output", str(out)]
            subprocess.run(cmd, cwd=ROOT, check=True, capture_output=True)
            result = __import__("json").loads(out.read_text())
            self.assertEqual(result["time_basis"], "chart_calendar_ms")
            self.assertEqual(result["metrics"]["matched"], 1)


if __name__ == "__main__":
    unittest.main()

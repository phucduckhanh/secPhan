# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
from pathlib import Path
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
import compare_native_events as compare
import compare_native_matrix as matrix_review


def row(t, code, entry=None, stop=None, exit=None, event_time=None):
    return dict(symbol="TEST:X", tf="45", time=t, close_time=t+10, o=10, h=12, l=9, c=11,
                code=code, entry=entry, stop=stop, exit=exit,
                event_time=t+10 if event_time is None else event_time)


class NativeComparisonTests(unittest.TestCase):
    def test_exit_difference_does_not_change_entry_bar_match(self):
        sec = [row(0, 1, 10, 9), row(10, 4, exit=11)]
        other = [row(0, 1, 10, 9), row(10, 4, exit=10)]
        events = compare.compare_rows(sec, other)
        self.assertEqual(events["same_bar_direction"], 1)
        self.assertEqual(len(events["differing_event_bars"]), 1)
        trades = compare.compare_trades(sec, other)
        self.assertEqual(trades["paired_closed"], 1)
        self.assertEqual(trades["identical_closed"], 0)

    def test_reversal_closes_previous_before_opening(self):
        rows = [row(0, 1, 10, 9), row(10, 6, 11, 12, 11), row(20, 4, exit=10)]
        self.assertEqual(len(compare.closed_trades(rows)), 2)

    def test_published_reports_bind_current_sources(self):
        directory = ROOT / "nghien-cuu-chung/doi-chieu"
        btc = json.loads((directory / "forphan-secphan-btc45-paired-events-20261218.json").read_text())
        matrix = json.loads((directory / "forphan-secphan-native-events-matrix-20261218.json").read_text())
        self.assertEqual(btc["script_sha256"], compare.sha(Path(compare.__file__)))
        self.assertEqual(matrix["script_sha256"], compare.sha(Path(matrix_review.__file__)))
        self.assertEqual(len(matrix["results"]), 96)
        summary = matrix["summary"]
        self.assertEqual(summary["closed_trades"]["paired_closed"],
                         sum(summary["candidate_exit_price"].values()))
        self.assertFalse(matrix["release_eligible"])
        self.assertFalse(btc["release_eligible"])


if __name__ == "__main__":
    unittest.main()

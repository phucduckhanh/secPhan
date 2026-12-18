import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "nghien-cuu" / (name + ".py"))
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module); return module
DATA = load("forphan_dataset")
EVENTS = load("forphan_event_engine")


class ForPhanDatasetTests(unittest.TestCase):
    def test_same_spec_is_required(self):
        spec = DATA.DatasetSpec("BINANCE", "BTCUSDT", "45", "2024-01-01", "2024-06-30")
        a = DATA.SignalRecord("1.0.0", "secPhan", spec, "a", "CONFIRMED_ENTRY", 1, 1, 100)
        b = DATA.SignalRecord("1.0.0", "forPhan", spec, "b", "EARLY_ENTRY", 1, 2, 101)
        self.assertTrue(DATA.compatible(a, b))
        self.assertEqual(EVENTS.EVENT_TYPES.__class__.__name__, "frozenset")
        self.assertIn("RE_ENTRY", EVENTS.EVENT_TYPES)

    def test_calendar_counts_bars_across_session_gap(self):
        spec = DATA.DatasetSpec("BATS", "AAPL", "240", "a", "b")
        times = [1700000000000, 1700014400000, 1700250000000]
        base = [DATA.SignalRecord("1", "secPhan", spec, "a", "CONFIRMED_ENTRY", 1, times[2], 100)]
        cand = [DATA.SignalRecord("1", "forPhan", spec, "b", "EARLY_ENTRY", 1, times[1], 99)]
        with self.assertRaisesRegex(ValueError, "calendar"):
            DATA.compare_signals(base, cand, 1)
        result = DATA.compare_signals(base, cand, 1, bar_times=times)
        self.assertEqual(result["matched"], 1)
        self.assertEqual(result["candidate_earlier"], 1)
        self.assertEqual(DATA.compare_signals(base, cand, 0, bar_times=times)["matched"], 0)
        with self.assertRaisesRegex(ValueError, "missing"):
            DATA.compare_signals(base, cand, 1, bar_times=times[:2])
        with self.assertRaisesRegex(ValueError, "increasing"):
            DATA.compare_signals(base, cand, 1, bar_times=[times[0], times[0]])

    def test_compare_signals_measures_earlier_and_added_events(self):
        spec = DATA.DatasetSpec("BINANCE", "BTCUSDT", "45", "2024-01-01", "2024-06-30")
        baseline = [DATA.SignalRecord("1", "secPhan", spec, "a", "CONFIRMED_ENTRY", 1, 10, 100)]
        candidate = [
            DATA.SignalRecord("1", "forPhan", spec, "b", "EARLY_ENTRY", 1, 9, 99),
            DATA.SignalRecord("1", "forPhan", spec, "c", "CONTINUATION", -1, 50, 101),
        ]
        result = DATA.compare_signals(baseline, candidate)
        self.assertEqual(result["matched"], 1.0)
        self.assertEqual(result["candidate_earlier"], 1.0)
        self.assertEqual(result["candidate_added"], 1.0)


if __name__ == "__main__":
    unittest.main()

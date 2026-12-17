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


if __name__ == "__main__":
    unittest.main()

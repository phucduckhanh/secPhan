import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import research_m15_delay as study


class DelayTests(unittest.TestCase):
    def test_wait_is_one_candle_of_each_frame(self):
        self.assertEqual(study.delay_minutes("immediate"), 0)
        self.assertEqual(study.delay_minutes("M1_wait_aligned"), 1)
        self.assertEqual(study.delay_minutes("M5_wait_aligned"), 5)

    def test_state_available_only_at_close(self):
        bars = [(0, 1, 2, 1, 2, 0), (300000, 2, 3, 1, 2, 0)]
        with patch.object(study, "supertrend", return_value=[(1, 1), (-1, 3)]):
            result = study.states(bars, 5)
        self.assertNotIn(0, result)
        self.assertEqual(result[300000][0], 1)
        self.assertEqual(result[600000][0], -1)

    def test_missing_minute_rejected(self):
        with self.assertRaises(ValueError):
            study.evaluate([(0, 1, 2, 1, 2, 0), (120000, 1, 2, 1, 2, 0)])


if __name__ == "__main__":
    unittest.main()

"""Regression contracts for history rendering and lower-timeframe requests."""
import unittest
from pathlib import Path

PINE = (Path(__file__).resolve().parents[2] / "tradingview/forPhan.pine").read_text()


class HistoryRenderingTests(unittest.TestCase):
    def test_unused_lower_timeframe_request_is_bounded(self):
        self.assertIn("[lowerDir, lowerClose, lowerHigh, lowerLow, lowerTime] = if useLtf or m1Entry", PINE)
        self.assertIn("[array.new<int>(), array.new<float>(), array.new<float>(), array.new<float>(), array.new<int>()]", PINE)

    def test_reflow_runs_on_last_chart_bar(self):
        self.assertIn(
            "if barstate.islast\n    f_reflow(activeLabels, activeLines)\n    f_reflow(oldLabels, oldLines)",
            PINE,
        )

    def test_zone_steps_keep_changes(self):
        self.assertIn("zoneSL.get(j) != zoneSL.get(j - 1)", PINE)
        self.assertIn("zoneTP.get(j) != zoneTP.get(j - 1)", PINE)
        self.assertIn("zoneTime.get(indices.get(k + 1))", PINE)

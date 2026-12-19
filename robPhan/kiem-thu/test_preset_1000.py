import unittest
from pathlib import Path


class PilotPresetTests(unittest.TestCase):
    def test_1000_demo_limits_and_locks(self):
        path = Path(__file__).resolve().parents[1] / "mt5/presets/robPhan-1000-demo.set"
        settings = dict(line.split("=", 1) for line in path.read_text().splitlines() if line)
        self.assertEqual(settings["EnableDemoOrders"], "false")
        self.assertEqual(settings["ConfirmBrokerSymbols"], "false")
        self.assertEqual(settings["ConfirmServerUtcOffset"], "false")
        self.assertEqual(settings["EnabledCanonicalSymbols"], "EURUSD,ETHUSDT,BTCUSDT,XAUUSD")
        self.assertEqual(float(settings["CapitalLimit"]), 1000)
        self.assertEqual(float(settings["RiskPercent"]), 0.25)
        self.assertEqual(float(settings["MaxOpenRiskPercent"]), 0.5)
        self.assertEqual(int(settings["MaxRobotPositions"]), 2)
        self.assertEqual(int(settings["MaxPositionsPerGroup"]), 1)
        self.assertEqual(float(settings["MaxMarginPercent"]), 20)
        self.assertEqual(int(settings["MaxAccountLeverage"]), 100)

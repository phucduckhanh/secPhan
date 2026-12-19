import unittest
from pathlib import Path


class M1ConfirmationTests(unittest.TestCase):
    def test_closed_m1_confirmation_is_optional_and_demo_only(self):
        s = (Path(__file__).resolve().parents[1]/"mt5/robPhan.mq5").read_text()
        self.assertIn("input bool UseM1Confirm = true", s)
        self.assertIn("CopyRates(s,PERIOD_M1,1,600,micro)", s)
        self.assertIn("if(now<signal+60) return;", s)
        self.assertIn("if(closed!=signal) return;", s)
        self.assertIn("if(dir==pendingDir[slot]) OpenPosition", s)
        self.assertIn("AccountInfoInteger(ACCOUNT_TRADE_MODE)!=ACCOUNT_TRADE_MODE_DEMO", s)
        self.assertIn("if(!EnableDemoOrders || !ConfirmBrokerSymbols", s)

    def test_demo_preset_is_locked(self):
        p = Path(__file__).resolve().parents[1]/"mt5/presets/robPhan-1000-demo.set"
        settings = dict(line.split("=", 1) for line in p.read_text().splitlines() if line)
        self.assertEqual(settings["UseM1Confirm"], "true")
        self.assertEqual(settings["EnableDemoOrders"], "false")
        self.assertEqual(settings["ConfirmBrokerSymbols"], "false")


if __name__ == "__main__":
    unittest.main()

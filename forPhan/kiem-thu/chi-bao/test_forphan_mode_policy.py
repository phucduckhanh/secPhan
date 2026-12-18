import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("forphan_mode_policy", ROOT / "nghien-cuu/forphan_mode_policy.py")
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)


class ModePolicyTests(unittest.TestCase):
    def test_modes_are_ordered_by_sensitivity(self):
        self.assertEqual(MOD.policy_for("Bắt nhịp mạnh")["breakout_length"], 10)
        self.assertEqual(MOD.policy_for("Cân bằng")["breakout_length"], 20)
        self.assertEqual(MOD.policy_for("Bảo toàn")["breakout_length"], 30)

    def test_unknown_mode_is_rejected(self):
        with self.assertRaises(ValueError):
            MOD.policy_for("tự tối ưu")


if __name__ == "__main__":
    unittest.main()

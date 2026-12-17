import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("forphan_release_gate", ROOT / "nghien-cuu/forphan_release_gate.py")
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)


class ReleaseGateTests(unittest.TestCase):
    def test_empty_receipts_are_blocked(self):
        result = MOD.release_status({})
        self.assertFalse(result["ready"])
        self.assertEqual(set(result["blocked_by"]), set(MOD.REQUIRED))

    def test_only_all_receipts_open_release(self):
        result = MOD.release_status({key: True for key in MOD.REQUIRED})
        self.assertTrue(result["ready"])
        self.assertEqual(result["blocked_by"], ())


if __name__ == "__main__":
    unittest.main()

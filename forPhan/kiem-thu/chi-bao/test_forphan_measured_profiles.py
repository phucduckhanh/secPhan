import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "nghien-cuu"))

from forphan_measured_profiles import MEASURED_PROFILES, find_profile


class MeasuredProfilesTest(unittest.TestCase):
    def test_catalog_has_only_explicit_surveyed_profiles(self):
        self.assertEqual(len(MEASURED_PROFILES), 4)
        self.assertTrue(all(p.status == "surveyed" for p in MEASURED_PROFILES))

    def test_exact_context_match(self):
        self.assertEqual(find_profile("OANDA", "XAUUSD", "45").exit_rule, 0)
        self.assertIsNone(find_profile("OANDA", "XAUUSD", "15"))

    def test_matching_is_case_insensitive(self):
        self.assertEqual(find_profile("binance", "ethusdt", "45").atr_length, 14)


if __name__ == "__main__":
    unittest.main()

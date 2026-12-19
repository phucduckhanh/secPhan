import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from rank_symbols import stats


class SymbolRankingTests(unittest.TestCase):
    def test_excludes_future_closes_and_old_entries(self):
        def trade(t, end, exit_price):
            return dict(time=t, exit_time=end, entry=100, stop=90, side=1, exit=exit_price)
        result = stats([trade(0, 2, 110), trade(3, 4, 110),
                        trade(5, 11, 1000), trade(6, None, None)], 1, 10, 0)
        self.assertEqual(result["trades"], 1)
        self.assertEqual(result["net_r"], 1)

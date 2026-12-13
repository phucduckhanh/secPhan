"""Check the ordered-search invariant used to stop Pine TP search early.

This validates the mathematical search, not full Pine execution parity.
"""
import math
import random
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def search(values, families, direction, anchor, atr, tick, bounded):
    order = sorted(range(len(values)), key=lambda i: (math.isnan(values[i]), direction * values[i]))
    result = None
    for a, ia in enumerate(order):
        x = values[ia]
        if (x-anchor)*direction > max(.5*atr, tick) and a < len(order)-1 and result is None:
            for ib in order[a+1:]:
                y = values[ib]
                if families[ia] != families[ib] and abs(y-x) <= .5*atr and result is None:
                    result = ((x+y)/2, 'confluence')
                    if bounded:
                        break
                if bounded and abs(y-x) > .5*atr:
                    break
        if bounded and result is not None:
            break
    if result is not None:
        return result
    # The first qualifying single level, otherwise the unchanged ATR fallback.
    return next(((values[i], 'single') for i in order if (values[i]-anchor)*direction >= max(atr, tick)),
                (anchor+direction*max(3*atr, tick), 'fallback'))


class TargetSearch(unittest.TestCase):
    def test_bounded_search_matches_original_exhaustive_order(self):
        rng = random.Random(140)
        for _ in range(10000):
            atr = rng.choice([0, .01, 1, 10, 100])
            values = [rng.choice([float('nan'), 0, 1, 2, rng.uniform(-200, 200)]) for _ in range(rng.randint(4, 18))]
            families = [rng.randrange(4) for _ in values]
            direction, anchor, tick = rng.choice([-1, 1]), rng.uniform(-100, 100), rng.choice([.001, .1, 1])
            args = (values, families, direction, anchor, atr, tick)
            self.assertEqual(search(*args, bounded=True), search(*args, bounded=False))

    def test_pine_only_stops_after_first_match_or_outside_sorted_band(self):
        pine = (ROOT/'tradingview/secPhan.pine').read_text()
        body = pine.split('f_target(int s,')[1].split('// 4. TRẠNG THÁI')[0]
        self.assertIn('array.sort_indices(cand, s == 1 ? order.ascending : order.descending)', body)
        self.assertIn('if math.abs(y - x) > 0.5 * rangeAtr\n                    break', body)
        self.assertIn('why := "2 họ công cụ hội tụ"\n                    break', body)
        self.assertIn('if not na(res)\n            break', body)


if __name__ == '__main__':
    unittest.main()

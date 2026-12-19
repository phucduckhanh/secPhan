import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
import research_tv_frames as tv


class TvFrameTests(unittest.TestCase):
    def test_reject_conflicting_capture(self):
        def line(high):
            return f"FPAUDIT1|for|oldhash|BINANCE:BTCUSDT|15|1000|2000|10|{high}|9|10|0|na|na|na|2000|END"
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)
            (path/"a.csv").write_text(line(11))
            (path/"b.csv").write_text(line(12))
            with self.assertRaisesRegex(ValueError, "Conflicting native OHLC"):
                tv.load_captures(path)

    def test_stop_and_next_open(self):
        bars = [(i*1000, 10, 11, 9, 10, (i+1)*1000) for i in range(5)]
        states = [(-1, 12), (-1, 12), (1, 9.5), (1, 9.5), (-1, 11)]
        with patch.object(tv, "WARMUP", 2), patch.object(tv, "supertrend", return_value=states):
            trades = tv.replay(bars, (10, 3))
        self.assertEqual(len(trades), 1)
        self.assertEqual((trades[0]["start"], trades[0]["exit"], trades[0]["reason"]),
                         (3000, 9.5, "stop"))

    def test_higher_filter_never_uses_future_close(self):
        bars = [(i*1000, 10, 11, 9, 10, (i+1)*1000) for i in range(5)]
        higher = [(-3000,10,11,9,10,-2000), (-2000,10,11,9,10,-1000),
                  (-1000,10,11,9,10,0), (0,10,11,9,10,3000),
                  (3000,10,11,9,10,5000)]
        trade = dict(start=3000,end=5000,entry=10,exit=11,risk=1,side=1)
        states = [(-1,12),(-1,12),(-1,12),(1,9),(-1,12)]
        with patch.object(tv,"WARMUP",2), patch.object(tv,"replay",return_value=[trade]), patch.object(tv,"supertrend",return_value=states):
            eligible, aligned = tv.filtered_m15(bars,higher)
        self.assertEqual(eligible,[trade])
        self.assertEqual(aligned,[trade])

    def test_score_excludes_crossing_window(self):
        trades = [dict(start=1,end=5,entry=10,exit=12,risk=1,side=1)]
        self.assertEqual(tv.score(trades, 2, 6, 0)["trades"], 0)
        self.assertEqual(tv.score(trades, 0, 6, 0)["net_r"], 2)


if __name__ == "__main__":
    unittest.main()

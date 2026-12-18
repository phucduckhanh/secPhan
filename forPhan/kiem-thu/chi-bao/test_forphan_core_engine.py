import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPO = ROOT.parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


E = _load("forphan_core_engine", ROOT / "nghien-cuu/forphan_core_engine.py")


class CoreEngineTests(unittest.TestCase):
    def setUp(self):
        self.bars = E.load_bars(REPO / "du-lieu/binance/BTCUSDT_45m.csv")

    def test_rma_seeds_with_sma(self):
        self.assertEqual(E.rma([1.0, 2.0, 3.0, 4.0], 3)[:3], [None, None, 2.0])
        self.assertAlmostEqual(E.rma([1.0, 2.0, 3.0, 4.0], 3)[3], (4 + 2 * 2) / 3)

    def test_linreg_endpoint(self):
        self.assertAlmostEqual(E.linreg([1.0, 2.0, 3.0, 4.0], 4)[3], 4.0)

    def test_supertrend_matches_secphan_reference(self):
        chi_bao = REPO / "secPhan/nghien-cuu/chi_bao.py"
        try:
            import pandas as pd
            cb = _load("chi_bao", chi_bao)
        except Exception as exc:  # noqa: BLE001
            self.skipTest(f"reference unavailable: {exc}")
        b = self.bars
        frame = pd.DataFrame({"high": b.high, "low": b.low, "close": b.close})
        for n, f in ((10, 2.5), (14, 2.0), (10, 3.0)):
            ref_dir, ref_line = cb.supertrend(frame, n, f)
            line, direction = E.supertrend(b, f, n)
            for i in range(n, len(b)):
                self.assertEqual(ref_dir.iloc[i], 1 if direction[i] < 0 else -1)
                self.assertAlmostEqual(ref_line.iloc[i], line[i], places=6)

    def test_stop_and_reverse_and_identical_confirmed_path(self):
        n, f = E.profile_for("BINANCE", "BTCUSDT", "45")
        self.assertEqual((n, f), (10, 2.5))
        base = E.run_engine(self.bars, n, f)
        for t, nxt in zip(base.trades, base.trades[1:]):
            self.assertEqual(t.exit_i, nxt.entry_i)
            self.assertEqual(t.side, -nxt.side)
        for mode in E.MODES:
            adv = E.run_engine(self.bars, n, f, mode=mode, advisory=True)
            self.assertEqual([(t.side, t.entry_i, t.exit_i) for t in adv.trades],
                             [(t.side, t.entry_i, t.exit_i) for t in base.trades])

    def test_costs_reduce_returns(self):
        run = E.run_engine(self.bars, 10, 2.5)
        gross = E.metrics(E.trade_returns(run.trades, 0))
        net = E.metrics(E.trade_returns(run.trades, 12))
        self.assertEqual(gross["trades"], net["trades"])
        self.assertLess(net["expectancy_pct"], gross["expectancy_pct"])

    def test_long_only_has_no_short_trades(self):
        run = E.run_engine(self.bars, 10, 2.5, side="Chỉ BUY")
        self.assertTrue(run.trades and all(t.side == 1 for t in run.trades))


if __name__ == "__main__":
    unittest.main()

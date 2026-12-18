#!/usr/bin/env python3
"""Evaluate chart Supertrend candidates on verified Binance spot candles.

This research replay omits broker execution and is not a Pine or MT5 parity test.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "forPhan/scripts"), str(ROOT / "forPhan/nghien-cuu")]
from forphan_research_catalog import FRAMES
from pilot_priority_st import PARAMS, replay, metrics, supertrend
from priority_coverage import MANIFEST, ARCHIVES, read_symbol, aggregate
from measure_priority_moves import move_blocks, signal_metrics

SYMBOLS = ("BTCUSDT", "ETHUSDT", "SOLUSDT")
COST_BPS = 10
BASE_45 = {"BTCUSDT": (10, 2.5), "ETHUSDT": (14, 2.0), "SOLUSDT": (10, 2.5)}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def choose(train, validation, baseline):
    base = validation[baseline]
    btrade, bsignal = base["trade"], base["signal"]
    if (btrade["trades"] < 3 or btrade["expectancy_r"] is None
            or bsignal["precision"] is None or bsignal["recall"] is None):
        return baseline, True
    eligible = []
    for param, row in validation.items():
        t, s = row["trade"], row["signal"]
        if (train[param] >= 5 and t["trades"] >= 3 and t["expectancy_r"] is not None
                and t["expectancy_r"] > max(0, btrade["expectancy_r"])
                and t["drawdown_r"] <= btrade["drawdown_r"] * 1.10
                and s["precision"] is not None and s["recall"] is not None
                and s["precision"] >= bsignal["precision"] - .05
                and s["recall"] >= bsignal["recall"] - .05):
            eligible.append(param)
    if not eligible:
        return baseline, True
    return max(eligible, key=lambda p: validation[p]["trade"]["expectancy_r"]
               - .25 * validation[p]["trade"]["drawdown_r"] / validation[p]["trade"]["trades"]), False


def evaluate(bars, horizon, baseline):
    n = len(bars)
    if n < 250:
        return dict(status="insufficient_warmup", folds=[], summary=None)
    params = tuple(dict.fromkeys((*PARAMS, baseline)))
    states = {p: supertrend(bars, *p) for p in params}
    trades = {p: replay(bars, *p, cost_bps=COST_BPS) for p in params}

    def window(p, lo, hi):
        blocks = move_blocks(bars, lo, hi, horizon)
        return dict(trade=metrics(trades[p], lo, hi), signal=signal_metrics(states[p], blocks))

    def closed(p, lo, hi):
        return [t for t in trades[p] if lo <= t["entry_bar"] < t["exit_bar"] < hi]

    folds, selected_trades, baseline_trades = [], [], []
    for cut in (60, 70, 80, 90):
        train_end, test_start, test_end = (n * x // 100 for x in (cut-10, cut, cut+10))
        if train_end <= 200 or test_end <= test_start:
            continue
        train = {p: len(closed(p, 200, train_end)) for p in params}
        validation = {p: window(p, train_end, test_start) for p in params}
        selected, fallback = choose(train, validation, baseline)
        candidate = window(selected, test_start, test_end)
        base = window(baseline, test_start, test_end)
        selected_trades.extend(closed(selected, test_start, test_end))
        baseline_trades.extend(closed(baseline, test_start, test_end))
        folds.append(dict(train=[200, train_end], validation=[train_end, test_start],
                          oos=[test_start, test_end], selected=list(selected), fallback=fallback,
                          validation_metrics={f"{p[0]}/{p[1]:g}": validation[p] for p in params},
                          oos_candidate=candidate, oos_baseline=base))
    if not folds:
        return dict(status="insufficient_windows", folds=[], summary=None)
    return dict(status="research_only", folds=folds,
                summary=dict(candidate=metrics(selected_trades, 200, n),
                             baseline=metrics(baseline_trades, 200, n),
                             oos_folds=len(folds), promoted=False))


def build():
    manifest = json.loads(MANIFEST.read_text())
    results = []
    for symbol in SYMBOLS:
        raw = read_symbol(symbol, manifest, ARCHIVES)
        for frame, spec in FRAMES.items():
            bars = list(aggregate(raw, spec["minutes"], frame == "W"))
            baseline = BASE_45[symbol] if frame == "45" else (10, 3.0)
            results.append(dict(feed="BINANCE_SPOT", symbol=symbol, frame=spec["name"],
                                bars=len(bars), baseline=list(baseline),
                                **evaluate(bars, spec["horizon"], baseline)))
    return dict(scope="research_only_chart_supertrend_walk_forward",
                manifest_sha256=digest(MANIFEST), cost_bps_assumed_round_trip=COST_BPS,
                source_sha256={str(p.relative_to(ROOT)): digest(p) for p in
                    (Path(__file__).resolve(), ROOT / "forPhan/scripts/pilot_priority_st.py",
                     ROOT / "forPhan/scripts/measure_priority_moves.py",
                     ROOT / "forPhan/scripts/priority_coverage.py",
                     ROOT / "forPhan/scripts/download_binance_ohlc.py",
                     ROOT / "forPhan/nghien-cuu/forphan_research_catalog.py")},
                selection="Expanding training, preceding validation, disjoint OOS. Selection uses validation only.",
                limitations=["Chart Supertrend reversal proxy; baseline uses secPhan profile parameters only",
                             "No Pine position, lower timeframe exit, or MT5 execution parity",
                             "No broker spread, swap, slippage, stops or portfolio simulation",
                             "OOS excludes boundary-crossing trades; fixed ATR blocks can bias signal metrics",
                             "Spot short trades are analytical; no promotion to broker settings"],
                results=results)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    report = build()
    a.out.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print(f"Saved {len(report['results'])} research combinations")


if __name__ == "__main__":
    main()

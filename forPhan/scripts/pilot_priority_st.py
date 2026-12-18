#!/usr/bin/env python3
"""Exploratory chart-only ST replay on real Binance OHLC. Not Pine parity."""
import argparse
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
from priority_coverage import MANIFEST, ARCHIVES, read_symbol, aggregate

PARAMS = ((10, 3.0), (10, 2.5), (14, 2.0), (20, 5.0))
BASE = PARAMS[0]
COST_BPS = 5  # assumed round-trip sensitivity, not observed spread/fees
FRAMES = {"15m": 15, "45m": 45, "1h": 60, "4h": 240}


def supertrend(bars, length, factor):
    """Wilder ATR and ST bands; reconcile against Pine before using for decisions."""
    result = [None] * len(bars)
    tr_seed = []
    atr = upper = lower = previous_close = None
    direction = -1
    for i, (_, _, high, low, close, _) in enumerate(bars):
        tr = high - low if previous_close is None else max(high-low, abs(high-previous_close), abs(low-previous_close))
        if atr is None:
            tr_seed.append(tr)
            if len(tr_seed) < length:
                previous_close = close
                continue
            atr = sum(tr_seed) / length
        else:
            atr = (atr * (length - 1) + tr) / length
        midpoint = (high + low) / 2
        basic_upper, basic_lower = midpoint + factor * atr, midpoint - factor * atr
        if upper is None:
            upper, lower = basic_upper, basic_lower
            direction = -1
        else:
            prev_upper, prev_lower = upper, lower
            upper = basic_upper if basic_upper < prev_upper or previous_close > prev_upper else prev_upper
            lower = basic_lower if basic_lower > prev_lower or previous_close < prev_lower else prev_lower
            if direction == -1:
                direction = 1 if close > upper else -1
            else:
                direction = -1 if close < lower else 1
        result[i] = (direction, lower if direction == 1 else upper)
        previous_close = close
    return result


def replay(bars, length, factor, cost_bps=COST_BPS):
    st = supertrend(bars, length, factor)
    trades, position = [], None
    for i in range(1, len(bars)):
        if st[i] is None or st[i-1] is None or st[i][0] == st[i-1][0]:
            continue
        direction, stop = st[i]
        close = bars[i][4]
        if position:
            j, side, entry, risk = position
            # Parent OHLC extrema include the exit candle, exclude entry candle.
            hi = max(b[2] for b in bars[j+1:i+1])
            lo = min(b[3] for b in bars[j+1:i+1])
            mfe = max(0, (hi-entry) if side == 1 else (entry-lo)) / risk
            mae = max(0, (entry-lo) if side == 1 else (hi-entry)) / risk
            r = ((close-entry)*side - entry*cost_bps/10000) / risk
            trades.append(dict(entry_bar=j, exit_bar=i, r=r, mfe=mfe, mae=mae))
            position = None
        risk = (close - stop) * direction
        if risk > 0 and math.isfinite(risk):
            position = (i, direction, close, risk)
    return trades


def metrics(trades, start, end):
    selected = [t for t in trades if start <= t["entry_bar"] < t["exit_bar"] < end]
    rs = [t["r"] for t in selected]
    wins = sum(max(r, 0) for r in rs)
    losses = sum(max(-r, 0) for r in rs)
    eq = peak = dd = 0.0
    for r in rs:
        eq += r
        peak = max(peak, eq)
        dd = max(dd, peak-eq)
    n = len(rs)
    return dict(trades=n, expectancy_r=sum(rs)/n if n else None,
                pf=wins/losses if losses else None, drawdown_r=dd,
                win_rate=sum(r > 0 for r in rs)/n if n else None,
                mfe_r=sum(t["mfe"] for t in selected)/n if n else None,
                mae_r=sum(t["mae"] for t in selected)/n if n else None)


def evaluate(bars):
    trades = {p: replay(bars, *p) for p in PARAMS}
    n = len(bars)
    folds = []
    for cut in (60, 70, 80, 90):
        train_end, test_start, test_end = n*(cut-10)//100, n*cut//100, n*(cut+10)//100
        if train_end < 200 or test_end <= test_start:
            continue
        train = {p: metrics(trades[p], 200, train_end) for p in PARAMS}
        val = {p: metrics(trades[p], train_end, test_start) for p in PARAMS}
        base_dd = val[BASE]["drawdown_r"]
        eligible = [p for p in PARAMS if train[p]["trades"] >= 5 and val[p]["trades"] >= 3
                    and val[p]["drawdown_r"] <= base_dd * 1.10]
        chosen = max(eligible, key=lambda p: val[p]["expectancy_r"] - 0.25 * val[p]["drawdown_r"] / val[p]["trades"]) if eligible else BASE
        folds.append(dict(train=[200, train_end], validation=[train_end, test_start],
            oos=[test_start, test_end], selected=list(chosen), selection_fallback=not bool(eligible),
            validation_metrics={f"{p[0]}/{p[1]}": val[p] for p in PARAMS},
            oos_candidate=metrics(trades[chosen], test_start, test_end),
            oos_baseline=metrics(trades[BASE], test_start, test_end)))
    return folds


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--manifest", type=Path, default=MANIFEST)
    p.add_argument("--archives", type=Path, default=ARCHIVES)
    args = p.parse_args()
    manifest = json.loads(args.manifest.read_text())
    results = []
    for symbol in sorted({r["symbol"] for r in manifest["archives"]}):
        raw = read_symbol(symbol, manifest, args.archives)
        for frame, minutes in FRAMES.items():
            bars = list(aggregate(raw, minutes))
            results.append(dict(symbol=symbol, frame=frame, bars=len(bars), folds=evaluate(bars)))
    args.out.write_text(json.dumps(dict(scope="PROXY_chart_only_not_Pine_or_execution",
        source="BINANCE_SPOT", cost_bps_assumed=COST_BPS,
        limitations=["No lower-timeframe exits or advisory events", "Two-sided analytical signals; spot shorts may not be executable",
                     "No precision/recall labels, no native parity or release evidence",
                     "Selection uses validation only; OOS windows exclude crossing trades"],
        results=results), indent=2, allow_nan=False) + "\n")
    print("saved proxy folds for", len(results), "symbol/timeframe pairs")


if __name__ == "__main__":
    main()

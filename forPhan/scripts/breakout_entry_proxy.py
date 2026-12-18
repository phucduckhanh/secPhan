#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Compare chart breakout re-entry with the baseline on verified Binance data.

This is a causal proxy, not a Pine execution or a release gate. The 15m exit
path approximates the default crypto lower-timeframe policy on 45m charts.
"""
import argparse
import hashlib
import json
from pathlib import Path
from statistics import mean

from priority_coverage import ROOT, MANIFEST, ARCHIVES, read_symbol, aggregate
from pilot_priority_st import supertrend
from build_filter_lab import SOURCE
import sys
sys.path.insert(0, str(ROOT / "forPhan/nghien-cuu"))
from forphan_proxy_backtest import momentum_series

MODES = {"fast10": 10, "balanced20": 20, "conservative30": 30}


def prepare(raw, symbol):
    bars = list(aggregate(raw, 45))
    lower = list(aggregate(raw, 15))
    # Match the fixed profiles in the production Pine for these Binance pairs.
    n, factor = (14, 2.0) if symbol == "ETHUSDT" else (10, 2.5)
    st = supertrend(bars, n, factor)
    ltf = supertrend(lower, 10, 3.0)
    mom = momentum_series([b[4] for b in bars], [b[2] for b in bars], [b[3] for b in bars])
    by_time = {b[0]: (b, ltf[i]) for i, b in enumerate(lower)}
    children = [[by_time.get(b[0] + j * 900000) for j in range(3)] for b in bars]
    return bars, st, mom, children


def replay(features, length, enabled, start, end, use_ltf):
    bars, st, mom, children = features
    pos = 0
    pending = False
    last_dir = 0
    trades = []
    entry = risk = best = worst = entry_bar = None
    for i in range(200, end):
        if not st[i] or not st[i-1] or mom[i] is None or mom[i-1] is None:
            continue
        b = bars[i]
        direction, stop = st[i]
        flip = direction != st[i-1][0]
        vol_mean = mean(x[5] for x in bars[i-19:i+1])
        active = vol_mean > 0 and b[5] >= vol_mean
        hold = False
        if pos and mom[i-1] is not None:
            prev_mean = mean(x[5] for x in bars[i-20:i])
            hold = prev_mean > 0 and bars[i-1][5] >= prev_mean and mom[i-1]*pos > 0 and (mom[i-1]-mom[i-2])*pos > 0
        exited = False
        if pos:
            exit_px = None
            for child in children[i]:
                if child is None or child[1] is None:
                    continue
                lb, ld = child
                best = max(best, lb[2]) if pos == 1 else min(best, lb[3])
                worst = min(worst, lb[3]) if pos == 1 else max(worst, lb[2])
                ld = ld[0]
                profitable = (lb[4] - entry) * pos > 0
                if not use_ltf:
                    continue
                if pending:
                    if ld == -pos and not hold and profitable:
                        exit_px = lb[4]
                        break
                    pending = False
                elif last_dir == pos and ld == -pos and profitable:
                    pending = True
                last_dir = ld
            if exit_px is None and direction != pos:
                exit_px = b[4]
            if exit_px is not None:
                if start <= entry_bar < i < end:
                    trades.append(dict(entry=entry, exit=exit_px, direction=pos, risk=risk,
                    mfe=max(0, (best-entry)*pos)/risk, mae=max(0, (entry-worst)*pos)/risk))
                pos = 0
                pending = False
                exited = True
        # Pine uses crossover(close, highest(high, length)[1]) and its mirror.
        hi = max(x[2] for x in bars[i-length:i])
        lo = min(x[3] for x in bars[i-length:i])
        prev_hi = max(x[2] for x in bars[i-length-1:i-1])
        prev_lo = min(x[3] for x in bars[i-length-1:i-1])
        up = b[4] > hi and bars[i-1][4] <= prev_hi
        down = b[4] < lo and bars[i-1][4] >= prev_lo
        momentum = (mom[i]-mom[i-1])*direction > 0 and mom[i]*direction > 0
        momentum_ok = momentum and (active or length == 10)
        breakout = enabled and not exited and not flip and momentum_ok and (up if direction == 1 else down)
        if not pos and (flip or breakout):
            unit = (b[4] - stop) * direction
            if unit > 0:
                pos, entry, risk = direction, b[4], unit
                entry_bar = i
                best = worst = entry
                pending = False
                last_dir = children[i][-1][1][0] if children[i] and children[i][-1] and children[i][-1][1] else 0
    return trades


def summarize(trades, cost_bps):
    rs = [((t["exit"]-t["entry"])*t["direction"] - t["entry"]*cost_bps/10000)/t["risk"] for t in trades]
    wins, losses = sum(max(r, 0) for r in rs), sum(max(-r, 0) for r in rs)
    eq = peak = dd = 0.0
    for r in rs:
        eq += r
        peak = max(peak, eq)
        dd = max(dd, peak-eq)
    return dict(trades=len(rs), expectancy_r=mean(rs) if rs else None,
                pf=wins/losses if losses else None, drawdown_r=dd,
                mfe_r=mean(t["mfe"] for t in trades) if trades else None,
                mae_r=mean(t["mae"] for t in trades) if trades else None)


def evaluate(features):
    n = len(features[0])
    windows = {"in_sample": (200, n*60//100), "validation": (n*60//100, n*80//100),
               "out_of_sample": (n*80//100, n)}
    result = {}
    for name, (start, end) in windows.items():
        result[name] = {}
        for use_ltf in (False, True):
            scenario = result[name]["explicit_15m_exit" if use_ltf else "chart_exit"] = {}
            for mode, length in MODES.items():
                scenario[mode] = {}
                for enabled in (False, True):
                    trades = replay(features, length, enabled, start, end, use_ltf)
                    scenario[mode]["breakout" if enabled else "baseline"] = {
                        str(cost): summarize(trades, cost) for cost in (5, 10, 20)}
    return result


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True, type=Path)
    args = p.parse_args()
    manifest = json.loads(MANIFEST.read_text())
    results = {}
    for symbol in sorted({r["symbol"] for r in manifest["archives"]}):
        raw = read_symbol(symbol, manifest, ARCHIVES)
        features = prepare(raw, symbol)
        results[symbol] = dict(bars=len(features[0]), first_ms=features[0][0][0],
                               last_ms=features[0][-1][0], windows=evaluate(features))
    report = dict(scope="research_proxy_not_native_or_release", source="BINANCE_SPOT",
        timeframe="45m", exit_scenarios=["chart_exit (default for these profiles)", "explicit_15m_exit"],
        manifest_sha256=hashlib.sha256(MANIFEST.read_bytes()).hexdigest(),
        pine_base_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        lab_sha256=hashlib.sha256((ROOT / "forPhan/tradingview/thu-nghiem/forPhan-breakout-lab.pine").read_bytes()).hexdigest(),
        script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        assumptions=["Close fills, no slippage beyond assumed round-trip bps",
                     "State carried from past; trades crossing split boundaries excluded",
                     "15m exit scenario explicitly selected; chart exit is default for these profiles",
                     "No native Pine parity, reference filter or 1m mode",
                     "Spot SELL is analytical; execution may be unavailable",
                     "Historical split may have been examined in prior research; not fresh holdout",
                     "Fixed policies, no selection or promotion from these results"], results=results)
    args.out.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    print("Saved", args.out, "for", len(results), "symbols")


if __name__ == "__main__":
    main()

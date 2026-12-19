#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Compare M15 entries with one completed M1 or M5 candle of delay."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
from priority_coverage import ARCHIVES, read_symbol, aggregate
from pilot_priority_st import supertrend
from research_concurrency import crypto_manifests

MINUTE = 60000
VARIANTS = ("immediate", "M1_wait", "M1_wait_aligned", "M5_wait", "M5_wait_aligned")


def states(bars, minutes):
    return {b[0] + minutes * MINUTE: st for b, st in zip(bars, supertrend(bars, 10, 3))
            if st is not None}


def delay_minutes(variant):
    return 1 if variant.startswith("M1_") else 5 if variant.startswith("M5_") else 0


def evaluate(raw):
    if not raw or any(b[0]-a[0] != MINUTE for a, b in zip(raw, raw[1:])):
        raise ValueError("Expected contiguous real M1 OHLC")
    m5, m15 = list(aggregate(raw, 5)), list(aggregate(raw, 15))
    if len(m15) <= 200:
        return []
    s1, s5 = states(raw, 1), states(m5, 5)
    st = supertrend(m15, 10, 3)
    flips = [(b[0]+15*MINUTE, d[0], d[1])
             for i, (b, d) in enumerate(zip(m15, st))
             if i and d and st[i-1] and d[0] != st[i-1][0]]
    origin = raw[0][0]
    results = []
    for (signal, side, stop), (exit_time, _, _) in zip(flips, flips[1:]):
        if signal < m15[200][0]+15*MINUTE:
            continue
        start = (signal-origin)//MINUTE
        end = (exit_time-origin)//MINUTE
        if start < 0 or end >= len(raw) or raw[start][0] != signal or raw[end][0] != exit_time:
            continue
        outcomes = {}
        for variant in VARIANTS:
            wait = delay_minutes(variant)
            entry_i = start + wait
            # At entry, only the candle that has just closed is available.
            micro = s1 if wait == 1 else s5
            state = micro.get(signal + wait*MINUTE)
            if variant.endswith("_aligned") and (state is None or state[0] != side):
                continue
            if entry_i >= end:
                continue
            entry = raw[entry_i][1]
            if (entry-stop)*side <= 0:
                continue
            # Cancel delayed entry if the initial stop was touched while waiting.
            if any((b[3] <= stop if side == 1 else b[2] >= stop)
                   for b in raw[start:entry_i]):
                continue
            exit_price = raw[end][1]
            for b in raw[entry_i:end]:
                _, o, h, l, _, _ = b
                if (o-stop)*side <= 0:
                    exit_price = o
                    break
                if (l <= stop if side == 1 else h >= stop):
                    exit_price = stop
                    break
            outcomes[variant] = (entry, exit_price, abs(entry-stop), side)
        results.append((signal, outcomes))
    return results


def metrics(rows, variant, bps):
    rs = []
    for _, outcomes in rows:
        if variant in outcomes:
            entry, exit_price, risk, side = outcomes[variant]
            rs.append(((exit_price-entry)*side-entry*bps/10000)/risk)
    gains = sum(max(0, r) for r in rs)
    losses = sum(max(0, -r) for r in rs)
    equity = peak = dd = 0
    for r in rs:
        equity += r
        peak = max(peak, equity)
        dd = max(dd, peak-equity)
    return dict(trades=len(rs), skipped=len(rows)-len(rs), net_r=equity,
                expectancy_r=equity/len(rs) if rs else None,
                pf=gains/losses if losses else None, sequential_dd_r=dd)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    manifests = [json.loads(p.read_text()) for p in crypto_manifests()]
    manifest = dict(archives=[a for m in manifests for a in m["archives"]])
    report = dict(scope="exploratory_spot_proxy_not_exness", promotion=False,
                  assumptions=["M15 ST 10/3 flips, entry next available M1 open",
                    "Wait one complete M1/M5 candle after signal; aligned variants require matching micro ST 10/3",
                    "Initial M15 stop fixed; exit next M15 flip or stop, gap at worse open",
                    "Costs 10/20 bps round trip assumed, shorts hypothetical",
                    "Five chronological windows, no parameter fitting, exclude trades crossing window end",
                    "Previously examined data, no untouched holdout; no tick/spread/swap or portfolio simulation"],
                  source_sha256={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                                 for p in [Path(__file__).resolve(), *crypto_manifests()]},
                  symbols={})
    for symbol in ("BTCUSDT", "ETHUSDT", "SOLUSDT"):
        raw = read_symbol(symbol, manifest, ARCHIVES)
        rows = evaluate(raw)
        lo, hi = raw[0][0], raw[-1][0]+MINUTE
        cuts = [lo+(hi-lo)*i//10 for i in range(5, 11)]
        # evaluate() only includes opportunities with a subsequent M15 flip.
        # Window membership is based on signal time, so near-boundary exits can cross.
        # Keep the same opportunities for every variant.
        windows = []
        for a, b in zip(cuts, cuts[1:]):
            selected = [r for r in rows if a <= r[0] < b]
            windows.append(dict(start_ms=a, end_ms=b,
                metrics={v: {str(c): metrics(selected, v, c) for c in (10, 20)} for v in VARIANTS}))
        selected = [r for r in rows if cuts[0] <= r[0] < cuts[-1]]
        report["symbols"][symbol] = dict(start_ms=lo, end_ms=hi, windows=windows,
            pooled={v: {str(c): metrics(selected, v, c) for c in (10, 20)} for v in VARIANTS})
    # The windows are descriptive signal-time windows, not independently reset portfolios.
    report["assumptions"][-2] = "Five chronological signal-time windows; exits may cross boundaries, no parameter fitting"
    with args.out.open("x") as f:
        json.dump(report, f, indent=2, allow_nan=False)
        f.write("\n")


if __name__ == "__main__":
    main()

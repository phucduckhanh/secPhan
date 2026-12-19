#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Paired M15 entries, optional closed M45 filter, M1/M5 exit research."""
import argparse
from bisect import bisect_right
import hashlib
import json
from pathlib import Path
from statistics import median
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
from priority_coverage import MANIFEST, ARCHIVES, read_symbol, aggregate
from pilot_priority_st import supertrend
from research_concurrency import crypto_manifests

MINUTE = 60000
VARIANTS = ("M15", "M1x1", "M1x2", "M1x5", "M5x1", "M5x2")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def exit_trade(raw, start, end, side, stop, micro, step=0, confirmations=0):
    """Enter at raw[start] open. Decisions use completed micro bars only."""
    streak = 0
    for i in range(start, end+1):
        t, o, h, l, c, _ = raw[i]
        if (o-stop)*side <= 0:
            return dict(price=o, time=t, reason="gap_stop")
        if i == end:
            return dict(price=o, time=t, reason="M15")
        if step and i > start and t % (step*MINUTE) == 0:
            state = micro.get(t)
            streak = streak+1 if state and state[0] == -side else 0
            if streak >= confirmations:
                return dict(price=o, time=t, reason="micro")
        if (l <= stop if side == 1 else h >= stop):
            return dict(price=stop, time=t+MINUTE, reason="stop")
    raise ValueError("Missing exit")


def signals(bars):
    states = supertrend(bars, 10, 3)
    return {b[0]+(bars[1][0]-bars[0][0]): st for b, st in zip(bars, states) if st is not None}


def symbol_trades(symbol, manifest):
    raw = read_symbol(symbol, manifest, ARCHIVES)
    if any(b[0]-a[0] != MINUTE for a, b in zip(raw, raw[1:])):
        raise ValueError("Discontinuous minute source")
    m5 = list(aggregate(raw, 5))
    m15 = list(aggregate(raw, 15))
    m45 = list(aggregate(raw, 45))
    s1 = signals(raw)
    s5 = signals(m5)
    s15 = supertrend(m15, 10, 3)
    s45 = signals(m45)
    t45 = sorted(s45)
    flips = [(b[0]+15*MINUTE, state[0], state[1]) for j, (b, state) in enumerate(zip(m15, s15))
             if j and state and s15[j-1] and state[0] != s15[j-1][0]]
    origin = raw[0][0]
    warmup = m45[200][0]+45*MINUTE
    trades = []
    for (entry_time, side, stop), (exit_time, _, _) in zip(flips, flips[1:]):
        if entry_time < warmup:
            continue
        start, end = (entry_time-origin)//MINUTE, (exit_time-origin)//MINUTE
        if start < 0 or end >= len(raw) or raw[start][0] != entry_time or raw[end][0] != exit_time:
            continue
        entry = raw[start][1]
        if (entry-stop)*side <= 0:
            continue
        idx = bisect_right(t45, entry_time)-1
        aligned = idx >= 0 and s45[t45[idx]][0] == side
        exits = {}
        for name, micro, step, n in (("M15", {}, 0, 0), ("M1x1", s1, 1, 1),
                    ("M1x2", s1, 1, 2), ("M1x5", s1, 1, 5),
                    ("M5x1", s5, 5, 1), ("M5x2", s5, 5, 2)):
            exits[name] = exit_trade(raw, start, end, side, stop, micro, step, n)
        trades.append(dict(symbol=symbol, time=entry_time, side=side, entry=entry, stop=stop,
                           aligned=aligned, exits=exits))
    return trades, warmup, raw[-1][0]+MINUTE


def metrics(trades, variant, bps):
    rs, saved, missed, early, minutes = [], 0.0, 0.0, 0, []
    better = worse = 0
    for t in sorted(trades, key=lambda x: (x["time"], x["symbol"])):
        risk = abs(t["entry"]-t["stop"])
        base = t["exits"]["M15"]
        out = t["exits"][variant]
        cost = t["entry"]*bps/10000
        r = ((out["price"]-t["entry"])*t["side"]-cost)/risk
        baseline = ((base["price"]-t["entry"])*t["side"]-cost)/risk
        delta = r-baseline
        rs.append(r)
        saved += max(0, delta)
        missed += max(0, -delta)
        better += delta > 1e-9
        worse += delta < -1e-9
        if out["time"] < base["time"]:
            early += 1
            minutes.append((base["time"]-out["time"])/MINUTE)
    gains, losses = sum(max(0, r) for r in rs), sum(max(0, -r) for r in rs)
    equity = peak = dd = 0.0
    for r in rs:
        equity += r
        peak = max(peak, equity)
        dd = max(dd, peak-equity)
    return dict(trades=len(rs), net_r=equity, expectancy_r=equity/len(rs) if rs else None,
                pf=gains/losses if losses else None, sequential_dd_r=dd,
                earlier=early, mean_minutes_earlier=sum(minutes)/len(minutes) if minutes else None,
                median_minutes_earlier=median(minutes) if minutes else None,
                improved=better, worsened=worse, saved_r=saved, missed_r=missed)


def run():
    manifests = [json.loads(p.read_text()) for p in crypto_manifests()]
    manifest = dict(archives=[a for m in manifests for a in m["archives"]])
    all_trades, starts, ends = [], [], []
    for symbol in ("BTCUSDT", "ETHUSDT", "SOLUSDT"):
        trades, lo, hi = symbol_trades(symbol, manifest)
        all_trades.extend(trades)
        starts.append(lo)
        ends.append(hi)
    lo, hi = max(starts), min(ends)
    cuts = [lo+(hi-lo)*x//10 for x in range(5, 11)]
    folds, pooled = [], {k: [] for k in ("all", "aligned", "unaligned")}
    for start, end in zip(cuts, cuts[1:]):
        # Require the baseline to close in the same window for paired comparisons.
        eligible = [t for t in all_trades if start <= t["time"] < end
                    and t["exits"]["M15"]["time"] < end]
        sets = dict(all=eligible, aligned=[t for t in eligible if t["aligned"]],
                    unaligned=[t for t in eligible if not t["aligned"]])
        for k in sets:
            pooled[k].extend(sets[k])
        folds.append(dict(start_ms=start, end_ms=end,
                          excluded_crossing=sum(start <= t["time"] < end for t in all_trades)-len(eligible),
                          results={k: {v: metrics(ts, v, 10) for v in VARIANTS} for k, ts in sets.items()}))
    return dict(scope="exploratory_paired_crypto_spot_proxy", promotion=False,
                source_sha256={str(p.relative_to(ROOT)): digest(p) for p in
                    (Path(__file__).resolve(), ROOT/"forPhan/scripts/priority_coverage.py",
                     ROOT/"forPhan/scripts/pilot_priority_st.py",
                     ROOT/"robPhan/scripts/research_concurrency.py",
                     *(crypto_manifests()))},
                assumptions=["BTC/ETH/SOL Binance Spot 1m; short trades hypothetical",
                    "M15 Supertrend 10/3 flips enter next minute open, fixed initial M15 ST stop",
                    "Optional M45 ST 10/3 last closed direction filter",
                    "M1/M5 ST 10/3 opposite direction for 1/2/5 or 1/2 completed bars after entry",
                    "Exit next open on confirmation; stop at level or worse gap, timestamp intraminute stop at minute end",
                    "No re-entry until next M15 flip. M15 baseline exits on next flip or stop",
                    "Five adjacent windows after warmup; exclude baseline trades crossing window end",
                    "10/20 bps assumed round trip; no actual Exness spread, swap, slippage or ticks",
                    "R drawdown is sequential pooled trades, not a portfolio drawdown",
                    "Previously inspected data and multiple comparisons; no untouched holdout"],
                folds=folds, pooled={k: {v: {str(c): metrics(ts, v, c) for c in (10, 20)}
                                         for v in VARIANTS} for k, ts in pooled.items()},
                by_symbol={s: {k: {v: metrics([t for t in ts if t["symbol"] == s], v, 20)
                                      for v in VARIANTS} for k, ts in pooled.items()}
                           for s in ("BTCUSDT", "ETHUSDT", "SOLUSDT")})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    result = run()
    with args.out.open("x") as f:
        json.dump(result, f, indent=2, allow_nan=False)
        f.write("\n")

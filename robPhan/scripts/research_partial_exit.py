#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Paired partial exits on closed M1/M5 reversal states, with M15 remainder."""
import argparse
from bisect import bisect_right
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
from priority_coverage import ARCHIVES, read_symbol, aggregate
from pilot_priority_st import supertrend
from research_m15_micro import MINUTE, signals, exit_trade
from research_concurrency import crypto_manifests

MICRO = {"M1x1": (1, 1), "M1x2": (1, 2), "M1x5": (1, 5),
         "M5x1": (5, 1), "M5x2": (5, 2)}
GATES = {"any": None, "profit_0.5R": .5, "profit_1R": 1.0}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def triggers(raw, start, base, side, stop, states):
    """First qualifying open after completed opposing bars, for each policy."""
    entry = raw[start][1]
    risk = abs(entry-stop)
    found, streak = {}, {name: 0 for name in MICRO}
    for i in range(start+1, len(raw)):
        t, o, *_ = raw[i]
        if t >= base["time"]:
            break
        if (o-stop)*side <= 0:
            break
        for name, (step, needed) in MICRO.items():
            if t % (step*MINUTE):
                continue
            state = states[step].get(t)
            streak[name] = streak[name]+1 if state and state[0] == -side else 0
            if streak[name] < needed:
                continue
            profit_r = (o-entry)*side/risk
            for gate, minimum in GATES.items():
                key = (name, gate)
                if key not in found and (minimum is None or profit_r >= minimum):
                    found[key] = dict(price=o, time=t)
    return found


def collect(symbol, manifest):
    raw = read_symbol(symbol, manifest, ARCHIVES)
    if any(b[0]-a[0] != MINUTE for a, b in zip(raw, raw[1:])):
        raise ValueError("Discontinuous minute source")
    m5, m15, m45 = (list(aggregate(raw, n)) for n in (5, 15, 45))
    states = {1: signals(raw), 5: signals(m5)}
    s15, s45 = supertrend(m15, 10, 3), signals(m45)
    t45 = sorted(s45)
    flips = [(b[0]+15*MINUTE, st[0], st[1]) for j, (b, st) in enumerate(zip(m15, s15))
             if j and st and s15[j-1] and st[0] != s15[j-1][0]]
    origin, warmup = raw[0][0], m45[200][0]+45*MINUTE
    trades = []
    for (time, side, stop), (end_time, _, _) in zip(flips, flips[1:]):
        if time < warmup:
            continue
        start, end = (time-origin)//MINUTE, (end_time-origin)//MINUTE
        if start < 0 or end >= len(raw) or raw[start][0] != time or raw[end][0] != end_time:
            continue
        entry = raw[start][1]
        if (entry-stop)*side <= 0:
            continue
        idx = bisect_right(t45, time)-1
        base = exit_trade(raw, start, end, side, stop, {})
        partial = triggers(raw, start, base, side, stop, states)
        trades.append(dict(symbol=symbol, time=time, side=side, entry=entry, stop=stop,
                           aligned=idx >= 0 and s45[t45[idx]][0] == side,
                           base=base, triggers=partial))
    return trades, warmup, raw[-1][0]+MINUTE


def outcome(t, variant, gate, fraction, cost, extra):
    risk = abs(t["entry"]-t["stop"])
    base = ((t["base"]["price"]-t["entry"])*t["side"]-t["entry"]*cost/10000)/risk
    trigger = t["triggers"].get((variant, gate))
    if not trigger or not fraction:
        return base, base, False
    partial = ((trigger["price"]-t["entry"])*t["side"]-t["entry"]*(cost+extra)/10000)/risk
    return (1-fraction)*base+fraction*partial, base, True


def metrics(trades, policy, cost, extra):
    variant, gate, fraction = policy
    rs, delta, triggered = [], [], 0
    for t in sorted(trades, key=lambda x: (x["time"], x["symbol"])):
        r, base, hit = outcome(t, variant, gate, fraction, cost, extra)
        rs.append(r)
        delta.append(r-base)
        triggered += hit
    gains, losses = sum(max(0, x) for x in rs), sum(max(0, -x) for x in rs)
    eq = peak = dd = 0.0
    for r in rs:
        eq += r
        peak = max(peak, eq)
        dd = max(dd, peak-eq)
    return dict(trades=len(rs), triggered=triggered, net_r=eq,
                expectancy_r=eq/len(rs) if rs else None, pf=gains/losses if losses else None,
                sequential_dd_r=dd, improved=sum(d > 1e-9 for d in delta),
                worsened=sum(d < -1e-9 for d in delta),
                saved_r=sum(max(0, d) for d in delta), missed_r=sum(max(0, -d) for d in delta))


def run():
    manifests = [json.loads(p.read_text()) for p in crypto_manifests()]
    manifest = dict(archives=[a for m in manifests for a in m["archives"]])
    trades, starts, ends = [], [], []
    for symbol in ("BTCUSDT", "ETHUSDT", "SOLUSDT"):
        ts, lo, hi = collect(symbol, manifest)
        trades.extend(ts)
        starts.append(lo)
        ends.append(hi)
    lo, hi = max(starts), min(ends)
    cuts = [lo+(hi-lo)*x//10 for x in range(5, 11)]
    policies = [("M15", "any", 0)] + [(v, g, f) for v in MICRO for g in GATES for f in (.25, .5, .75)]
    windows = []
    for a, b in zip(cuts, cuts[1:]):
        windows.append([t for t in trades if a <= t["time"] < b and t["base"]["time"] < b])
    pooled = [t for window in windows for t in window]
    results = []
    for aligned in (True, False):
        # False means all entries without the M45 filter.
        select = lambda ts: [t for t in ts if t["aligned"]] if aligned else ts
        ts = select(pooled)
        for policy in policies:
            for cost in (10, 20):
                for extra in (0, 2):
                    folds = [metrics(select(w), policy, cost, extra) for w in windows]
                    results.append(dict(m45_filter=aligned, variant=policy[0], gate=policy[1],
                        fraction=policy[2], cost_bps=cost, extra_partial_bps=extra,
                        pooled=metrics(ts, policy, cost, extra),
                        positive_folds=sum(x["net_r"] > 0 for x in folds),
                        better_than_baseline_folds=sum(
                            x["saved_r"] > x["missed_r"]+1e-9 for x in folds),
                        folds=folds))
    diagnostics = []
    for policy in [("M15", "any", 0)] + [(v, "profit_1R", f)
                   for v in ("M1x5", "M5x1") for f in (.5, .75)]:
        for symbol in ("BTCUSDT", "ETHUSDT", "SOLUSDT"):
            ts = [t for t in pooled if t["aligned"] and t["symbol"] == symbol]
            diagnostics.append(dict(symbol=symbol, variant=policy[0], gate=policy[1],
                                    fraction=policy[2], cost_bps=20, extra_partial_bps=2,
                                    **metrics(ts, policy, 20, 2)))
    return dict(scope="exploratory_paired_partial_exit_crypto_spot", promotion=False,
        source_sha256={str(p.relative_to(ROOT)): sha(p) for p in
            (Path(__file__).resolve(), ROOT/"robPhan/scripts/research_m15_micro.py",
             ROOT/"robPhan/scripts/research_concurrency.py", ROOT/"forPhan/scripts/priority_coverage.py",
             ROOT/"forPhan/scripts/pilot_priority_st.py", *crypto_manifests())},
        windows_ms=cuts, assumptions=[
            "BTC/ETH/SOL Binance Spot 1m, hypothetical shorts; M15 ST 10/3 entries",
            "Optional last closed M45 ST 10/3 direction filter",
            "Close 25/50/75% at first qualifying opposing M1/M5 ST 10/3 state",
            "Gate any, >=0.5R or >=1R unrealized price profit at next minute open",
            "Remainder keeps original M15 exit or stop; no breakeven, trailing or reentry",
            "Stop at level or worse gap; no tick data, stop timestamp at minute end",
            "Cost 10/20 bps round trip on full notional plus 0/2 bps on partial leg notional",
            "No minimum lot, minimum commission, swap, variable spread or slippage",
            "Five historical windows; exclude trades whose baseline exit crosses window end",
            "Sequential pooled R drawdown, not portfolio drawdown; prior data inspected",
            "Many policies tested on same history; no untouched holdout or Exness validation"],
        results=results, posthoc_symbol_diagnostics=diagnostics)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    result = run()
    with a.out.open("x") as f:
        json.dump(result, f, indent=2, allow_nan=False)
        f.write("\n")

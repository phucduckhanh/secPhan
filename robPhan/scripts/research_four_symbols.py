#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Four-symbol concurrency and risk scenarios on historical native M45 events."""
import argparse
import hashlib
from itertools import groupby
import json
from pathlib import Path
from research_concurrency import ROOT, native_data, prepare, GROUPS

SYMBOLS = ("OANDA:EURUSD", "BINANCE:ETHUSDT", "BINANCE:BTCUSDT", "OANDA:XAUUSD")


def simulate(events, slots, risk_pct, total_pct, group_pct, cost, leverage):
    cash = peak = 1.0
    positions, marks = {}, {}
    dd = max_risk = max_margin = four_minutes = four_half_minutes = 0.0
    max_positions = opened = closed = blocked = max_same_time = 0
    previous = events[0][0] if events else 0
    meaningful_four = False

    def equity():
        return cash + sum(n*(marks.get(s, t["entry"])-t["entry"])*t["side"]/t["entry"]
                          for (s, _), (n, _, _, t) in positions.items())

    for time, items in groupby(events, key=lambda e: e[0]):
        batch = list(items)
        batch_opened = 0
        if len(positions) == 4:
            four_minutes += (time-previous)/60000
            if meaningful_four:
                four_half_minutes += (time-previous)/60000
        previous = time
        for _, kind, _, s, value, t in batch:
            if kind == 1:
                pos = positions.pop((s, value), None)
                if pos:
                    n, _, _, entry = pos
                    cash += n*(t["exit"]-entry["entry"])*entry["side"]/entry["entry"]
                    closed += 1
        for _, kind, _, s, value, _ in batch:
            if kind == 0:
                marks[s] = value
        for _, kind, _, s, value, t in batch:
            if kind != 2:
                continue
            eq = equity()
            risk = sum(v[1] for v in positions.values())
            group = sum(v[1] for (sym, _), v in positions.items() if GROUPS[sym] == GROUPS[s])
            margin = sum(v[2] for v in positions.values())
            target = eq*risk_pct/100
            available = min(eq*total_pct/100-risk, eq*group_pct/100-group)
            budget = min(target, available)
            if (eq <= 0 or len(positions) >= slots or any(k[0] == s for k in positions)
                    or budget <= eq*1e-8 or eq*.2 <= margin):
                blocked += 1
                continue
            frac = abs(t["entry"]-t["stop"])/t["entry"] + cost/10000
            n = min(budget/frac, (eq*.2-margin)*leverage)
            cash -= n*cost/10000
            marks[s] = t["entry"]
            positions[s, value] = (n, n*frac, n/leverage, t)
            opened += 1
            batch_opened += 1
        max_same_time = max(max_same_time, batch_opened)
        eq = equity()
        peak = max(peak, eq)
        dd = max(dd, (peak-eq)/peak)
        max_positions = max(max_positions, len(positions))
        if eq > 0:
            max_risk = max(max_risk, sum(v[1] for v in positions.values())/eq*100)
            max_margin = max(max_margin, sum(v[2] for v in positions.values())/eq*100)
            meaningful_four = len(positions) == 4 and all(v[1] >= eq*risk_pct/200 for v in positions.values())
        else:
            meaningful_four = False
    return dict(return_pct=(equity()-1)*100, mtm_dd_pct=dd*100, opened=opened,
                closed=closed, blocked=blocked, max_positions=max_positions,
                max_entries_same_timestamp=max_same_time,
                four_positions_minutes=four_minutes, four_half_target_minutes=four_half_minutes,
                max_reserved_risk_pct=max_risk,
                max_assumed_margin_pct=max_margin, open_at_end=len(positions))


def run():
    data, hashes = native_data()
    lo = max(data[s][0][200]["close_time"] for s in SYMBOLS)
    hi = min(data[s][0][-1]["close_time"] for s in SYMBOLS)
    cuts = [lo+(hi-lo)*x//10 for x in range(5, 11)]
    # Equal total risk versus equal risk per trade. Group cap permits two crypto positions.
    configs = [("total_1pct", n, 1/n, 1, .5) for n in (2, 3, 4)]
    configs += [("per_trade_0.5pct", n, .5, n*.5, 1) for n in (2, 3, 4)]
    folds = []
    for start, end in zip(cuts, cuts[1:]):
        events = prepare(data, SYMBOLS, start, end)
        rows = []
        for mode, slots, risk, total, group in configs:
            for cost in (10, 20, 40):
                for leverage in (20, 100):
                    rows.append(dict(mode=mode, slots=slots, risk_pct=risk, total_pct=total,
                        group_pct=group, cost_bps=cost, leverage=leverage,
                        **simulate(events, slots, risk, total, group, cost, leverage)))
        folds.append(dict(start_ms=start, end_ms=end, results=rows))
    summary = []
    continuous = []
    full_events = prepare(data, SYMBOLS, lo, hi)
    for mode, slots, risk, total, group in configs:
        continuous.append(dict(mode=mode, slots=slots, risk_pct=risk, total_pct=total,
                               group_pct=group, cost_bps=20, leverage=100,
                               **simulate(full_events, slots, risk, total, group, 20, 100)))
    for i, first in enumerate(folds[0]["results"]):
        rows = [f["results"][i] for f in folds]
        growth = 1
        for r in rows:
            growth *= 1+r["return_pct"]/100
        summary.append({k: first[k] for k in ("mode", "slots", "risk_pct", "total_pct",
                                               "group_pct", "cost_bps", "leverage")} |
            dict(compounded_pct=(growth-1)*100, worst_fold_dd_pct=max(r["mtm_dd_pct"] for r in rows),
                 positive_folds=sum(r["return_pct"] > 0 for r in rows),
                 opened=sum(r["opened"] for r in rows), blocked=sum(r["blocked"] for r in rows),
                 max_positions=max(r["max_positions"] for r in rows),
                 max_entries_same_timestamp=max(r["max_entries_same_timestamp"] for r in rows),
                 four_positions_minutes=sum(r["four_positions_minutes"] for r in rows),
                 four_half_target_minutes=sum(r["four_half_target_minutes"] for r in rows),
                 max_reserved_risk_pct=max(r["max_reserved_risk_pct"] for r in rows)))
    files = (Path(__file__).resolve(), ROOT/"robPhan/scripts/research_concurrency.py",
             ROOT/"robPhan/scripts/research_portfolio.py", ROOT/"forPhan/scripts/tv_audit_capture.py",
             ROOT/"nghien-cuu-chung/doi-chieu/forphan-secphan-native-events-matrix-20261218.json")
    return dict(scope="exploratory_four_symbol_native_45m", promotion=False, symbols=SYMBOLS,
                continuous_interval_ms=[lo, hi],
                source_sha256={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files},
                native_capture_sha256=hashes, folds=folds, summary=summary, continuous=continuous,
                limitations=["Five adjacent short historical windows, flat at each start",
                    "Signals from historical Pine 45m, not the proposed M15 strategy",
                    "BTC/ETH share crypto group; group risk cap permits both only if budget allows",
                    "Reduce size to available risk and margin; no broker minimum lot modeled",
                    "Continuous run uses the entire common interval after warmup",
                    "Fixed 1:20/1:100 margin and 10/20/40 bps round-trip costs assumed",
                    "No broker lot steps, actual spread, swap or execution; stop and marks at 45m resolution",
                    "Four-position time measured between events, approximate; no tick-level drawdown",
                    "Half-target time requires each position to reserve at least half its target risk",
                    "Previously inspected data and short sample, no untouched holdout"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    result = run()
    with args.out.open("x") as f:
        json.dump(result, f, indent=2, allow_nan=False)
        f.write("\n")

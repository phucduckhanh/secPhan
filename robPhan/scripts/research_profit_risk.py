#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Compare four-symbol turnover, net return and risk under sizing policies."""
import argparse
import hashlib
from itertools import groupby
import json
from pathlib import Path
from research_four_symbols import ROOT, SYMBOLS
from research_concurrency import native_data, prepare, GROUPS


def simulate(events, slots, risk_pct, total_pct, group_pct, cost, leverage):
    cash = peak = 1.0
    positions, marks = {}, {}
    dd = turnover = costs = max_risk = max_margin = 0.0
    buys = sells = closed = blocked = 0

    def equity():
        return cash + sum(n*(marks.get(s, t["entry"])-t["entry"])*t["side"]/t["entry"]
                          for (s, _), (n, _, _, t) in positions.items())

    for _, items in groupby(events, key=lambda e: e[0]):
        batch = list(items)
        for _, kind, _, s, value, t in batch:
            if kind == 1:
                p = positions.pop((s, value), None)
                if p:
                    n, _, _, entry = p
                    cash += n*(t["exit"]-entry["entry"])*entry["side"]/entry["entry"]
                    turnover += n*t["exit"]/entry["entry"]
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
            budget = min(eq*risk_pct/100, eq*total_pct/100-risk, eq*group_pct/100-group)
            frac = abs(t["entry"]-t["stop"])/t["entry"] + cost/10000
            if (eq <= 0 or len(positions) >= slots or any(k[0] == s for k in positions)
                    or budget <= eq*1e-8 or eq*.2 <= margin or frac <= 0):
                blocked += 1
                continue
            n = min(budget/frac, (eq*.2-margin)*leverage)
            fee = n*cost/10000
            cash -= fee
            costs += fee
            turnover += n
            buys += t["side"] == 1
            sells += t["side"] == -1
            marks[s] = t["entry"]
            positions[s, value] = (n, n*frac, n/leverage, t)
        eq = equity()
        peak = max(peak, eq)
        dd = max(dd, (peak-eq)/peak)
        if eq > 0:
            max_risk = max(max_risk, sum(v[1] for v in positions.values())/eq*100)
            max_margin = max(max_margin, sum(v[2] for v in positions.values())/eq*100)
    return dict(return_pct=(equity()-1)*100, mtm_dd_pct=dd*100, buys=buys, sells=sells,
                closed=closed, blocked=blocked, turnover_initial_equity=turnover,
                costs_initial_equity_pct=costs*100, max_reserved_risk_pct=max_risk,
                max_assumed_margin_pct=max_margin, open_at_end=len(positions))


def run():
    data, hashes = native_data()
    lo = max(data[s][0][200]["close_time"] for s in SYMBOLS)
    hi = min(data[s][0][-1]["close_time"] for s in SYMBOLS)
    cuts = [lo+(hi-lo)*x//10 for x in range(5, 11)]
    policies = [dict(mode="fixed_per_trade", slots=n, risk_pct=r, total_pct=n*r,
                     group_pct=2*r) for n in (2, 3, 4) for r in (.25, .5, .75, 1)]
    policies += [dict(mode="fixed_total_1pct", slots=n, risk_pct=1/n, total_pct=1,
                      group_pct=.5) for n in (2, 3, 4)]
    policies += [dict(mode="group_capped_total_1pct", slots=n, risk_pct=r,
                      total_pct=1, group_pct=.5) for n in (2, 3, 4) for r in (.25, .5, .75, 1)]
    folds = []
    for a, b in zip(cuts, cuts[1:]):
        events = prepare(data, SYMBOLS, a, b)
        rows = []
        for p in policies:
            for cost in (10, 20, 40, 80):
                for lev in (20, 100):
                    rows.append(dict(**p, cost_bps=cost, leverage=lev,
                        **simulate(events, p["slots"], p["risk_pct"], p["total_pct"], p["group_pct"], cost, lev)))
        folds.append(dict(start_ms=a, end_ms=b, results=rows))
    summary = []
    for i, first in enumerate(folds[0]["results"]):
        rs = [f["results"][i] for f in folds]
        growth = 1
        for r in rs:
            growth *= 1+r["return_pct"]/100
        summary.append({k: first[k] for k in ("mode", "slots", "risk_pct", "total_pct",
                                               "group_pct", "cost_bps", "leverage")} |
            dict(compounded_pct=(growth-1)*100, worst_fold_dd_pct=max(r["mtm_dd_pct"] for r in rs),
                 positive_folds=sum(r["return_pct"] > 0 for r in rs),
                 buys=sum(r["buys"] for r in rs), sells=sum(r["sells"] for r in rs),
                 turnover_initial_equity=sum(r["turnover_initial_equity"] for r in rs),
                 max_reserved_risk_pct=max(r["max_reserved_risk_pct"] for r in rs)))
    files = (Path(__file__).resolve(), ROOT/"robPhan/scripts/research_four_symbols.py",
             ROOT/"robPhan/scripts/research_concurrency.py", ROOT/"robPhan/scripts/research_portfolio.py",
             ROOT/"forPhan/scripts/tv_audit_capture.py",
             ROOT/"nghien-cuu-chung/doi-chieu/forphan-secphan-native-events-matrix-20261218.json")
    return dict(scope="exploratory_native_45m_risk_grid", promotion=False, symbols=SYMBOLS,
                source_sha256={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files},
                native_capture_sha256=hashes, folds=folds, summary=summary,
                limitations=["Five short chronological windows, reset flat; history previously inspected",
                    "Same historical Pine 45m signals, no increased signal frequency",
                    "Risk caps are scenarios, not recommended limits or guaranteed losses",
                    "Turnover counts entry and closed exit notional / starting equity per window",
                    "Rounding, live spread, swaps, slippage and broker contract sizes omitted",
                    "Costs 10/20/40/80 bps round trip, margin 20% at uniform assumed leverage",
                    "MTM drawdown at 45m marks and event times only",
                    "Multiple policy comparisons on the same history create selection bias"])


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True, type=Path)
    args = p.parse_args()
    r = run()
    with args.out.open("x") as f:
        json.dump(r, f, indent=2, allow_nan=False)
        f.write("\n")

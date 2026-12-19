#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Compare concurrent limits with equal per-trade and equal total risk."""
import argparse
import hashlib
import json
from pathlib import Path
from research_concurrency import (ROOT, native_data, prepare, replay, EA_ORDER,
                                  crypto_manifests, MANIFEST)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run():
    data, hashes = native_data()
    symbols = EA_ORDER
    lo = max(data[s][0][200]["close_time"] for s in symbols)
    hi = min(data[s][0][-1]["close_time"] for s in symbols)
    cuts = [lo+(hi-lo)*x//10 for x in range(5, 11)]
    policies = []
    for slots in (1, 2, 3, 4):
        for risk in (.5, .75, 1):
            policies.append(dict(mode="fixed_per_trade", slots=slots, risk_pct=risk,
                                 total_risk_pct=slots*risk))
        policies.append(dict(mode="fixed_total_1pct", slots=slots, risk_pct=1/slots,
                             total_risk_pct=1))
    folds = []
    for start, end in zip(cuts, cuts[1:]):
        events = prepare(data, symbols, start, end)
        results = []
        for p in policies:
            for cost in (10, 20, 40):
                outcome = replay(events, p["slots"], p["risk_pct"], cost, 100,
                                 group_slots=1, total_risk_pct=p["total_risk_pct"],
                                 group_risk_pct=p["risk_pct"])
                results.append(dict(**p, cost_bps=cost, **outcome))
        folds.append(dict(start_ms=start, end_ms=end, results=results))
    summary = []
    for i, first in enumerate(folds[0]["results"]):
        rows = [f["results"][i] for f in folds]
        growth = 1
        for row in rows:
            growth *= 1+row["return_pct"]/100
        summary.append({k: first[k] for k in
                        ("mode", "slots", "risk_pct", "total_risk_pct", "cost_bps")} |
                       dict(compounded_oos_pct=(growth-1)*100,
                            worst_fold_mtm_dd_pct=max(x["mtm_drawdown_pct"] for x in rows),
                            positive_folds=sum(x["return_pct"] > 0 for x in rows),
                            closed=sum(x["closed"] for x in rows),
                            skipped=sum(x["skipped"] for x in rows)))
    return dict(scope="exploratory_historical_native_12_45m", promotion=False,
                source_sha256={str(p.relative_to(ROOT)): digest(p) for p in
                    (Path(__file__).resolve(), ROOT / "robPhan/scripts/research_concurrency.py",
                     ROOT / "robPhan/scripts/research_portfolio.py",
                     ROOT / "forPhan/scripts/tv_audit_capture.py",
                     ROOT / "nghien-cuu-chung/doi-chieu/forphan-secphan-native-events-matrix-20261218.json")},
                native_capture_sha256=hashes,
                assumptions=["Five adjacent historical test windows, flat at each start",
                             "Previously inspected data; no untouched holdout",
                             "One position per group, fixed EA symbol priority, 20% margin cap",
                             "1:100 assumed, round-trip costs 10/20/40 bps assumed",
                             "Stop or worse opening gap, bar-close marks, no tick-level drawdown",
                             "Risk reserved at entry; EA uses current price to stop",
                             "No broker lot steps, swaps, actual spread or execution",
                             "Policies are exploratory and multiple comparisons introduce selection bias"],
                folds=folds, summary=summary)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    result = run()
    with args.out.open("x") as f:
        json.dump(result, f, indent=2, allow_nan=False)
        f.write("\n")

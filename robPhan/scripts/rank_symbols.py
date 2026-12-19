#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Past-only ranking of historical 45m candidates and portfolio replay."""
import argparse
import hashlib
import json
from pathlib import Path
from research_concurrency import ROOT, native_data, prepare, replay, EA_ORDER


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def stats(trades, lo, hi, bps):
    rs = [(t["exit"]-t["entry"])*t["side"]/abs(t["entry"]-t["stop"])
          - t["entry"]*bps/10000/abs(t["entry"]-t["stop"])
          for t in trades if lo <= t["time"] < hi and t["exit_time"] is not None
          and t["exit_time"] < hi]
    gains, losses = sum(max(0, r) for r in rs), sum(max(0, -r) for r in rs)
    eq = peak = dd = 0.0
    for r in rs:
        eq += r
        peak = max(peak, eq)
        dd = max(dd, peak-eq)
    return dict(trades=len(rs), net_r=eq, expectancy_r=eq/len(rs) if rs else None,
                pf=gains/losses if losses else None, drawdown_r=dd)


def ranking(data, lo, hi, bps=20):
    mid = lo+(hi-lo)*7//10
    result = []
    for s in EA_ORDER:
        trades = data[s][1]
        train, val = stats(trades, lo, mid, bps), stats(trades, mid, hi, bps)
        eligible = train["trades"] >= 3 and val["trades"] >= 2
        score = (val["net_r"]-.25*val["drawdown_r"])/(val["trades"]+5) if eligible else None
        result.append(dict(symbol=s, eligible=eligible, score=score, train=train, validation=val))
    return sorted(result, key=lambda x: (not x["eligible"], -(x["score"] or 0),
                                        EA_ORDER.index(x["symbol"])))


def run():
    data, hashes = native_data()
    lo = max(data[s][0][200]["close_time"] for s in EA_ORDER)
    hi = min(data[s][0][-1]["close_time"] for s in EA_ORDER)
    cuts = [lo+(hi-lo)*x//10 for x in range(5, 11)]
    folds = []
    for start, end in zip(cuts, cuts[1:]):
        ranked = ranking(data, lo, start)
        ordered = [x["symbol"] for x in ranked if x["eligible"]]
        positive = [x["symbol"] for x in ranked if x["eligible"] and x["score"] > 0]
        fallback = ordered + [s for s in EA_ORDER if s not in ordered]
        results = []
        for label, order in (("fixed_all", EA_ORDER), ("rank_all", fallback),
                             ("rank_top4", ordered[:4]), ("rank_top6", ordered[:6]),
                             ("positive_only", positive)):
            events = prepare(data, order, start, end)
            for cost in (10, 20):
                results.append(dict(policy=label, cost_bps=cost,
                    **replay(events, 2, .5, cost, 100, group_slots=1,
                             total_risk_pct=1, group_risk_pct=.5)))
        folds.append(dict(start_ms=start, end_ms=end, ranking=ranked, results=results))
    summary = []
    for i, first in enumerate(folds[0]["results"]):
        rows = [f["results"][i] for f in folds]
        growth = 1
        for row in rows:
            growth *= 1+row["return_pct"]/100
        summary.append(dict(policy=first["policy"], cost_bps=first["cost_bps"],
                            compounded_oos_pct=(growth-1)*100,
                            worst_fold_mtm_dd_pct=max(x["mtm_drawdown_pct"] for x in rows),
                            positive_folds=sum(x["return_pct"] > 0 for x in rows),
                            closed=sum(x["closed"] for x in rows)))
    return dict(scope="exploratory_native_historical_ranking", promotion=False,
                source_sha256={str(p.relative_to(ROOT)): digest(p) for p in
                    (Path(__file__).resolve(), ROOT/"robPhan/scripts/research_concurrency.py",
                     ROOT/"robPhan/scripts/research_portfolio.py",
                     ROOT/"forPhan/scripts/tv_audit_capture.py",
                     ROOT/"forPhan/kiem-thu/fixtures/forPhan-v1.0.1-historical.pine",
                     ROOT/"nghien-cuu-chung/doi-chieu/forphan-secphan-native-events-matrix-20261218.json")},
                native_capture_sha256=hashes,
                rule="Past 70/30 train/validation, min 3/2 closed trades; score=(validation net R - 0.25 * validation drawdown R)/(validation trades+5), 20 bps",
                limitations=["Five adjacent historical test windows, flat at each start",
                             "Rank only uses past closed trades; all policies examined on previously viewed history",
                             "Rank affects simultaneous entries; positions already open are retained",
                             "One position per group, two total, 0.5% risk each, 1% total",
                             "Synthetic stops, bar-close marks, no tick data or actual Exness costs",
                             "Historical Pine signals predate display changes; no broker parity"],
                final_ranking=ranking(data, lo, hi),
                cost_sensitivity={str(bps): ranking(data, lo, hi, bps) for bps in (10, 20, 40)},
                folds=folds, summary=summary)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    result = run()
    with a.out.open("x") as f:
        json.dump(result, f, indent=2, allow_nan=False)
        f.write("\n")

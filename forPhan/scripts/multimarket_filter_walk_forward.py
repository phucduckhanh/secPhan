#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Exploratory paired walk-forward of causal entry filters on captured Pine events."""
import argparse
import json
import math
from pathlib import Path

from native_entry_filter_research import VARIANTS, eligible, features, filtered_rows, score
from tv_audit_capture import align, entry_comparison, read_capture, sha, SOURCES

WARMUP = 250
PURGE = 10


def evaluate_pair(sec_path, for_path, cost):
    sec, candidate = read_capture(sec_path, "sec"), read_capture(for_path, "for")
    a, b = ({r["time"]: r for r in rows} for rows in (sec, candidate))
    times = sorted(a.keys() & b.keys())
    if len(times) < 800:
        raise ValueError("At least 800 common chart bars required")
    sec, candidate = ([rows[t] for t in times] for rows in (a, b))
    align(sec, candidate)
    f = features(candidate)
    streams = {v: filtered_rows(candidate, v, f) for v in VARIANTS}
    n = len(times)
    folds = []
    for cut in (60, 80):
        train_end, val_end, test_end = (n*x//100 for x in (cut-20, cut, cut+20))
        train = {v: score(r, WARMUP, train_end-PURGE, cost) for v, r in streams.items()}
        validation = {v: score(r, train_end, val_end-PURGE, cost) for v, r in streams.items()}
        choices = [v for v in VARIANTS[1:] if eligible(validation[v], validation["native"], train[v])]
        selected = max(choices, key=lambda v: validation[v]["trade"]["expectancy_r"]) if choices else "native"
        oos = {v: score(r, val_end, test_end, cost) for v, r in streams.items()}
        folds.append(dict(train=[WARMUP, train_end-PURGE], validation=[train_end, val_end-PURGE],
                          oos=[val_end, test_end], selected=selected, validation_metrics=validation,
                          oos_metrics=oos, sec_oos=score(sec, val_end, test_end, cost),
                          paired_entries=entry_comparison(sec, candidate, val_end, test_end)))
    return dict(symbol=candidate[0]["symbol"], timeframe=candidate[0]["tf"], common_bars=n,
                first_time=times[0], last_time=times[-1],
                capture_sha256={"sec": sha(sec_path), "for": sha(for_path)}, folds=folds)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--pair", nargs=2, type=Path, action="append", required=True, metavar=("SEC", "FOR"))
    p.add_argument("--cost-bps", type=float, default=10)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    if not math.isfinite(args.cost_bps) or args.cost_bps < 0:
        p.error("Cost must be finite and nonnegative")
    results = [evaluate_pair(s, f, args.cost_bps) for s, f in args.pair]
    keys = [(r["symbol"], r["timeframe"]) for r in results]
    if len(keys) != len(set(keys)):
        p.error("Duplicate symbol/timeframe")
    report = dict(scope="exploratory_counterfactual_walk_forward", promotion=False,
                  source_sha256={k: sha(v) for k, v in SOURCES.items()},
                  script_sha256=sha(Path(__file__)),
                  dependency_sha256={name: sha(Path(__file__).with_name(name)) for name in
                                     ("native_entry_filter_research.py", "tv_audit_capture.py",
                                      "measure_priority_moves.py")},
                  cost_bps_assumed_round_trip=args.cost_bps,
                  rules={"adx14": "ADX14 >= 20 and DI direction agrees",
                         "efficiency10": "signed 10-bar close efficiency >= 0.30",
                         "both": "both filters pass"},
                  selection="Validation expectancy above native, drawdown <= 1.10x, precision/recall drop <= 0.05; minimum train 10 and validation 5 trades; else native",
                  limits=["Previously inspected captures, not an untouched holdout",
                          "Accepted entries retain original exits; full Pine state is not replayed",
                          "Native Lab parity was verified only on BTCUSDT 45m",
                          "OOS windows are disjoint, positions crossing boundaries are excluded",
                          "Costs are assumed; no broker spread, slippage or funding verification"],
                  results=results)
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print("Saved", len(results), "paired research markets")


if __name__ == "__main__":
    main()

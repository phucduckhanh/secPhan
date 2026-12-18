#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Register a new cutoff after the settings-overlap review, then evaluate future captures."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

import native_holdout_gate as gate
from native_entry_filter_research import score
from native_settings_fast_probe import verify
from tv_audit_capture import SOURCES, sha

ROOT = Path(__file__).resolve().parents[2]
RECEIPTS = ROOT / "nghien-cuu-chung/doi-chieu/forphan-settings-overlap-20261218.json"
PREVIOUS = ROOT / "forPhan/kiem-thu/native-expanded-plan-20261218.json"


def registration(cutoff):
    previous = json.loads(PREVIOUS.read_text())
    receipts = json.loads(RECEIPTS.read_text())
    sources = {tag: sha(path) for tag, path in SOURCES.items()}
    if receipts["source_sha256"] != sources or previous["pine_sha256"] != sources:
        raise ValueError("Stale Pine sources")
    markets = {(m["symbol"], m["timeframe"]): m["last_inspected_time"] for m in previous["markets"]}
    for r in receipts["results"]:
        key = r["symbol"], r["timeframe"]
        if key not in markets:
            raise ValueError("Unregistered market")
        markets[key] = max(markets[key], r["capture_window"]["last_time"])
    if not markets or cutoff <= max(markets.values()) or cutoff <= previous["cutoff_ms"]:
        raise ValueError("Cutoff must follow all inspected data")
    scripts = ("native_review_current.py", "native_holdout_gate.py", "native_entry_filter_research.py",
               "native_settings_fast_probe.py", "native_settings_probe.py", "tv_audit_capture.py",
               "measure_priority_moves.py")
    return dict(scope="future_native_review_v2", cutoff_ms=cutoff, pine_sha256=sources,
                previous_plan_sha256=sha(PREVIOUS), settings_review_sha256=sha(RECEIPTS),
                scripts_sha256={n: sha(Path(__file__).with_name(n)) for n in scripts},
                markets=[dict(symbol=s, timeframe=t, last_inspected_time=v)
                         for (s, t), v in sorted(markets.items())],
                criteria=previous["criteria"], release_eligible=False)


def evaluate(plan, pairs, symbol, timeframe):
    if plan != registration(plan["cutoff_ms"]):
        raise ValueError("Registration changed")
    market = next((m for m in plan["markets"] if (m["symbol"], m["timeframe"]) == (symbol, timeframe)), None)
    if not market or not pairs:
        raise ValueError("Registered market and paired captures required")
    receipts = [dict(sec=verify(s, "sec"), **{"for": verify(f, "for")}) for s, f in pairs]
    sec, candidate = gate.merge_pairs(pairs, market, plan["cutoff_ms"])
    n = len(sec)
    result = dict(scope="future_native_review_only", symbol=symbol, timeframe=timeframe,
                  bars=n, settings_receipts=receipts, eligible_for_review=False, release_eligible=False)
    if n < 33:
        return dict(result, blocked_by=["insufficient_post_cutoff_bars"])
    folds = []
    for i in range(gate.FOLDS):
        lo, hi = n*i//gate.FOLDS, n*(i+1)//gate.FOLDS
        folds.append(dict(start=sec[lo]["time"], end=sec[hi-1]["time"],
                          sec=score(sec, lo, hi, gate.COST_BPS),
                          **{"for": score(candidate, lo, hi, gate.COST_BPS)}))
    a, b = score(sec, 0, n, gate.COST_BPS), score(candidate, 0, n, gate.COST_BPS)
    reasons = gate.decision(a, b, folds)
    return dict(result, first_time=sec[0]["time"], last_time=sec[-1]["time"],
                sec=a, **{"for": b}, folds=folds, blocked_by=reasons, eligible_for_review=not reasons)


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("register").add_argument("--out", type=Path, required=True)
    run = sub.add_parser("evaluate")
    run.add_argument("--plan", type=Path, required=True)
    run.add_argument("--symbol", required=True)
    run.add_argument("--timeframe", required=True)
    run.add_argument("--pair", nargs=2, type=Path, action="append", required=True)
    run.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    if args.command == "register":
        result = registration(int(datetime.now(timezone.utc).timestamp()*1000))
    else:
        result = evaluate(json.loads(args.plan.read_text()), args.pair, args.symbol, args.timeframe)
        result.update(plan_sha256=sha(args.plan),
                      capture_sha256=[dict(sec=sha(s), **{"for": sha(f)}) for s, f in args.pair])
    with args.out.open("x") as f:
        f.write(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Register inspected chart contexts before reviewing future native captures."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

import native_holdout_gate as gate
from native_entry_filter_research import score
from native_settings_probe import verify
from tv_audit_capture import SOURCES, sha

ROOT = Path(__file__).resolve().parents[2]
SHARED = ROOT / "nghien-cuu-chung"


def registration(cutoff):
    sources = {tag: sha(path) for tag, path in SOURCES.items()}
    index = json.loads((SHARED / "index.json").read_text())
    entries = {r["file"]: r["sha256"] for r in index["reports"]}
    markets = {}
    for path in sorted((SHARED / "doi-chieu").glob("tv-pine-expanded-*.json")):
        data = json.loads(path.read_text())
        if data["source_sha256"] != sources:
            continue
        if entries.get(path.name) != sha(path):
            raise ValueError("Unregistered or modified evidence: " + path.name)
        key = data["symbol"], data["timeframe"]
        if key in markets or data["last_time"] >= cutoff:
            raise ValueError("Duplicate market or cutoff precedes inspected bars")
        markets[key] = dict(symbol=key[0], timeframe=key[1],
                            last_inspected_time=data["last_time"], report_sha256=sha(path))
    if not markets:
        raise ValueError("No current expanded evidence")
    scripts = ("native_expanded_holdout.py", "native_holdout_gate.py",
               "native_entry_filter_research.py", "native_settings_probe.py",
               "tv_audit_capture.py", "measure_priority_moves.py")
    return dict(scope="future_native_review_expanded", cutoff_ms=cutoff,
                pine_sha256=sources, scripts_sha256={n: sha(Path(__file__).with_name(n)) for n in scripts},
                markets=[markets[key] for key in sorted(markets)],
                criteria=dict(min_closed_trades_each=gate.MIN_TRADES, folds=gate.FOLDS,
                              max_drawdown_ratio=gate.MAX_DD_RATIO, max_signal_drop=gate.MAX_SIGNAL_DROP,
                              cost_bps_round_trip=gate.COST_BPS), release_eligible=False)


def evaluate(plan, pairs, symbol, timeframe):
    if plan != registration(plan["cutoff_ms"]):
        raise ValueError("Registration or evidence changed")
    market = next((m for m in plan["markets"] if (m["symbol"], m["timeframe"]) == (symbol, timeframe)), None)
    if market is None or not pairs:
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
        plan = registration(int(datetime.now(timezone.utc).timestamp()*1000))
        with args.out.open("x") as f:
            f.write(json.dumps(plan, ensure_ascii=False, indent=2) + "\n")
    else:
        result = evaluate(json.loads(args.plan.read_text()), args.pair, args.symbol, args.timeframe)
        result["plan_sha256"] = sha(args.plan)
        result["capture_sha256"] = [dict(sec=sha(s), **{"for": sha(f)}) for s, f in args.pair]
        with args.out.open("x") as f:
            f.write(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

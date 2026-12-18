#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Pre-register the current production stream and review future paired Pine captures."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

from tv_audit_capture import SOURCES, align, read_capture, sha
from native_entry_filter_research import score

ROOT = Path(__file__).resolve().parents[2]
REFERENCE = ROOT / "nghien-cuu-chung/doi-chieu/forphan-multimarket-filter-wf-20261218.json"
MIN_TRADES = 30
FOLDS = 3
MAX_DD_RATIO = 1.10
MAX_SIGNAL_DROP = .05
COST_BPS = 10


def fingerprints():
    scripts = ("native_holdout_gate.py", "native_entry_filter_research.py",
               "tv_audit_capture.py", "measure_priority_moves.py")
    return dict(pine={k: sha(p) for k, p in SOURCES.items()},
                scripts={n: sha(Path(__file__).with_name(n)) for n in scripts})


def make_plan(reference, cutoff_ms):
    data = json.loads(reference.read_text())
    hashes = fingerprints()
    if data["source_sha256"] != hashes["pine"]:
        raise ValueError("Reference Pine sources are stale")
    markets = []
    for r in data["results"]:
        if r["last_time"] >= cutoff_ms:
            raise ValueError("Cutoff must follow all inspected bars")
        markets.append(dict(symbol=r["symbol"], timeframe=r["timeframe"],
                            last_inspected_time=r["last_time"]))
    if not markets or len({(r["symbol"], r["timeframe"]) for r in markets}) != len(markets):
        raise ValueError("Invalid reference markets")
    return dict(scope="production_vs_sec_future_native_review", cutoff_ms=cutoff_ms,
                reference_sha256=sha(reference), fingerprints=hashes, markets=markets,
                criteria=dict(min_closed_trades_each=MIN_TRADES, folds=FOLDS,
                              max_drawdown_ratio=MAX_DD_RATIO, max_signal_drop=MAX_SIGNAL_DROP,
                              cost_bps_round_trip=COST_BPS),
                release_eligible=False)


def merge_pairs(pairs, market, cutoff):
    merged = [{}, {}]
    for sec_path, for_path in pairs:
        sec, candidate = read_capture(sec_path, "sec"), read_capture(for_path, "for")
        if (sec[0]["symbol"], sec[0]["tf"]) != (market["symbol"], market["timeframe"]):
            raise ValueError("Wrong market")
        a, b = ({r["time"]: r for r in rows if r["time"] > cutoff} for rows in (sec, candidate))
        if a.keys() != b.keys():
            raise ValueError("Unmatched post-cutoff bars")
        if a:
            times = sorted(a)
            align([a[t] for t in times], [b[t] for t in times])
        for store, rows in zip(merged, (a, b)):
            for t, row in rows.items():
                if t in store and store[t] != row:
                    raise ValueError("Conflicting overlapping captures")
                store[t] = row
    times = sorted(merged[0])
    return tuple([store[t] for t in times] for store in merged)


def decision(sec, candidate, folds):
    reasons = []
    st, ct = sec["trade"], candidate["trade"]
    if min(st["trades"], ct["trades"]) < MIN_TRADES:
        reasons.append("insufficient_closed_trades")
    if len(folds) != FOLDS or any(min(f["sec"]["trade"]["trades"],
                                     f["for"]["trade"]["trades"]) < 1 for f in folds):
        reasons.append("insufficient_folds")
    if st["expectancy_r"] is None or ct["expectancy_r"] is None or ct["expectancy_r"] <= st["expectancy_r"]:
        reasons.append("expectancy_not_above_sec")
    if ct["drawdown_r"] > MAX_DD_RATIO * st["drawdown_r"]:
        reasons.append("drawdown_above_limit")
    for key in ("precision", "recall"):
        a, b = sec["signals"][key], candidate["signals"][key]
        if a is None or b is None or b < a - MAX_SIGNAL_DROP:
            reasons.append(key + "_below_limit_or_unavailable")
    return reasons


def evaluate(plan, pairs, symbol, timeframe):
    if plan != make_plan(REFERENCE, plan["cutoff_ms"]):
        raise ValueError("Registration, reference, sources or criteria changed")
    market = next((m for m in plan["markets"] if (m["symbol"], m["timeframe"]) == (symbol, timeframe)), None)
    if market is None:
        raise ValueError("Market not registered")
    sec, candidate = merge_pairs(pairs, market, plan["cutoff_ms"])
    n = len(sec)
    result = dict(scope="future_native_review_only", symbol=symbol, timeframe=timeframe,
                  bars=n, eligible_for_review=False, release_eligible=False,
                  capture_sha256=[dict(sec=sha(s), **{"for": sha(f)}) for s, f in pairs])
    if n < 33:
        return dict(result, blocked_by=["insufficient_post_cutoff_bars"])
    folds = []
    for i in range(FOLDS):
        lo, hi = n*i//FOLDS, n*(i+1)//FOLDS
        folds.append(dict(start=sec[lo]["time"], end=sec[hi-1]["time"],
                          sec=score(sec, lo, hi, COST_BPS), **{"for": score(candidate, lo, hi, COST_BPS)}))
    a, b = score(sec, 0, n, COST_BPS), score(candidate, 0, n, COST_BPS)
    reasons = decision(a, b, folds)
    return dict(result, first_time=sec[0]["time"], last_time=sec[-1]["time"],
                sec=a, **{"for": b}, folds=folds, blocked_by=reasons, eligible_for_review=not reasons)


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="command", required=True)
    freeze = sub.add_parser("register")
    freeze.add_argument("--out", type=Path, required=True)
    test = sub.add_parser("evaluate")
    test.add_argument("--plan", type=Path, required=True)
    test.add_argument("--symbol", required=True)
    test.add_argument("--timeframe", required=True)
    test.add_argument("--pair", nargs=2, type=Path, action="append", required=True)
    test.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    if args.command == "register":
        cutoff = int(datetime.now(timezone.utc).timestamp()*1000)
        plan = make_plan(REFERENCE, cutoff)
        # Never overwrite an existing registration.
        with args.out.open("x") as f:
            f.write(json.dumps(plan, ensure_ascii=False, indent=2) + "\n")
    else:
        plan = json.loads(args.plan.read_text())
        result = evaluate(plan, args.pair, args.symbol, args.timeframe)
        result["plan_sha256"] = sha(args.plan)
        args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

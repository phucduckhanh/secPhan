#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Register all inspected contexts and review only subsequent paired native logs."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

import native_holdout_gate as gate
from native_entry_filter_research import score
from native_settings_fast_probe import verify
from tv_audit_capture import SOURCES, sha

ROOT = Path(__file__).resolve().parents[2]
SHARED = ROOT / "nghien-cuu-chung"
PREVIOUS = ROOT / "forPhan/kiem-thu/native-current-plan-20261218.json"
OVERLAP = SHARED / "doi-chieu/forphan-settings-overlap-20261218.json"
# Historical reports remain bound to the source actually captured.
HISTORICAL_FOR = ROOT / "forPhan/kiem-thu/fixtures/forPhan-v1.0.1-historical.pine"
HISTORICAL_FOR_SHA = "a962fd7dfcc2dfa1a4f2fb49719f7176e11699a103a8ec37f759bdb30096ee2a"


def registration(cutoff):
    matrix = json.loads((SHARED / "ma-tran-nghien-cuu.json").read_text())
    index = json.loads((SHARED / "index.json").read_text())
    entries = {r["file"]: r["sha256"] for r in index["reports"]}
    sources = {tag: sha(path) for tag, path in SOURCES.items()}
    historical = dict(sources)
    if matrix["pine_sha256"] != sources:
        if sha(HISTORICAL_FOR) != HISTORICAL_FOR_SHA:
            raise ValueError("Historical source changed")
        historical["for"] = HISTORICAL_FOR_SHA
    if matrix["pine_sha256"] != historical:
        raise ValueError("Stale matrix")
    overlap = json.loads(OVERLAP.read_text())
    if overlap["source_sha256"] != historical or entries.get(OVERLAP.name) != sha(OVERLAP):
        raise ValueError("Stale settings review")
    extra = {(r["symbol"], r["timeframe"]): r["capture_window"]["last_time"] for r in overlap["results"]}
    markets = []
    for row in matrix["rows"]:
        name = row["native_pair_report"]
        if not name or not row["native_settings_receipt"] or Path(name).name != name:
            raise ValueError("Incomplete native coverage")
        path = SHARED / "doi-chieu" / name
        report = json.loads(path.read_text())
        tf = {"D": "1D", "W": "1W"}.get(row["frame"], row["frame"])
        key = row["feed"], tf
        if (entries.get(name) != sha(path) or report["source_sha256"] != historical
                or (report["symbol"], report["timeframe"]) != key):
            raise ValueError("Invalid paired report")
        edges = report.get("alignment", {}).get("capture_edges", {})
        last = max([report["last_time"], extra.get(key, 0)] + [e["last_time"] for e in edges.values()])
        markets.append(dict(symbol=key[0], timeframe=key[1], last_inspected_time=last,
                            report=name, report_sha256=sha(path)))
    if len(markets) != 96 or len({(m["symbol"], m["timeframe"]) for m in markets}) != 96:
        raise ValueError("Expected 96 distinct contexts")
    previous = json.loads(PREVIOUS.read_text())
    if historical != sources:
        prior = json.loads((ROOT / "forPhan/kiem-thu/native-all-plan-20261218.json").read_text())
        if cutoff <= prior["cutoff_ms"]:
            raise ValueError("New source requires a new cutoff")
    if cutoff <= max(m["last_inspected_time"] for m in markets) or cutoff <= previous["cutoff_ms"]:
        raise ValueError("Cutoff must follow all inspected data")
    scripts = ("native_review_all.py", "native_holdout_gate.py", "native_entry_filter_research.py",
               "native_settings_fast_probe.py", "native_settings_probe.py", "tv_audit_capture.py",
               "measure_priority_moves.py")
    return dict(scope="future_native_review_all", cutoff_ms=cutoff, pine_sha256=sources,
                previous_plan_sha256=sha(PREVIOUS), settings_review_sha256=sha(OVERLAP),
                scripts_sha256={n: sha(Path(__file__).with_name(n)) for n in scripts},
                markets=sorted(markets, key=lambda m: (m["symbol"], m["timeframe"])),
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

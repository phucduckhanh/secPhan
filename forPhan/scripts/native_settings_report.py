#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Summarize paired TradingView logs with default-input receipts. Research only."""
import argparse
import hashlib
import json
from pathlib import Path

from native_settings_probe import generate, verify
from native_holdout_gate import evaluate
from tv_audit_capture import SOURCES, analyze, read_capture, sha


def coverage_status(plan, results):
    """A partial set can support research, but cannot pass the registered scope."""
    required = {(m["symbol"], m["timeframe"]) for m in plan["markets"]}
    found = {(r["symbol"], r["timeframe"]): r["future_holdout"] for r in results}
    if len(found) != len(results) or not set(found).issubset(required) or not required:
        raise ValueError("Invalid registered market coverage")
    missing = sorted(required - set(found))
    blocked = sorted(k for k, v in found.items() if v.get("eligible_for_review") is not True)
    return dict(registered_markets=len(required), captured_markets=len(found),
                missing_markets=[list(k) for k in missing],
                blocked_markets=[list(k) for k in blocked],
                eligible_for_review=not missing and not blocked,
                release_eligible=False)


def build(plan_path, pairs, captured_at):
    plan = json.loads(plan_path.read_text())
    groups = {}
    for sec_path, for_path in pairs:
        receipts = dict(sec=verify(sec_path, "sec"), **{"for": verify(for_path, "for")})
        sec, candidate = read_capture(sec_path, "sec"), read_capture(for_path, "for")
        symbol, tf = sec[0]["symbol"], sec[0]["tf"]
        # Validate complete OHLC alignment, including bars before the cutoff.
        comparison = analyze(sec, candidate, plan["criteria"]["cost_bps_round_trip"])
        groups.setdefault((symbol, tf), []).append(
            (sec_path, for_path, receipts, comparison, sec[-1]["time"]))
    results = []
    for (symbol, tf), captures in sorted(groups.items()):
        latest = max(captures, key=lambda c: c[4])
        holdout = evaluate(plan, [(c[0], c[1]) for c in captures], symbol, tf)
        row = dict(symbol=symbol, timeframe=tf, settings_receipts=latest[2],
                   historical_comparison=latest[3], future_holdout=holdout,
                   capture_count=len(captures))
        if len(captures) > 1:
            row["additional_capture_receipts"] = [c[2] for c in captures if c is not latest]
        results.append(row)
    return dict(scope="research_only_native_default_input_receipts",
                captured_at=captured_at, plan_sha256=sha(plan_path),
                source_sha256={tag: sha(path) for tag, path in SOURCES.items()},
                generated_probe_sha256={tag: hashlib.sha256(generate(tag)[0].encode()).hexdigest()
                                        for tag in SOURCES},
                limitations=["TradingView compiled temporary probes; production UI and alert delivery require separate checks",
                             "Log receipts attest to default inputs; raw logs are retained locally, subject to provider terms",
                             "Historical comparisons are fixed-setting research, not untouched walk-forward evidence",
                             "No default promotion or release approval is implied"],
                coverage=coverage_status(plan, results), results=results)


def archive_capture(path, tag, directory):
    """Retain a verified local capture without overwriting an existing file."""
    receipt = verify(path, tag)
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != receipt["capture_sha256"]:
        raise ValueError("Capture changed during verification")
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / f"{tag}-{digest}.csv"
    try:
        with target.open("xb") as handle:
            handle.write(data)
    except FileExistsError:
        if sha(target) != digest:
            raise ValueError("Existing archive has incorrect hash")
    return target


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--plan", type=Path, required=True)
    p.add_argument("--pair", nargs=2, type=Path, action="append", required=True)
    p.add_argument("--captured-at", required=True, help="ISO 8601 capture time with timezone")
    p.add_argument("--archive-dir", type=Path, help="Optional local directory for verified raw logs")
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    report = build(args.plan, args.pair, args.captured_at)
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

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


def build(plan_path, pairs, captured_at):
    plan = json.loads(plan_path.read_text())
    results = []
    seen = set()
    for sec_path, for_path in pairs:
        receipts = dict(sec=verify(sec_path, "sec"), **{"for": verify(for_path, "for")})
        sec, candidate = read_capture(sec_path, "sec"), read_capture(for_path, "for")
        symbol, tf = sec[0]["symbol"], sec[0]["tf"]
        if (symbol, tf) in seen:
            raise ValueError("Duplicate market")
        seen.add((symbol, tf))
        comparison = analyze(sec, candidate, plan["criteria"]["cost_bps_round_trip"])
        holdout = evaluate(plan, [(sec_path, for_path)], symbol, tf)
        results.append(dict(symbol=symbol, timeframe=tf, settings_receipts=receipts,
                            historical_comparison=comparison, future_holdout=holdout))
    return dict(scope="research_only_native_default_input_receipts",
                captured_at=captured_at, plan_sha256=sha(plan_path),
                source_sha256={tag: sha(path) for tag, path in SOURCES.items()},
                generated_probe_sha256={tag: hashlib.sha256(generate(tag)[0].encode()).hexdigest()
                                        for tag in SOURCES},
                limitations=["TradingView compiled temporary probes; production UI and alert delivery require separate checks",
                             "Log receipts attest to default inputs; raw logs are retained locally, subject to provider terms",
                             "Historical comparisons are fixed-setting research, not untouched walk-forward evidence",
                             "No default promotion or release approval is implied"],
                results=results)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--plan", type=Path, required=True)
    p.add_argument("--pair", nargs=2, type=Path, action="append", required=True)
    p.add_argument("--captured-at", required=True, help="ISO 8601 capture time with timezone")
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    report = build(args.plan, args.pair, args.captured_at)
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

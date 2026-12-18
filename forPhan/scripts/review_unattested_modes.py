#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Review historical advisory logs without claiming settings attestation."""
import argparse
import json
from pathlib import Path

import native_mode_walk_forward as walk
from tv_audit_capture import MODES, SOURCES, analyze_modes, sha


def review(paths, symbol, timeframe):
    fixed = analyze_modes(paths)
    if (fixed["symbol"], fixed["timeframe"], fixed["source_sha256"]) != (
            symbol, timeframe, sha(SOURCES["for"])):
        raise ValueError("Unexpected chart or source")
    sequential = walk.evaluate(paths, 10)
    return dict(scope="historical_native_advisory_unattested_settings",
                symbol=symbol, timeframe=timeframe, source_sha256=fixed["source_sha256"],
                script_sha256=sha(Path(__file__)), log_sha256={m: sha(p) for m, p in paths.items()},
                first_time=fixed["first_time"], last_time=fixed["last_time"], bars=fixed["bars"],
                settings_verified=False, release_eligible=False,
                confirmed_trade_streams_identical=fixed["confirmed_trade_streams_identical"],
                fixed_modes=fixed["results"], walk_forward=sequential["folds"],
                selection_rule=sequential["selection_rule"],
                limitations=["Historical logs lack verified input receipts",
                    "Source hash is recorded in the logs but settings cannot be independently verified",
                    "Advisories do not change confirmed trades",
                    "Ten-bar strong-move labels are retrospective and cost is assumed",
                    "No fresh out-of-sample evidence or alert delivery verification"])


def main():
    p = argparse.ArgumentParser()
    for mode in MODES:
        p.add_argument("--" + mode, type=Path, required=True)
    p.add_argument("--symbol", required=True)
    p.add_argument("--timeframe", required=True)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    result = review({m: getattr(args, m) for m in MODES}, args.symbol, args.timeframe)
    with args.out.open("x") as f:
        f.write(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print("Reviewed historical modes; settings remain unverified")


if __name__ == "__main__":
    main()

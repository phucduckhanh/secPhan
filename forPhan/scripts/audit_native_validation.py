#!/usr/bin/env python3
"""Align native Pine captures and evaluate paired signals and advisory modes."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from native_mode_walk_forward import evaluate
from tv_audit_capture import MODES, align, analyze, read_advisory, read_capture, sha, SOURCES


def write_subset(path, original, times):
    """Keep original messages for exactly the common chart timestamps."""
    with original.open(newline="", encoding="utf-8-sig") as src, path.open("w") as dst:
        for row in csv.reader(src):
            for message in row:
                parts = message.split("|")
                if parts[0] == "FPAUDIT1" and len(parts) == 17:
                    stamp = int(parts[5])
                elif parts[0] == "FPAADV1" and len(parts) == 6:
                    stamp = int(parts[3])
                else:
                    continue
                if stamp in times:
                    dst.write(message + "\n")


def run(paths, cost_bps):
    if set(paths) != {"sec", *MODES}:
        raise ValueError("sec and all three forPhan modes required")
    rows = {k: read_capture(p, "sec" if k == "sec" else "for") for k, p in paths.items()}
    for mode in MODES:
        read_advisory(paths[mode], mode, rows[mode])
    by_time = {k: {r["time"]: r for r in v} for k, v in rows.items()}
    common = set.intersection(*(set(v) for v in by_time.values()))
    if len(common) < 250:
        raise ValueError("Insufficient common chart bars")
    times = sorted(common)
    for mode in MODES:
        align([by_time["sec"][t] for t in times], [by_time[mode][t] for t in times])
    with TemporaryDirectory() as d:
        subsets = {}
        for key, path in paths.items():
            target = Path(d) / (key + ".csv")
            write_subset(target, path, common)
            subsets[key] = target
        sec = read_capture(subsets["sec"], "sec")
        candidate = read_capture(subsets["balanced"], "for")
        paired = analyze(sec, candidate, cost_bps)
        modes = evaluate({m: subsets[m] for m in MODES}, cost_bps)
    return dict(scope="research_only_native_paired_and_advisory_walk_forward",
                source_sha256={k: sha(p) for k, p in SOURCES.items()},
                capture_sha256={k: hashlib.sha256(p.read_bytes()).hexdigest() for k, p in paths.items()},
                input_bars={k: len(v) for k, v in rows.items()},
                common_bars=len(times), first_time=times[0], last_time=times[-1],
                comparison=paired, advisory_walk_forward=modes, promotion=False,
                limits=["Chart history was inspected during research; no untouched final holdout",
                        "Costs are assumed, not broker-verified",
                        "Mode selection changes advisory alerts only, confirmed trades stay fixed",
                        "Only the captured feed, symbol, timeframe and settings are covered"])


def main():
    p = argparse.ArgumentParser()
    for key in ("sec", *MODES):
        p.add_argument("--" + key, required=True, type=Path)
    p.add_argument("--cost-bps", type=float, default=10)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    import math
    if not math.isfinite(args.cost_bps) or args.cost_bps < 0:
        p.error("cost must be finite and nonnegative")
    report = run({k: getattr(args, k) for k in ("sec", *MODES)}, args.cost_bps)
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

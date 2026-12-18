#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Compare native Pine captures after strict timestamp and OHLC alignment."""
import argparse
import hashlib
import json
from pathlib import Path

from tv_audit_capture import align, analyze, read_capture, read_advisory, sha, SOURCES


def run(sec_path, for_path, cost_bps):
    sec = read_capture(sec_path, "sec")
    candidate = read_capture(for_path, "for")
    read_advisory(for_path, "balanced", candidate)
    a, b = ({r["time"]: r for r in rows} for rows in (sec, candidate))
    times = sorted(a.keys() & b.keys())
    if len(times) < 250:
        raise ValueError("At least 250 common chart bars required")
    sec_common, for_common = ([rows[t] for t in times] for rows in (a, b))
    align(sec_common, for_common)
    return dict(scope="research_only_native_paired_fixed_settings",
                source_sha256={k: sha(p) for k, p in SOURCES.items()},
                capture_sha256={k: hashlib.sha256(p.read_bytes()).hexdigest()
                                for k, p in (("sec", sec_path), ("for", for_path))},
                input_bars=dict(sec=len(sec), forphan=len(candidate)), common_bars=len(times),
                comparison=analyze(sec_common, for_common, cost_bps), promotion=False,
                limits=["Pine probes remove the independent guide table and add log output",
                        "forPhan advisory switches enabled in the probe, confirmed signals unchanged by those switches",
                        "Fixed settings, historical chart inspected during research",
                        "Costs assumed, no broker execution or alert delivery verified",
                        "OOS windows start flat and exclude crossing trades",
                        "This report does not establish untouched OOS or release eligibility"])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--sec", type=Path, required=True)
    p.add_argument("--forphan", type=Path, required=True)
    p.add_argument("--cost-bps", type=float, default=10)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    report = run(args.sec, args.forphan, args.cost_bps)
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

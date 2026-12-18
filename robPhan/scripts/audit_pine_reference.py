#!/usr/bin/env python3
"""Compare offline Supertrend flips with source-hashed secPhan Pine events."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "robPhan/nghien-cuu"), str(ROOT / "forPhan/scripts")]
from reference import directions
from tv_audit_capture import read_capture, sha, SOURCES
from tv_signal_audit import compare


def audit(path, feed, timeframe, length, factor, side):
    rows = read_capture(path, "sec")
    if any(r["symbol"] != feed or r["tf"] != timeframe for r in rows):
        raise ValueError("Feed or timeframe mismatch")
    if side not in ("both", "buy"):
        raise ValueError("Invalid side")
    bars = [(r["time"], r["o"], r["h"], r["l"], r["c"]) for r in rows]
    st = directions(bars, length, factor)
    baseline, candidate = [], []
    for i in range(200, len(rows)):
        r = rows[i]
        if r["code"] & 1:
            baseline.append(dict(bar=i, direction=1, time=r["event_time"]))
        if r["code"] & 2 and side == "both":
            baseline.append(dict(bar=i, direction=-1, time=r["event_time"]))
        if st[i] and st[i-1] and st[i][0] != st[i-1][0]:
            direction = st[i][0]
            if direction == 1 or side == "both":
                candidate.append(dict(bar=i, direction=direction, time=r["close_time"]))
    exact = compare(baseline, candidate, 0)
    near = compare(baseline, candidate, 1)
    delays = [p["lag_bars"] for p in near["pairs"]]
    return dict(feed=feed, timeframe=timeframe, length=length, factor=factor, side=side,
                bars=len(rows), warmup=200, source_sha256=sha(SOURCES["sec"]),
                log_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                exact=dict(sec=len(baseline), reference=len(candidate), matched=exact["matched"],
                           sec_only=len(exact["sec_unmatched"]), reference_only=len(exact["for_unmatched"])),
                within_one_bar=dict(matched=near["matched"],
                                    mean_lag_bars=sum(delays)/len(delays) if delays else None),
                status="diagnostic_only")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("log", type=Path)
    p.add_argument("--feed", required=True)
    p.add_argument("--timeframe", required=True)
    p.add_argument("--length", type=int, required=True)
    p.add_argument("--factor", type=float, required=True)
    p.add_argument("--side", choices=("both", "buy"), required=True)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    result = audit(a.log, a.feed, a.timeframe, a.length, a.factor, a.side)
    a.out.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

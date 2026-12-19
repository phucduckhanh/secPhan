#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Review a matched local TradingView pilot without granting release approval."""
import argparse
import json
import math
from pathlib import Path

import native_mode_verified as modes
import native_settings_fast_probe as settings
from native_entry_filter_research import score
from tv_audit_capture import SOURCES, align, read_capture, sha


def review(directory, plan, cost):
    if not math.isfinite(cost) or cost < 0:
        raise ValueError("Negative cost")
    cutoff = json.loads(plan.read_text())["cutoff_ms"]
    paths = {tag: directory / ("current-" + tag + ".csv") for tag in ("sec", "for", *modes.MODES)}
    receipts = {tag: settings.verify(paths[tag], tag) for tag in ("sec", "for")}
    sec, candidate = (read_capture(paths[tag], tag) for tag in ("sec", "for"))
    streams = [sec, candidate]
    for tag in modes.MODES:
        rows, _, receipts[tag] = modes.capture(paths[tag], tag)
        streams.append(rows)
    times = sorted(set.intersection(*({r["time"] for r in rows} for rows in streams)))
    if len(times) < 250:
        raise ValueError("Insufficient common bars")
    windows = []
    for rows in streams:
        index = {r["time"]: i for i, r in enumerate(rows)}
        if not times:
            raise ValueError("No common bars")
        window = rows[index[times[0]]:index[times[-1]]+1]
        if [r["time"] for r in window] != times:
            raise ValueError("Internal gap in common window")
        windows.append(window)
    sec, candidate = windows[:2]
    align(sec, candidate)
    for rows in windows[2:]:
        align(candidate, rows)
        if any(any(a[k] != b[k] for k in ("code", "entry", "stop", "exit", "event_time"))
               for a, b in zip(candidate, rows)):
            raise ValueError("Mode changes confirmed trade stream")
    n = len(sec)
    bounds = [(200, n)] + [(n*i//10, n*(i+1)//10) for i in (7, 8, 9)]
    return dict(scope="historical_native_pilot_only", promotion=False,
                symbol=sec[0]["symbol"], timeframe=sec[0]["tf"], bars=n,
                first_ms=sec[0]["time"], last_ms=sec[-1]["time"],
                post_cutoff_bars=sum(r["time"] > cutoff for r in sec), cutoff_ms=cutoff,
                source_sha256={k: sha(p) for k, p in SOURCES.items()},
                plan_sha256=sha(plan), script_sha256=sha(Path(__file__)),
                capture_receipts=receipts, assumed_cost_bps_round_trip=cost,
                paired_scores=[dict(start=lo, end=hi, sec=score(sec, lo, hi, cost),
                                    **{"for": score(candidate, lo, hi, cost)}) for lo, hi in bounds],
                modes=modes.evaluate({m: paths[m] for m in modes.MODES}, cost),
                limits=["Historical bars may have been inspected previously",
                        "Cost assumed, not Exness account costs",
                        "No post-cutoff release evidence; mode advisories do not change confirmed trades",
                        "Raw TradingView logs kept locally under provider terms"])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--captures", type=Path, required=True)
    p.add_argument("--plan", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--cost-bps", type=float, default=10)
    a = p.parse_args()
    result = review(a.captures, a.plan, a.cost_bps)
    with a.out.open("x") as f:
        f.write(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

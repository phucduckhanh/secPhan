#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Build historical paired reports from verified logs with explicit edge trimming."""
import argparse
import json
import math
from pathlib import Path
import re

from expand_native_pairs import archive
from native_settings_fast_probe import verify
from tv_audit_capture import align, analyze, read_capture, sha

FRAMES = ("1", "5", "15", "45", "60", "240", "1D", "1W")


def common_window(sec, candidate):
    # Each side must contain the same contiguous sequence in its own capture.
    times = sorted({r["time"] for r in sec} & {r["time"] for r in candidate})
    if len(times) < 250:
        raise ValueError("Insufficient common chart bars")
    windows, edges = [], {}
    for tag, rows in (("sec", sec), ("for", candidate)):
        index = {r["time"]: i for i, r in enumerate(rows)}
        lo, hi = index[times[0]], index[times[-1]] + 1
        window = rows[lo:hi]
        if [r["time"] for r in window] != times:
            raise ValueError("Missing or disordered bars inside common window")
        windows.append(window)
        edges[tag] = dict(total=len(rows), first_time=rows[0]["time"], last_time=rows[-1]["time"],
                          dropped_start=lo, dropped_end=len(rows)-hi)
    align(*windows)
    return windows, edges


def build(item, cost):
    paths = {tag: Path(item[tag]) for tag in ("sec", "for")}
    hashes = {tag: sha(path) for tag, path in paths.items()}
    receipts = {tag: verify(path, tag) for tag, path in paths.items()}
    rows = [read_capture(paths[tag], tag) for tag in ("sec", "for")]
    if any((r["symbol"], r["tf"]) != (item["symbol"], item["timeframe"]) for data in rows for r in data):
        raise ValueError("Unexpected chart identity")
    windows, edges = common_window(*rows)
    report = analyze(*windows, cost)
    if any(sha(paths[tag]) != hashes[tag] for tag in paths):
        raise ValueError("Capture changed during analysis")
    report.update(capture_sha256=hashes, settings_receipt_verified=True,
                  settings_receipts=receipts, alignment=dict(method="contiguous_common_window",
                      capture_edges=edges, matched_bars=len(windows[0])), promotion=False)
    return report, paths


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--manifest", type=Path, required=True)
    p.add_argument("--out-dir", type=Path, required=True)
    p.add_argument("--archive-dir", type=Path, required=True)
    p.add_argument("--date", required=True)
    p.add_argument("--cost-bps", type=float, default=10)
    args = p.parse_args()
    if not re.fullmatch(r"\d{8}", args.date) or not math.isfinite(args.cost_bps) or args.cost_bps < 0:
        p.error("Invalid date or cost")
    items = json.loads(args.manifest.read_text())
    if not isinstance(items, list) or not items:
        p.error("Nonempty manifest required")
    seen, pending = set(), []
    for item in items:
        symbol, tf = item["symbol"], item["timeframe"]
        if not re.fullmatch(r"[A-Z0-9_]+:[A-Z0-9]+", symbol) or tf not in FRAMES or (symbol, tf) in seen:
            p.error("Invalid or duplicate chart identity")
        seen.add((symbol, tf))
        name = f"tv-pine-native-{symbol.replace(':', '-').lower()}-{tf.lower()}-{args.date}.json"
        out = args.out_dir / name
        if out.exists():
            p.error("Refusing to overwrite " + name)
        report, paths = build(item, args.cost_bps)
        pending.append((out, report, paths))
    args.out_dir.mkdir(parents=True, exist_ok=True)
    for out, report, paths in pending:
        for tag, path in paths.items():
            archive(path, tag, args.archive_dir, report["capture_sha256"][tag])
        with out.open("x") as f:
            f.write(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print(f"Created {len(pending)} paired historical reports")


if __name__ == "__main__":
    main()

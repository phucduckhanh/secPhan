#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Explore causal entry variants on verified Binance snapshots, never release evidence."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

import collect_binance_snapshot as snapshot
import core_research_walk_forward as research

ROOT = Path(__file__).resolve().parents[2]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def closed_bars(directory, entry, as_of):
    raw = json.loads(gzip.decompress((directory / entry["file"]).read_bytes()))
    return [(int(r[0]), *map(float, r[1:6])) for r in raw if int(r[6]) < as_of]


def to_45m(rows):
    step = 900000
    width = 3 * step
    buckets = {}
    for row in rows:
        buckets.setdefault(row[0] // width * width, []).append(row)
    out = []
    for start, group in sorted(buckets.items()):
        if [r[0] for r in group] != [start, start+step, start+2*step]:
            continue
        out.append((start, group[0][1], max(r[2] for r in group),
                    min(r[3] for r in group), group[-1][4], sum(r[5] for r in group)))
    return out


def run(directory, plan):
    audit = snapshot.audit(directory, plan)
    manifest = json.loads((directory / "manifest.json").read_text())
    entries = {(e["symbol"], e["interval"]): e for e in manifest["snapshots"]}
    results = []
    for symbol in snapshot.SYMBOLS:
        for frame, interval, horizon in (("15m", "15m", 12), ("45m", "15m", 10),
                                          ("1h", "1h", 10), ("4h", "4h", 8)):
            rows = closed_bars(directory, entries[symbol, interval], audit["server_time_ms"])
            bars = to_45m(rows) if frame == "45m" else rows
            length, factor = ((14, 2.0) if symbol == "ETHUSDT" else (10, 2.5)) if frame == "45m" else (10, 3.0)
            folds = research.evaluate(bars, length, factor, horizon) if len(bars) >= 300 else []
            results.append(dict(symbol=symbol, frame=frame, bars=len(bars),
                                first_ms=bars[0][0] if bars else None,
                                last_ms=bars[-1][0] if bars else None,
                                st_control=[length, factor], folds=folds,
                                status="exploratory" if folds else "insufficient_for_folds"))
    return dict(scope="research_proxy_only", promotion=False,
                snapshot_manifest_sha256=sha(directory / "manifest.json"),
                plan_sha256=sha(plan), script_sha256=sha(Path(__file__)),
                dependency_sha256={name: sha(Path(__file__).with_name(name)) for name in
                    ("collect_binance_snapshot.py", "core_research_walk_forward.py",
                     "pilot_priority_st.py", "priority_coverage.py", "measure_priority_moves.py")},
                limits=["Historical snapshot windows may overlap previously viewed data",
                        "Simplified ST and breakout proxies, not native Pine parity",
                        "Next-open fills, close-based exits, assumed 5/10/20 bps round-trip",
                        "No Exness costs, intrabar execution or real fills",
                        "45m derived from complete 15m candles; no promotion permitted"],
                results=results)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--snapshot", type=Path, required=True)
    p.add_argument("--plan", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    result = run(a.snapshot, a.plan)
    with a.out.open("x") as f:
        f.write(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print("Saved", len(result["results"]), "exploratory contexts")


if __name__ == "__main__":
    main()

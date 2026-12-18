#!/usr/bin/env python3
"""Print the research matrix and audit locally available Binance candles."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "nghien-cuu"))
sys.path.insert(0, str(ROOT / "scripts"))
from forphan_research_catalog import CRITERIA, FRAMES, INDICATORS, matrix
from download_binance_ohlc import validate


def coverage(path, frame):
    # Binance spot timestamps are UTC. Never split a source candle.
    minutes = FRAMES[frame]["minutes"]
    if minutes < 15 or minutes % 15:
        return {"status": "unavailable_from_15m"}
    if not path.exists():
        return {"status": "missing"}
    meta_path = path.with_name(path.name.replace("_source_15m.csv", ".json"))
    meta = json.loads(meta_path.read_text())
    symbol = path.name.split("_")[0]
    if (meta["feed"] != "BINANCE_SPOT" or meta["symbol"] != symbol
            or meta["source_interval"] != "15m" or meta["lookahead"] is not False):
        raise ValueError("unexpected provenance")
    from datetime import datetime
    cutoff = int(datetime.fromisoformat(meta["downloaded_at"]).timestamp() * 1000)
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    for row in rows:
        row["time"] = int(row["time"])
    validate(rows, 900000)
    rows = [r for r in rows if r["time"] + 900000 <= cutoff]
    width = minutes * 60000
    # Monday 00:00 UTC for weekly bars.
    offset = 345600000 if frame == "W" else 0
    buckets = {}
    for row in rows:
        t = row["time"]
        start = ((t - offset) // width) * width + offset
        buckets.setdefault(start, []).append(t)
    complete = [s for s, times in buckets.items()
                if times == list(range(s, s + width, 900000))]
    complete.sort()
    return {"status": "available_raw_15m_derived" if complete else "insufficient",
            "bars": len(complete), "first_ms": complete[0] if complete else None,
            "last_ms": complete[-1] if complete else None,
            "warmup_ok": len(complete) >= CRITERIA["warmup_bars"],
            "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def report():
    rows = matrix()
    for row in rows:
        if row["feed"] == "BINANCE":
            path = ROOT.parent / "du-lieu/binance" / (row["ticker"] + "_45m_source_15m.csv")
            row["coverage"] = coverage(path, row["frame"])
        else:
            row["coverage"] = {"status": "no_matching_raw_feed_in_repo"}
    return {"status": "research_only", "indicators": INDICATORS, "criteria": CRITERIA, "rows": rows}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    result = json.dumps(report(), ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    if args.out:
        args.out.write_text(result, encoding="utf-8")
    else:
        print(result, end="")

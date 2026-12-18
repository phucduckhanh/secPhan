#!/usr/bin/env python3
"""Verify local Binance archives and aggregate complete UTC candles only."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "forPhan/nghien-cuu"))
from forphan_research_catalog import FRAMES

MANIFEST = ROOT / "forPhan/nghien-cuu/ket-qua/priority-binance-manifest.json"
ARCHIVES = ROOT / "du-lieu/binance/forphan-priority"


def read_symbol(symbol, manifest, directory):
    rows = []
    for record in sorted((r for r in manifest["archives"] if r["symbol"] == symbol),
                         key=lambda r: r["month"]):
        name = f"{symbol}-1m-{record['month']}"
        data = (directory / (name + ".zip")).read_bytes()
        if hashlib.sha256(data).hexdigest() != record["sha256"]:
            raise ValueError("archive hash mismatch: " + name)
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            with archive.open(name + ".csv") as file:
                for raw in csv.reader(io.TextIOWrapper(file, encoding="utf-8")):
                    t = int(raw[0]) // 1000
                    if rows and t != rows[-1][0] + 60000:
                        raise ValueError("non-contiguous source: " + name)
                    rows.append((t, *map(float, raw[1:6])))
    if not rows:
        raise ValueError("no archives for " + symbol)
    return rows


def aggregate(rows, minutes, weekly=False):
    width = minutes * 60000
    offset = 345600000 if weekly else 0  # Monday UTC
    bucket = None
    current = None
    count = 0
    for t, o, h, l, c, v in rows:
        start = ((t - offset) // width) * width + offset
        if start != bucket:
            if current and count == minutes:
                yield current
            bucket, count = start, 0
            current = [start, o, h, l, c, 0.0] if t == start else None
        if current is not None:
            current[2] = max(current[2], h)
            current[3] = min(current[3], l)
            current[4] = c
            current[5] += v
            count += 1
    if current and count == minutes:
        yield current


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--manifest", type=Path, default=MANIFEST)
    p.add_argument("--archives", type=Path, default=ARCHIVES)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--csv-dir", type=Path, help="optional directory for derived OHLCV CSV")
    args = p.parse_args()
    manifest = json.loads(args.manifest.read_text())
    results = []
    for symbol in sorted({r["symbol"] for r in manifest["archives"]}):
        rows = read_symbol(symbol, manifest, args.archives)
        for frame, spec in FRAMES.items():
            bars = list(aggregate(rows, spec["minutes"], frame == "W"))
            results.append(dict(feed="BINANCE_SPOT", symbol=symbol, frame=spec["name"],
                bars=len(bars), first_ms=bars[0][0] if bars else None,
                last_ms=bars[-1][0] if bars else None, warmup_200=len(bars) >= 200))
            if args.csv_dir:
                args.csv_dir.mkdir(parents=True, exist_ok=True)
                with (args.csv_dir / f"{symbol}-{spec['name']}.csv").open("w", newline="") as f:
                    w = csv.writer(f)
                    w.writerow(("time", "open", "high", "low", "close", "volume"))
                    w.writerows(bars)
    args.out.write_text(json.dumps({"scope": "coverage_only_not_performance", "rows": results}, indent=2) + "\n")
    print("verified coverage:", len(results), "symbol/timeframe pairs")


if __name__ == "__main__":
    main()

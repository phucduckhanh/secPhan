#!/usr/bin/env python3
"""Collect checksum-verified public Binance spot 1m archives for a fixed period."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import io
import json
import math
from pathlib import Path
from urllib.request import urlopen
import zipfile
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[2]
BASE = "https://data.binance.vision/data/spot/monthly/klines"
SYMBOLS = ("BTCUSDT", "ETHUSDT", "SOLUSDT")
MONTHS = ("2026-07", "2026-08", "2026-09")


def inspect_archive(data, symbol, month):
    start = int(datetime.strptime(month, "%Y-%m").replace(tzinfo=timezone.utc).timestamp() * 1000)
    year, mon = map(int, month.split("-"))
    end = int(datetime(year + (mon == 12), mon % 12 + 1, 1, tzinfo=timezone.utc).timestamp() * 1000)
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        names = z.namelist()
        expected = f"{symbol}-1m-{month}.csv"
        if names != [expected]:
            raise ValueError(f"unexpected archive members: {names}")
        with z.open(expected) as raw:
            rows = csv.reader(io.TextIOWrapper(raw, encoding="utf-8"))
            n = 0
            for row in rows:
                # Spot archives from 2025 use microseconds.
                timestamp = int(row[0])
                if timestamp % 1000 or timestamp // 1000 != start + n * 60000:
                    raise ValueError(f"timestamp gap at row {n}")
                o, h, l, c, v = map(float, row[1:6])
                if not (all(map(math.isfinite, (o, h, l, c, v))) and
                        0 < l <= min(o, c) <= max(o, c) <= h and v >= 0):
                    raise ValueError(f"invalid OHLCV at row {n}")
                n += 1
    if n != (end - start) // 60000:
        raise ValueError(f"incomplete month: {n}")
    return {"bars": n, "first_ms": start, "last_ms": end - 60000}


def collect(item, output):
    symbol, month = item
    name = f"{symbol}-1m-{month}.zip"
    url = f"{BASE}/{symbol}/1m/{name}"
    with urlopen(url + ".CHECKSUM", timeout=45) as r:
        checksum = r.read().decode().split()[0].lower()
    path = output / name
    if path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() == checksum:
        data = path.read_bytes()
    else:
        with urlopen(url, timeout=60) as r:
            data = r.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != checksum:
        raise ValueError("checksum mismatch: " + name)
    stats = inspect_archive(data, symbol, month)
    path.write_bytes(data)
    return {"source": "BINANCE_SPOT", "symbol": symbol, "interval": "1m", "month": month,
            "url": url, "sha256": digest, "bytes": len(data), **stats}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "du-lieu/binance/forphan-priority")
    parser.add_argument("--manifest", type=Path, default=ROOT / "forPhan/nghien-cuu/ket-qua/priority-binance-manifest.json")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(lambda item: collect(item, args.output),
                             [(s, m) for s in SYMBOLS for m in MONTHS]))
    args.manifest.parent.mkdir(parents=True, exist_ok=True)
    args.manifest.write_text(json.dumps({"scope": "research_only", "timestamp_unit": "microseconds_in_archive",
        "source": "Binance public monthly spot klines", "archives": rows}, indent=2) + "\n")
    print(f"verified {len(rows)} archives, {sum(r['bars'] for r in rows)} 1m bars")


if __name__ == "__main__":
    main()

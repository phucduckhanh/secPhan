#!/usr/bin/env python3
"""Download reproducible raw Binance spot OHLC and optionally build 45m bars.

45m is not a native Binance interval, so it is formed only from three
consecutive raw 15m candles. The source candles and metadata are retained.
No prices are interpolated and incomplete groups are rejected.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen


API = "https://data-api.binance.vision/api/v3/klines"
FIELDS = ("time", "open", "high", "low", "close", "volume")


def fetch(symbol: str, interval: str, days: int) -> list[list]:
    end = int(time.time() * 1000) // 900000 * 900000 - 1
    start = end - days * 24 * 60 * 60 * 1000
    rows: list[list] = []
    while start < end:
        query = urlencode({"symbol": symbol, "interval": interval,
                           "startTime": start, "endTime": end, "limit": 1000})
        with urlopen(f"{API}?{query}", timeout=30) as response:
            batch = json.load(response)
        if not batch:
            break
        rows.extend(batch)
        next_start = int(batch[-1][0]) + 1
        if next_start <= start:
            raise RuntimeError("Binance returned non-advancing timestamps")
        start = next_start
    return rows


def validate(rows: list[dict], interval_ms: int) -> None:
    previous = None
    for row in rows:
        values = [float(row[key]) for key in ("open", "high", "low", "close")]
        if any(not math.isfinite(value) or value <= 0 for value in values):
            raise ValueError("non-positive OHLC value")
        if not (values[2] <= min(values[0], values[3]) <= max(values[0], values[3]) <= values[1]):
            raise ValueError(f"invalid OHLC relationship at {row['time']}")
        if previous is not None and row["time"] - previous != interval_ms:
            raise ValueError(f"timestamp gap or duplicate between {previous} and {row['time']}")
        previous = row["time"]


def aggregate_45m(raw: list[dict]) -> list[dict]:
    groups: dict[int, list[dict]] = {}
    for row in raw:
        bucket = row["time"] - (row["time"] % (45 * 60 * 1000))
        groups.setdefault(bucket, []).append(row)
    result = []
    for start in sorted(groups):
        group = groups[start]
        if len(group) != 3 or [item["time"] for item in group] != [start, start + 900000, start + 1800000]:
            continue
        result.append({"time": start, "open": group[0]["open"], "high": max((x["high"] for x in group), key=float),
                       "low": min((x["low"] for x in group), key=float), "close": group[-1]["close"],
                       "volume": str(sum(float(x["volume"]) for x in group))})
    return result


def write_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--symbol", default="BTCUSDT")
    parser.add_argument("--days", type=int, default=180)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[2] / "du-lieu/binance")
    args = parser.parse_args()
    if args.days < 2:
        raise SystemExit("--days must be at least 2")
    raw = fetch(args.symbol.upper(), "15m", args.days)
    raw_rows = [{"time": int(x[0]), "open": x[1], "high": x[2], "low": x[3], "close": x[4], "volume": x[5]} for x in raw]
    validate(raw_rows, 15 * 60 * 1000)
    bars = aggregate_45m(raw_rows)
    validate(bars, 45 * 60 * 1000)
    stamp = datetime.now(timezone.utc).isoformat()
    prefix = args.output / f"{args.symbol.upper()}_45m"
    write_csv(prefix.with_suffix(".csv"), bars)
    write_csv(prefix.with_name(prefix.name + "_source_15m.csv"), raw_rows)
    prefix.with_suffix(".json").write_text(json.dumps({
        "feed": "BINANCE_SPOT", "symbol": args.symbol.upper(), "timeframe": "45m",
        "source_interval": "15m", "aggregation": "3 consecutive raw 15m candles",
        "downloaded_at": stamp, "start": raw_rows[0]["time"], "end": raw_rows[-1]["time"],
        "raw_rows": len(raw_rows), "bars": len(bars), "incomplete_45m_groups_dropped": len(raw_rows) // 3 - len(bars),
        "lookahead": False, "columns": list(FIELDS)
    }, indent=2) + "\n")
    print(f"wrote {len(bars)} 45m bars and {len(raw_rows)} raw 15m bars for {args.symbol.upper()}")


if __name__ == "__main__":
    main()

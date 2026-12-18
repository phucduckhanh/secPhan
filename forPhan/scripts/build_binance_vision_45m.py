#!/usr/bin/env python3
"""Build 45m OHLCV from Binance Vision monthly 15m kline CSVs (checksums verified beforehand).

Usage: build_binance_vision_45m.py SRC_DIR OUT_DIR [--append-gate du-lieu/binance]
Groups exactly three consecutive 15m candles per epoch-aligned 45m bucket (aligned to
UTC midnight because 1440 is divisible by 45); incomplete buckets are dropped.
Binance Vision switched to microsecond timestamps in 2025; both units are accepted.
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
from datetime import datetime, timezone
from pathlib import Path

STEP, BUCKET = 900_000, 2_700_000


def build(src: Path, sym: str):
    rows = []
    for name in sorted(glob.glob(str(src / f"{sym}-15m-*.csv"))):
        with open(name, newline="") as handle:
            for r in csv.reader(handle):
                t = int(r[0])
                rows.append((t // 1000 if t > 10**14 else t, *map(float, r[1:6])))
    rows.sort()
    gaps = [[a[0], b[0]] for a, b in zip(rows, rows[1:]) if b[0] - a[0] != STEP]
    groups: dict[int, list] = {}
    for r in rows:
        groups.setdefault(r[0] - r[0] % BUCKET, []).append(r)
    bars, dropped = [], 0
    for k in sorted(groups):
        g = groups[k]
        if [x[0] for x in g] != [k, k + STEP, k + 2 * STEP]:
            dropped += 1
            continue
        bars.append([k, g[0][1], max(x[2] for x in g), min(x[3] for x in g), g[2][4], round(sum(x[5] for x in g), 8)])
    return rows, bars, gaps, dropped


def main():
    p = argparse.ArgumentParser()
    p.add_argument("src", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--append-gate", type=Path, help="append newer bars from <dir>/<SYM>_45m.csv")
    a = p.parse_args()
    for sym in ("BTCUSDT", "ETHUSDT"):
        rows, bars, gaps, dropped = build(a.src, sym)
        appended = 0
        if a.append_gate:
            with open(a.append_gate / f"{sym}_45m.csv", newline="") as handle:
                for r in list(csv.reader(handle))[1:]:
                    if int(r[0]) > bars[-1][0]:
                        bars.append([int(r[0]), *map(float, r[1:6])])
                        appended += 1
        path = a.out / f"{sym}_45m_2023_2026.csv"
        with path.open("w", newline="") as handle:
            w = csv.writer(handle)
            w.writerow(["time", "open", "high", "low", "close", "volume"])
            w.writerows(bars)
        meta = {"feed": "BINANCE_SPOT", "symbol": sym, "timeframe": "45m", "source": "data.binance.vision spot monthly klines 15m (SHA256 CHECKSUM verified)",
                "aggregation": "3 consecutive raw 15m candles", "built_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "start": bars[0][0], "end": bars[-1][0], "raw_rows": len(rows), "bars": len(bars), "source_gaps_15m": gaps,
                "incomplete_45m_groups_dropped": dropped, "appended_from_gate_file": appended, "lookahead": False}
        path.with_suffix(".json").write_text(json.dumps(meta, indent=2) + "\n")
        print(sym, meta["raw_rows"], meta["bars"], gaps, dropped, appended)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Compare exported secPhan/forPhan events on one canonical dataset.

The command intentionally refuses to infer signals from prices. Signal CSVs
must come from the corresponding Pine runs or a bar-for-bar equivalent engine.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "nghien-cuu"))
from forphan_dataset import DatasetSpec, SignalRecord, compare_signals  # noqa: E402


REQUIRED = {"event_id", "event_type", "direction", "bar_time", "price", "version", "engine"}


def read_events(path: Path, spec: DatasetSpec) -> list[SignalRecord]:
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        missing = REQUIRED - set(reader.fieldnames or ())
        if missing:
            raise ValueError(f"{path}: missing columns: {', '.join(sorted(missing))}")
        rows = []
        for row in reader:
            direction = int(row["direction"])
            if direction not in (-1, 1):
                raise ValueError(f"{path}: direction must be -1 or 1")
            rows.append(SignalRecord(row["version"], row["engine"], spec, row["event_id"], row["event_type"], direction, int(row["bar_time"]), float(row["price"])))
    return rows


def read_bar_times(path: Path) -> list[int]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if "time" not in (reader.fieldnames or []):
            raise ValueError("chart calendar requires a time column in milliseconds")
        return [int(row["time"]) for row in reader]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--feed", required=True)
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--timeframe", required=True)
    parser.add_argument("--start", required=True)
    parser.add_argument("--end", required=True)
    calendar = parser.add_mutually_exclusive_group(required=True)
    calendar.add_argument("--bars", type=Path, help="CSV of all chart bar opening times in milliseconds")
    calendar.add_argument("--bar-index", action="store_true", help="bar_time contains zero-based chart bar indices")
    parser.add_argument("--tolerance-bars", type=int, default=1)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    spec = DatasetSpec(args.feed, args.symbol, args.timeframe, args.start, args.end)
    baseline = read_events(args.baseline, spec)
    candidate = read_events(args.candidate, spec)
    for rows, engine in ((baseline, "secPhan"), (candidate, "forPhan")):
        if not rows or any(r.engine != engine for r in rows):
            raise ValueError(f"missing or incorrect engine: {engine}")
        if len({r.event_id for r in rows}) != len(rows):
            raise ValueError("duplicate event_id")
    times = read_bar_times(args.bars) if args.bars else None
    result = {"status": "TIMING_ONLY", "spec": spec.__dict__,
              "time_basis": "chart_calendar_ms" if times is not None else "bar_index",
              "tolerance_bars": args.tolerance_bars,
              "metrics": compare_signals(baseline, candidate, args.tolerance_bars, bar_times=times)}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

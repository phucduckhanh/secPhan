#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Compare verified secPhan and forPhan chart-bar events on the same OHLC."""
import argparse
from collections import Counter
import json
from pathlib import Path

from native_settings_fast_probe import verify
from native_window_pairs import common_window
from native_entry_filter_research import score
from tv_audit_capture import SOURCES, read_capture, sha

WARMUP = 200
FIELDS = ("code", "entry", "stop", "exit", "event_time")


def compare_rows(sec, candidate):
    if len(sec) != len(candidate):
        raise ValueError("Unequal chart windows")
    counts, differences, delays = Counter(), [], []
    for a, b in zip(sec, candidate):
        if any(a[k] != b[k] for k in ("symbol", "tf", "time", "close_time", "o", "h", "l", "c")):
            raise ValueError("Unmatched chart OHLC")
        if not (a["code"] or b["code"]):
            continue
        counts["sec_entries"] += bool(a["code"] & 3)
        counts["for_entries"] += bool(b["code"] & 3)
        counts["sec_exits"] += bool(a["code"] & 4)
        counts["for_exits"] += bool(b["code"] & 4)
        if a["code"] & 3 and (a["code"] & 3) == (b["code"] & 3):
            counts["same_bar_direction"] += 1
            delays.append(b["event_time"] - a["event_time"])
        fields = {k: dict(sec=a[k], **{"for": b[k]}) for k in FIELDS if a[k] != b[k]}
        if fields:
            differences.append(dict(time=a["time"], fields=fields))
    keys = ("sec_entries", "for_entries", "sec_exits", "for_exits", "same_bar_direction")
    return dict(**{k: counts[k] for k in keys}, differing_event_bars=differences,
                matched_recorded_time_delta_ms=delays)


def closed_trades(rows):
    position, trades = None, {}
    for row in rows:
        if row["code"] & 4:
            if position is not None:
                key, entry, stop = position
                trades[key] = dict(entry=entry, stop=stop, exit=row["exit"],
                                   exit_time=row["event_time"], exit_bar=row["time"])
            position = None
        if row["code"] & 3:
            if position is not None:
                raise ValueError("Overlapping positions")
            side = 1 if row["code"] & 1 else -1
            position = (row["time"], side), row["entry"], row["stop"]
    return trades


def compare_trades(sec, candidate):
    a, b = closed_trades(sec), closed_trades(candidate)
    common = a.keys() & b.keys()
    differences = [dict(entry_bar=k[0], direction=k[1], sec=a[k], **{"for": b[k]})
                   for k in sorted(common) if a[k] != b[k]]
    timing, price = Counter(), Counter()
    for k in common:
        x, y = a[k], b[k]
        timing["earlier" if y["exit_time"] < x["exit_time"] else
               "later" if y["exit_time"] > x["exit_time"] else "same"] += 1
        delta = (y["exit"] - x["exit"]) * k[1]
        price["better" if delta > 0 else "worse" if delta < 0 else "same"] += 1
    return dict(sec_closed=len(a), for_closed=len(b), paired_closed=len(common),
                identical_closed=len(common)-len(differences),
                sec_only_closed=len(a.keys()-b.keys()), for_only_closed=len(b.keys()-a.keys()),
                candidate_exit_timing={k: timing[k] for k in ("earlier", "later", "same")},
                candidate_exit_price={k: price[k] for k in ("better", "worse", "same")},
                differing_closed=differences)


def run(sec_path, for_path, symbol, timeframe):
    paths = {"sec": sec_path, "for": for_path}
    receipts = {tag: verify(path, tag) for tag, path in paths.items()}
    (sec, candidate), edges = common_window(*(read_capture(paths[k], k) for k in ("sec", "for")))
    if (sec[0]["symbol"], sec[0]["tf"]) != (symbol, timeframe):
        raise ValueError("Wrong chart identity")
    if len(sec) <= WARMUP:
        raise ValueError("Insufficient warmup")
    return dict(scope="historical_native_paired_chart_events", symbol=symbol, timeframe=timeframe,
                source_sha256={k: sha(p) for k, p in SOURCES.items()}, script_sha256=sha(Path(__file__)),
                capture_receipts=receipts, alignment=edges, bars=len(sec), warmup=WARMUP,
                first_scored_time=sec[WARMUP]["time"], last_time=sec[-1]["time"],
                events=compare_rows(sec[WARMUP:], candidate[WARMUP:]),
                closed_trades=compare_trades(sec[WARMUP:], candidate[WARMUP:]),
                cost_bps_assumed_round_trip=10,
                metrics={k: score(rows, WARMUP, len(rows), 10)
                         for k, rows in (("sec", sec), ("for", candidate))},
                release_eligible=False, limitations=[
                    "Historical chart-bar events only; no fresh out-of-sample confirmation",
                    "On reversal bars, recorded event_time can refer to the exit, not the entry",
                    "MFE and MAE exclude boundary candle extremes",
                    "Costs are assumed; alert delivery and execution are unverified"])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--sec", type=Path, required=True)
    p.add_argument("--for", dest="candidate", type=Path, required=True)
    p.add_argument("--symbol", required=True)
    p.add_argument("--timeframe", required=True)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    result = run(args.sec, args.candidate, args.symbol, args.timeframe)
    with args.out.open("x") as f:
        f.write(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print("Compared verified historical chart events")


if __name__ == "__main__":
    main()

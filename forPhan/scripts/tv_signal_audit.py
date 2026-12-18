#!/usr/bin/env python3
"""Prepare a temporary secPhan probe and compare two plots from one TV chart CSV."""
import argparse
import csv
from datetime import datetime
import hashlib
import json
import math
from pathlib import Path

SEC_CODE = "secPhan audit entry code"
SEC_PRICE = "secPhan audit entry price"
SEC_TIME = "secPhan audit entry time"
FOR_CODE = "forPhan export event code"
FOR_PRICE = "forPhan export event price"
FOR_TIME = "forPhan export event time"


def make_probe(source, output):
    if source.resolve() == output.resolve():
        raise ValueError("Refusing to overwrite production source")
    text = source.read_text()
    if 'indicator("secPhan v2.1.2"' not in text:
        raise ValueError("Expected secPhan v2.1.2 source")
    text = text.replace('indicator("secPhan v2.1.2", shorttitle = "secPhan v2.1.2"',
                        'indicator("secPhan audit", shorttitle = "secPhan audit"', 1)
    text += """
// Research probe only. Confirmed entry events from the original engine.
int auditEntryCode = (buyEvent ? 1 : 0) + (sellEvent ? 2 : 0)
plot(auditEntryCode != 0 ? auditEntryCode : na, "secPhan audit entry code", display = display.none)
plot(auditEntryCode != 0 ? entry : na, "secPhan audit entry price", display = display.none)
plot(auditEntryCode != 0 ? entryTime : na, "secPhan audit entry time", display = display.none)
"""
    output.write_text(text)


def timestamp(value):
    value = value.strip()
    try:
        num = float(value)
        if not math.isfinite(num):
            raise ValueError("non-finite timestamp")
        return int(num * 1000 if abs(num) < 100000000000 else num)
    except ValueError:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            raise ValueError("timestamp must include timezone")
        return int(dt.timestamp() * 1000)


def number(value):
    if value is None or value.strip().lower() in ("", "na", "nan", "null"):
        return None
    n = float(value)
    if not math.isfinite(n):
        raise ValueError("non-finite plot value")
    return n


def column(fields, title):
    matches = [f for f in fields if f == title or f.endswith(": " + title)]
    if len(matches) != 1:
        raise ValueError(f"Expected one column for {title}, found {matches}")
    return matches[0]


def read_chart(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames or []
        time_col = column(fields, "time")
        cols = [column(fields, t) for t in
                (SEC_CODE, SEC_PRICE, SEC_TIME, FOR_CODE, FOR_PRICE, FOR_TIME)]
        bars, streams = [], [[], []]
        for row in reader:
            t = timestamp(row[time_col])
            if bars and t <= bars[-1]:
                raise ValueError("Chart times must be strictly increasing")
            bars.append(t)
            for index, (code_col, price_col, time_col) in enumerate((cols[:3], cols[3:])):
                code = number(row[code_col])
                if code is None or code == 0:
                    continue
                if code != int(code) or code < 0 or int(code) > 1023:
                    raise ValueError("Invalid event code")
                code = int(code)
                if index == 0 and code > 3:
                    raise ValueError("Invalid secPhan entry code")
                direction = code & 3
                if direction == 0:
                    continue
                if direction == 3:
                    raise ValueError("Both BUY and SELL on one bar; inspect manually")
                price = number(row[price_col])
                event_time = number(row[time_col])
                if price is None or price <= 0 or event_time is None:
                    raise ValueError("Missing entry price or timestamp")
                streams[index].append({"bar": len(bars)-1, "direction": 1 if direction == 1 else -1,
                                       "price": price, "time": int(event_time)})
    if not bars:
        raise ValueError("Empty chart")
    return bars, streams


def compare(baseline, candidate, tolerance):
    if tolerance < 0:
        raise ValueError("Tolerance must be nonnegative")
    available = set(range(len(baseline)))
    pairs, unmatched = [], []
    for event in candidate:
        choices = [(abs(event["bar"] - baseline[i]["bar"]), baseline[i]["bar"], i)
                   for i in available if baseline[i]["direction"] == event["direction"]]
        if choices and min(choices)[0] <= tolerance:
            _, _, i = min(choices)
            available.remove(i)
            base = baseline[i]
            pairs.append({"direction": event["direction"], "sec_bar": base["bar"],
                          "for_bar": event["bar"], "lag_bars": event["bar"] - base["bar"],
                          "sec_time": base["time"], "for_time": event["time"]})
        else:
            unmatched.append(event)
    return {"sec_entries": len(baseline), "for_entries": len(candidate),
            "matched": len(pairs), "for_unmatched": unmatched,
            "sec_unmatched": [baseline[i] for i in sorted(available)],
            "pairs": pairs}


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="command", required=True)
    g = sub.add_parser("probe")
    g.add_argument("source", type=Path)
    g.add_argument("output", type=Path)
    a = sub.add_parser("compare")
    a.add_argument("csv", type=Path)
    a.add_argument("--feed", required=True)
    a.add_argument("--timeframe", required=True)
    a.add_argument("--tolerance", type=int, default=1)
    args = p.parse_args()
    if args.command == "probe":
        if args.source.resolve() == args.output.resolve():
            raise ValueError("Refusing to overwrite production source")
        make_probe(args.source, args.output)
        return
    bars, streams = read_chart(args.csv)
    if not all(streams):
        raise ValueError("Both streams need confirmed entries; inspect chart coverage and settings")
    result = compare(*streams, args.tolerance)
    result.update({"scope": "confirmed entry timing only", "feed": args.feed,
                   "timeframe": args.timeframe, "bars": len(bars),
                   "first_bar_ms": bars[0], "last_bar_ms": bars[-1],
                   "csv_sha256": hashlib.sha256(args.csv.read_bytes()).hexdigest(),
                   "tolerance_bars": args.tolerance,
                   "warning": "Chart identity and settings require independent verification."})
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

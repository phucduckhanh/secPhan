#!/usr/bin/env python3
"""Generate temporary Pine log probes or compare copied TradingView logs."""
import argparse
import json
from pathlib import Path
import re

from tv_signal_audit import compare


def make_probe(source, output, tag):
    if source.resolve() == output.resolve():
        raise ValueError("Refusing to overwrite production source")
    text = source.read_text(encoding="utf-8")
    if not all(marker in text for marker in ("© 2026", "bool buyEvent", "bool sellEvent")):
        raise ValueError("Missing copyright or event definitions")
    text, count = re.subn(r'indicator\("[^"]+", shorttitle = "[^"]+"',
                          f'indicator("{tag} pair audit", shorttitle = "{tag} pair audit"', text, count=1)
    if count != 1:
        raise ValueError("Indicator declaration not found")
    start = text.find("// Bảng hướng dẫn độc lập")
    end = text.find("// 7. BẢN QUYỀN")
    if start >= 0 and end > start:
        text = text[:start] + text[end:]
    text += f'''
// Research only. Confirmed events on the most recent 500 chart bars.
if barstate.isconfirmed and bar_index >= last_bar_index - 499 and (buyEvent or sellEvent)
    log.info("PAIR {tag}|" + str.tostring(bar_index) + "|" + str.tostring(entryTime) + "|" + (buyEvent ? "BUY" : "SELL"))
'''
    output.write_text(text, encoding="utf-8")


def read_events(path, tag):
    pattern = rf"PAIR {tag}\|(\d+)\|(\d+)\|(BUY|SELL)"
    matches = re.findall(pattern, path.read_text(encoding="utf-8"))
    events = [{"bar": int(bar), "time": int(time), "direction": 1 if side == "BUY" else -1}
              for bar, time, side in matches]
    events.sort(key=lambda event: event["bar"])
    if not events or len({event["bar"] for event in events}) != len(events):
        raise ValueError("Missing or duplicate events; check copied logs and chart settings")
    return events


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    probe = sub.add_parser("probe")
    probe.add_argument("tag", choices=("sec", "for"))
    probe.add_argument("source", type=Path)
    probe.add_argument("output", type=Path)
    diff = sub.add_parser("compare")
    diff.add_argument("sec_log", type=Path)
    diff.add_argument("for_log", type=Path)
    args = parser.parse_args()
    if args.command == "probe":
        make_probe(args.source, args.output, args.tag)
    else:
        sec = read_events(args.sec_log, "sec")
        candidate = read_events(args.for_log, "for")
        result = compare(sec, candidate, 0)
        result["same_time_and_direction"] = sum(p["sec_time"] == p["for_time"] for p in result["pairs"])
        print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

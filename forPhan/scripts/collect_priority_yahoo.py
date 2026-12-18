#!/usr/bin/env python3
"""Fetch separate Yahoo daily research snapshots. Never label them BATS/OANDA."""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

SYMBOLS = ("AAPL", "NVDA")
START = 1633046400  # 2021-10-01 UTC
END = 1790812800    # 2026-10-01 UTC, exclusive


def inspect(data):
    chart = json.loads(data)["chart"]
    if chart["error"] or not chart["result"]:
        raise ValueError("Yahoo chart error")
    result = chart["result"][0]
    times = result["timestamp"]
    quotes = result["indicators"]["quote"][0]
    valid = []
    for i, t in enumerate(times):
        if not START <= t < END:
            continue
        o, h, l, c = (quotes[k][i] for k in ("open", "high", "low", "close"))
        if None in (o, h, l, c) or not 0 < l <= min(o, c) <= max(o, c) <= h:
            raise ValueError(f"invalid OHLC at {t}")
        if valid and t <= valid[-1]:
            raise ValueError("non-increasing timestamps")
        valid.append(t)
    if not valid:
        raise ValueError("empty daily data")
    return dict(bars=len(valid), first_s=valid[0], last_s=valid[-1],
                exchange=result["meta"].get("exchangeName"),
                timezone=result["meta"].get("exchangeTimezoneName"))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--output", type=Path, required=True, help="local directory outside the repository")
    p.add_argument("--manifest", type=Path, required=True)
    args = p.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    rows = []
    for symbol in SYMBOLS:
        query = urlencode({"period1": START, "period2": END, "interval": "1d", "events": "splits"})
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?{query}"
        with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=45) as r:
            data = r.read()
        stats = inspect(data)
        (args.output / f"{symbol}-1d.json").write_bytes(data)
        rows.append(dict(source="YAHOO_CHART", symbol=symbol, interval="1d", url=url,
                         sha256=hashlib.sha256(data).hexdigest(), **stats))
    args.manifest.parent.mkdir(parents=True, exist_ok=True)
    args.manifest.write_text(json.dumps({"scope": "separate_research_only_not_BATS",
        "notes": "Quote OHLC, not adjusted-close series; verify corporate actions and Yahoo terms before use or redistribution.",
        "snapshots": rows}, indent=2) + "\n")
    print("saved separate Yahoo snapshots:", len(rows))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Short-window, session-aware M15/M1/M5 comparison on Yahoo chart OHLC."""
import argparse
from bisect import bisect_left
import hashlib
import json
import math
from pathlib import Path
import urllib.parse
import urllib.request

from research_m15_delay import MINUTE, VARIANTS, aggregate, supertrend, states, delay_minutes, metrics

SYMBOLS = {
    "XAUUSD": ("GC=F", "gold futures proxy"),
    "XAGUSD": ("SI=F", "silver futures proxy"),
    "BTCUSDT": ("BTC-USD", "Yahoo USD crypto, different venue"),
    "ETHUSDT": ("ETH-USD", "Yahoo USD crypto, different venue"),
    "SOLUSDT": ("SOL-USD", "Yahoo USD crypto, different venue"),
    "EURUSD": ("EURUSD=X", "Yahoo FX"),
    "GBPUSD": ("GBPUSD=X", "Yahoo FX"),
    "USDJPY": ("JPY=X", "Yahoo FX"),
    "SPX500USD": ("^GSPC", "cash index proxy"),
    "NAS100USD": ("^NDX", "cash index proxy"),
    "AAPL": ("AAPL", "US equity"),
    "NVDA": ("NVDA", "US equity"),
}


def load_chart(path):
    data = json.loads(path.read_bytes())["chart"]["result"][0]
    q = data["indicators"]["quote"][0]
    rows = []
    for i, t in enumerate(data["timestamp"]):
        o, h, l, c = (q[k][i] for k in ("open", "high", "low", "close"))
        if any(v is None or not math.isfinite(v) or v <= 0 for v in (o, h, l, c)):
            continue
        if t % 60:
            continue  # Yahoo may append a live, non-minute-aligned quote.
        if not l <= min(o, c) <= max(o, c) <= h:
            raise ValueError("Invalid OHLC")
        rows.append((t*1000, o, h, l, c, 0))  # volume is unused
    if any(b[0] <= a[0] for a, b in zip(rows, rows[1:])):
        raise ValueError("Non-increasing timestamps")
    return rows, data["meta"]


def evaluate_sessions(raw):
    m15, m5 = list(aggregate(raw, 15)), list(aggregate(raw, 5))
    if len(m15) <= 60:
        return [], len(m15)
    s1, s5 = states(raw, 1), states(m5, 5)
    st = supertrend(m15, 10, 3)
    flips = [(b[0]+15*MINUTE, d[0], d[1]) for i, (b, d) in enumerate(zip(m15, st))
             if i and d and st[i-1] and d[0] != st[i-1][0]]
    times = [b[0] for b in raw]
    rows = []
    for (signal, side, stop), (exit_time, _, _) in zip(flips, flips[1:]):
        if signal < m15[60][0]+15*MINUTE:
            continue
        start, end = bisect_left(times, signal), bisect_left(times, exit_time)
        if start >= len(raw) or times[start] != signal or end >= len(raw):
            continue
        outcomes = {}
        for variant in VARIANTS:
            wait = delay_minutes(variant)
            entry_i = start+wait
            if entry_i >= end or times[entry_i] != signal+wait*MINUTE:
                continue
            micro = s1 if wait == 1 else s5
            state = micro.get(signal+wait*MINUTE)
            if variant.endswith("_aligned") and (state is None or state[0] != side):
                continue
            entry = raw[entry_i][1]
            if (entry-stop)*side <= 0 or any(
                b[3] <= stop if side == 1 else b[2] >= stop for b in raw[start:entry_i]
            ):
                continue
            exit_price = raw[end][1]
            for _, o, h, l, _, _ in raw[entry_i:end]:
                if (o-stop)*side <= 0:
                    exit_price = o
                    break
                if l <= stop if side == 1 else h >= stop:
                    exit_price = stop
                    break
            outcomes[variant] = (entry, exit_price, abs(entry-stop), side)
        rows.append((signal, outcomes))
    return rows, len(m15)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--cache-dir", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--download", action="store_true")
    args = p.parse_args()
    args.cache_dir.mkdir(parents=True, exist_ok=True)
    result = dict(scope="exploratory_12_symbol_proxy", promotion=False,
        assumptions=["Yahoo chart range=5d interval=1m, regular session where provided",
        "M15 Supertrend 10/3; 60 M15 bars warmup; complete M15/M5 bars only",
        "Wait one M1 or M5 candle after M15 flip; aligned requires matching Supertrend 10/3",
        "Entry next minute open; fixed initial M15 stop, gap at next observed open; exit next M15 flip",
        "Missing signal-time minute or incomplete wait skipped; no filled missing bars",
        "10/20 bps round trip assumed; no spread, swap or tick execution; shorts hypothetical",
        "Short sample, Yahoo symbols differ from Exness; metals futures and indices are proxies",
        "Source response hashes identify snapshots; Yahoo rolling endpoint may change"],
        symbols={})
    for canonical, (ticker, note) in SYMBOLS.items():
        path = args.cache_dir / (ticker+".json")
        if args.download and not path.exists():
            url = ("https://query1.finance.yahoo.com/v8/finance/chart/" +
                   urllib.parse.quote(ticker, safe="") + "?range=5d&interval=1m")
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                path.write_bytes(r.read())
        raw, meta = load_chart(path)
        if meta.get("symbol") != ticker or not raw:
            raise ValueError("Unexpected ticker or empty data: "+ticker)
        rows, count = evaluate_sessions(raw)
        result["symbols"][canonical] = dict(source=ticker, note=note,
            sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
            start_ms=raw[0][0], end_ms=raw[-1][0]+MINUTE, m1_bars=len(raw), m15_bars=count,
            opportunities=len(rows),
            metrics={v: {str(c): metrics(rows, v, c) for c in (10, 20)} for v in VARIANTS})
    with args.out.open("x") as f:
        json.dump(result, f, indent=2, allow_nan=False)
        f.write("\n")


if __name__ == "__main__":
    main()

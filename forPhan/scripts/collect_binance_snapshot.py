#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Archive public Binance spot klines without resampling or filling gaps."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import gzip
import hashlib
import json
import math
from pathlib import Path
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import urlopen

BASE = "https://data-api.binance.vision/api/v3"
SYMBOLS = ("BTCUSDT", "ETHUSDT", "SOLUSDT")
INTERVALS = {"1m": 60000, "5m": 300000, "15m": 900000, "1h": 3600000,
             "4h": 14400000, "1d": 86400000, "1w": 604800000}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fetch(url):
    for attempt in range(4):
        try:
            with urlopen(url, timeout=45) as response:
                return response.read()
        except HTTPError as exc:
            if exc.code not in (429, 500, 502, 503, 504) or attempt == 3:
                raise
            delay = int(exc.headers.get("Retry-After", 2 ** attempt))
            if delay > 60:
                raise
        except URLError:
            if attempt == 3:
                raise
            delay = 2 ** attempt
        time.sleep(max(1, delay))


def inspect(raw, interval, as_of, cutoff):
    rows = json.loads(raw)
    step = INTERVALS[interval]
    if not isinstance(rows, list) or not rows:
        raise ValueError("Empty kline response")
    closed, post_cutoff, previous = 0, 0, None
    first = last_closed = None
    for row in rows:
        if not isinstance(row, list) or len(row) < 12:
            raise ValueError("Invalid kline schema")
        start, end = int(row[0]), int(row[6])
        o, h, l, c, volume = map(float, row[1:6])
        if (not all(map(math.isfinite, (o, h, l, c, volume))) or volume < 0
                or not 0 < l <= min(o, c) <= max(o, c) <= h
                or end != start + step - 1 or start >= as_of
                or (previous is not None and start != previous + step)):
            raise ValueError("Invalid or discontinuous kline")
        previous = start
        if end < as_of:
            if first is None:
                first = start
            closed += 1
            last_closed = start
            post_cutoff += start > cutoff
    if last_closed is None or as_of - (last_closed + step) >= step:
        raise ValueError("Stale kline response")
    return dict(response_bars=len(rows), closed_bars=closed, excluded_open_bars=len(rows)-closed,
                first_closed_open_ms=first, last_closed_open_ms=last_closed,
                closed_open_after_cutoff=post_cutoff)


def collect(symbol, interval, as_of, cutoff):
    query = urlencode(dict(symbol=symbol, interval=interval, endTime=as_of-1, limit=1000))
    url = f"{BASE}/klines?{query}"
    raw = fetch(url)
    stats = inspect(raw, interval, as_of, cutoff)
    compressed = gzip.compress(raw, mtime=0)
    name = f"{symbol}-{interval}.json.gz"
    return name, compressed, dict(symbol=symbol, interval=interval, url=url, file=name,
                                  payload_sha256=digest(raw), gzip_sha256=digest(compressed), **stats)


def audit(directory, plan):
    manifest_path = directory / "manifest.json"
    manifest = json.loads(manifest_path.read_text())
    if (manifest["scope"] != "binance_spot_raw_klines_research_only"
            or manifest["plan_sha256"] != digest(plan.read_bytes())):
        raise ValueError("Snapshot plan mismatch")
    cutoff = json.loads(plan.read_text())["cutoff_ms"]
    as_of = manifest["server_time_ms"]
    if manifest["cutoff_ms"] != cutoff or as_of <= cutoff:
        raise ValueError("Invalid snapshot cutoff")
    expected = {(s, i) for s in SYMBOLS for i in INTERVALS}
    seen, summaries = set(), []
    for entry in manifest["snapshots"]:
        symbol, interval = entry["symbol"], entry["interval"]
        if (symbol, interval) not in expected or (symbol, interval) in seen:
            raise ValueError("Unexpected or duplicate snapshot")
        seen.add((symbol, interval))
        name = f"{symbol}-{interval}.json.gz"
        query = urlencode(dict(symbol=symbol, interval=interval, endTime=as_of-1, limit=1000))
        if entry["file"] != name or entry["url"] != f"{BASE}/klines?{query}":
            raise ValueError("Snapshot source mismatch")
        compressed = (directory / name).read_bytes()
        raw = gzip.decompress(compressed)
        if digest(compressed) != entry["gzip_sha256"] or digest(raw) != entry["payload_sha256"]:
            raise ValueError("Snapshot hash mismatch")
        stats = inspect(raw, interval, as_of, cutoff)
        if any(entry[k] != v for k, v in stats.items()):
            raise ValueError("Snapshot statistics mismatch")
        summaries.append(dict(symbol=symbol, interval=interval, payload_sha256=digest(raw), **stats))
    if seen != expected:
        raise ValueError("Incomplete snapshot set")
    return dict(scope="binance_spot_raw_klines_research_only", manifest_sha256=digest(manifest_path.read_bytes()),
                plan_sha256=manifest["plan_sha256"], server_time_ms=as_of, cutoff_ms=cutoff,
                snapshots=summaries, release_eligible=False,
                limitations=manifest["limitations"])


def main():
    p = argparse.ArgumentParser()
    action = p.add_mutually_exclusive_group(required=True)
    action.add_argument("--out", type=Path, help="New snapshot directory")
    action.add_argument("--verify", type=Path, help="Verify an archived snapshot directory")
    p.add_argument("--summary-out", type=Path, help="New JSON summary path for verification")
    p.add_argument("--plan", type=Path, default=Path(__file__).resolve().parents[1] /
                   "kiem-thu/native-all-plan-20261218.json")
    args = p.parse_args()
    if args.verify:
        result = audit(args.verify, args.plan)
        if args.summary_out:
            with args.summary_out.open("x") as f:
                f.write(json.dumps(result, indent=2) + "\n")
        print(f"Verified {len(result['snapshots'])} Binance spot snapshots")
        return
    if args.summary_out:
        p.error("--summary-out requires --verify")
    if args.out.exists():
        p.error("Output directory already exists")
    cutoff = json.loads(args.plan.read_text())["cutoff_ms"]
    as_of = int(json.loads(fetch(BASE + "/time"))["serverTime"])
    if abs(as_of - int(time.time()*1000)) > 300000 or as_of <= cutoff:
        raise ValueError("Unexpected Binance server time")
    with ThreadPoolExecutor(max_workers=3) as pool:
        snapshots = list(pool.map(lambda x: collect(*x, as_of, cutoff),
                                  [(s, i) for s in SYMBOLS for i in INTERVALS]))
    args.out.mkdir(parents=True, exist_ok=False)
    entries = []
    for name, data, entry in snapshots:
        (args.out / name).write_bytes(data)
        entries.append(entry)
    manifest = dict(scope="binance_spot_raw_klines_research_only", server_time_ms=as_of,
                    cutoff_ms=cutoff, plan_sha256=digest(args.plan.read_bytes()), snapshots=entries,
                    limitations=["45m is not a native Binance interval and is not collected",
                                 "Open candles in raw responses must be excluded from analysis",
                                 "No TradingView signals or non-Binance feeds are included"])
    (args.out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"Archived {len(entries)} native Binance spot snapshots")


if __name__ == "__main__":
    main()

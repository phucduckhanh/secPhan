#!/usr/bin/env python3
# © 2026 @phucduckhanh · forPhan · Bảo lưu mọi quyền.
"""Download daily public Binance archives for the frozen December holdout."""
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta

import research_dynamic_tp as base
from download_binance_holdout import fetch, DEST

PROTOCOL = base.ROOT / "forPhan/nghien-cuu/holdout-dec-entry-protocol.json"
MANIFEST = base.ROOT / "forPhan/nghien-cuu/ket-qua/holdout-dec-entry-manifest.json"


def download(item):
    symbol, day = item
    name = f"{symbol}-1m-{day}.zip"
    url = f"https://data.binance.vision/data/spot/daily/klines/{symbol}/1m/{name}"
    expected = fetch(url+".CHECKSUM").decode().split()[0].lower()
    data = fetch(url)
    if len(expected) != 64 or hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"checksum mismatch {name}")
    path = DEST / name
    if path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"refusing to overwrite {name}")
    path.write_bytes(data)
    return dict(source="BINANCE_SPOT", symbol=symbol, interval="1m", month=day,
                url=url, sha256=expected, bytes=len(data))


def main():
    protocol = json.loads(PROTOCOL.read_text())
    start, end = map(date.fromisoformat, protocol["holdout_utc"])
    days = [(start+timedelta(days=i)).isoformat() for i in range((end-start).days)]
    DEST.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        archives = list(pool.map(download, [(s, d) for s in protocol["symbols"] for d in days]))
    manifest = dict(protocol_sha256=hashlib.sha256(PROTOCOL.read_bytes()).hexdigest(),
                    scope="research_holdout", archives=archives)
    for symbol in protocol["symbols"]:
        base.read_bars(symbol, manifest)
    MANIFEST.write_text(json.dumps(manifest, indent=2)+"\n")
    print(f"Verified {len(archives)} archives")


if __name__ == "__main__":
    main()

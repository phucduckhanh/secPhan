#!/usr/bin/env python3
# © 2026 @phucduckhanh · forPhan · Bảo lưu mọi quyền.
"""Fetch the predeclared Binance Spot monthly holdout and verify sidecar hashes."""
import argparse
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

import research_dynamic_tp as base

PROTOCOL = base.ROOT / "forPhan/nghien-cuu/holdout-202610-11-protocol.json"
MANIFEST = base.ROOT / "forPhan/nghien-cuu/ket-qua/holdout-202610-11-manifest.json"
DEST = base.ROOT / "du-lieu/binance/forphan-priority"


def fetch(url):
    with urllib.request.urlopen(url, timeout=60) as response:
        return response.read()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--protocol", type=Path, default=PROTOCOL)
    parser.add_argument("--manifest", type=Path, default=MANIFEST)
    args = parser.parse_args()
    protocol = json.loads(args.protocol.read_text())
    archives = []
    DEST.mkdir(parents=True, exist_ok=True)
    for symbol in protocol["candidates"]:
        for month in protocol["months"]:
            name = f"{symbol}-1m-{month}.zip"
            url = f"https://data.binance.vision/data/spot/monthly/klines/{symbol}/1m/{name}"
            expected = fetch(url+".CHECKSUM").decode().split()[0].lower()
            if len(expected) != 64 or any(c not in "0123456789abcdef" for c in expected):
                raise ValueError("invalid checksum")
            data = fetch(url)
            digest = hashlib.sha256(data).hexdigest()
            if digest != expected:
                raise ValueError(f"checksum mismatch: {name}")
            path = DEST / name
            if path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() != digest:
                raise ValueError(f"refusing to overwrite different archive: {name}")
            path.write_bytes(data)
            archives.append({"source": "BINANCE_SPOT", "symbol": symbol, "interval": "1m",
                             "month": month, "url": url, "sha256": digest, "bytes": len(data)})
            print(name, len(data), flush=True)
    manifest = {"scope": "research_holdout", "timestamp_unit": "microseconds_in_archive",
                "protocol_sha256": hashlib.sha256(args.protocol.read_bytes()).hexdigest(),
                "archives": archives}
    args.manifest.write_text(json.dumps(manifest, indent=2)+"\n")
    # Verify continuity, OHLC validity and archive hashes before accepting the manifest.
    for symbol in protocol["candidates"]:
        base.read_bars(symbol, manifest)
    print(args.manifest)


if __name__ == "__main__":
    main()

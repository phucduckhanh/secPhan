#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Compare archived Binance spot OHLC with overlapping native TradingView logs."""
import argparse
import gzip
import json
import math
from pathlib import Path

import collect_binance_snapshot as snapshot
import native_retrospective_walk_forward as wf

FRAMES = {"1m": "1", "5m": "5", "15m": "15", "1h": "60", "4h": "240",
          "1d": "1D", "1w": "1W"}


def compare(raw, tv, as_of):
    api = {int(r[0]): r for r in raw if int(r[6]) < as_of}
    shared = [r for r in tv if r["time"] in api]
    mismatches = dict(o=0, h=0, l=0, c=0, close_time=0)
    max_error = dict(o=0., h=0., l=0., c=0.)
    matched, differences = 0, []
    for row in shared:
        candle = api[row["time"]]
        fields = {}
        for key, value in zip(("o", "h", "l", "c"), map(float, candle[1:5])):
            error = abs(row[key] - value)
            max_error[key] = max(max_error[key], error)
            if not math.isclose(row[key], value, rel_tol=1e-10, abs_tol=1e-9):
                mismatches[key] += 1
                fields[key] = dict(tradingview=row[key], binance=value)
        if row["close_time"] != int(candle[6]) + 1:
            mismatches["close_time"] += 1
            fields["close_time"] = dict(tradingview=row["close_time"], binance=int(candle[6])+1)
        if fields:
            differences.append(dict(open_time=row["time"], fields=fields))
        else:
            matched += 1
    return dict(common_bars=len(shared), matched_bars=matched, mismatches=mismatches,
                max_absolute_price_error=max_error, differing_bars=differences,
                first_common_ms=shared[0]["time"] if shared else None,
                last_common_ms=shared[-1]["time"] if shared else None)


def run(directory):
    plan = wf.ROOT / "forPhan/kiem-thu/native-all-plan-20261218.json"
    snapshot.audit(directory, plan)
    manifest_path = directory / "manifest.json"
    manifest = json.loads(manifest_path.read_text())
    matrix = json.loads((wf.SHARED / "ma-tran-nghien-cuu.json").read_text())
    index = json.loads((wf.SHARED / "index.json").read_text())
    hashes = {r["file"]: r["sha256"] for r in index["reports"]}
    overlap_path = wf.SHARED / "doi-chieu" / wf.OVERLAP
    if wf.sha(overlap_path) != hashes[wf.OVERLAP]:
        raise ValueError("Overlap hash mismatch")
    overlap = json.loads(overlap_path.read_text())
    sources = {tag: wf.sha(path) for tag, path in wf.SOURCES.items()}
    if matrix["pine_sha256"] != sources or overlap["source_sha256"] != sources:
        raise ValueError("Stale Pine evidence")
    receipts = {(r["symbol"], r["timeframe"]): r for r in overlap["results"]}
    contexts = {(r["feed"], {"D": "1D", "W": "1W"}.get(r["frame"], r["frame"])): r
                for r in matrix["rows"]}
    results = []
    for entry in manifest["snapshots"]:
        key = "BINANCE:" + entry["symbol"], FRAMES[entry["interval"]]
        row = contexts[key]
        path = wf.SHARED / "doi-chieu" / row["native_pair_report"]
        if wf.sha(path) != hashes[path.name]:
            raise ValueError("Native report hash mismatch")
        report = json.loads(path.read_text())
        if report["source_sha256"] != sources or (report["symbol"], report["timeframe"]) != key:
            raise ValueError("Wrong native report")
        streams, provenance = wf.load_streams(row, report, receipts.get(key))
        raw = json.loads(gzip.decompress((directory / entry["file"]).read_bytes()))
        results.append(dict(symbol=key[0], timeframe=key[1], settings_provenance=provenance,
                            reference_sha256=wf.sha(path), payload_sha256=entry["payload_sha256"],
                            **compare(raw, streams["for"], manifest["server_time_ms"])))
    return dict(scope="historical_binance_tradingview_ohlc_overlap_only",
                snapshot_manifest_sha256=wf.sha(manifest_path), source_sha256=sources,
                script_sha256=wf.sha(Path(__file__)),
                price_tolerance=dict(relative=1e-10, absolute=1e-9), results=results,
                release_eligible=False, limitations=[
                    "Only overlapping historical candles are compared",
                    "No post-cutoff Pine signals or alert delivery are verified",
                    "45m and non-Binance feeds are outside this snapshot"])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--snapshot", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    result = run(args.snapshot)
    with args.out.open("x") as f:
        f.write(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print(f"Compared {len(result['results'])} historical contexts")


if __name__ == "__main__":
    main()

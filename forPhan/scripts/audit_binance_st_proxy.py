#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Compare a chart-only ST proxy to archived native entries, then describe fresh bars."""
import argparse
import gzip
import json
from pathlib import Path

import audit_binance_tv_overlap as overlap
import collect_binance_snapshot as snapshot
import native_retrospective_walk_forward as wf
from pilot_priority_st import supertrend
from tv_audit_capture import strong_move_metrics

WARMUP = 200
PARAMETERS = (10, 3.0)


def proxy_rows(raw):
    bars = [(int(r[0]), *map(float, r[1:6])) for r in raw]
    states = supertrend(bars, *PARAMETERS)
    rows = []
    for i, (t, o, h, l, c, _) in enumerate(bars):
        code = 0
        if i and states[i] and states[i-1] and states[i][0] != states[i-1][0]:
            code = 1 if states[i][0] == 1 else 2
        rows.append(dict(time=t, o=o, h=h, l=l, c=c, code=code))
    return rows


def parity(rows, native, differences):
    index = {r["time"]: i for i, r in enumerate(rows)}
    bad = {index[d["open_time"]] for d in differences if d["open_time"] in index}
    by_time = {r["time"]: r for r in rows}
    last_bad = -WARMUP
    allowed = set()
    for i, row in enumerate(rows):
        if i in bad:
            last_bad = i
        elif i >= WARMUP and i - last_bad > WARMUP:
            allowed.add(row["time"])
    common = [r for r in native if r["time"] in allowed and r["time"] in by_time]
    predicted = {(r["time"], by_time[r["time"]]["code"]) for r in common
                 if by_time[r["time"]]["code"]}
    actual = {(r["time"], r["code"] & 3) for r in common if r["code"] & 3}
    matched = predicted & actual
    return dict(common_bars=len(common), proxy_entries=len(predicted), native_entries=len(actual),
                exact_matches=len(matched), proxy_only=len(predicted-actual), native_only=len(actual-predicted),
                precision=len(matched)/len(predicted) if predicted else None,
                recall=len(matched)/len(actual) if actual else None,
                differences=[dict(time=t, direction=d, source="proxy") for t, d in sorted(predicted-actual)]
                    + [dict(time=t, direction=d, source="native") for t, d in sorted(actual-predicted)])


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
        raise ValueError("Settings overlap hash mismatch")
    settings = json.loads(overlap_path.read_text())
    sources = {k: wf.sha(p) for k, p in wf.SOURCES.items()}
    if matrix["pine_sha256"] != sources or settings["source_sha256"] != sources:
        raise ValueError("Stale sources")
    receipts = {(r["symbol"], r["timeframe"]): r for r in settings["results"]}
    contexts = {(r["feed"], {"D": "1D", "W": "1W"}.get(r["frame"], r["frame"])): r
                for r in matrix["rows"]}
    results = []
    for entry in manifest["snapshots"]:
        key = "BINANCE:" + entry["symbol"], overlap.FRAMES[entry["interval"]]
        if key[1] == "45":
            raise ValueError("Unexpected profile context")
        row = contexts[key]
        path = wf.SHARED / "doi-chieu" / row["native_pair_report"]
        if wf.sha(path) != hashes[path.name]:
            raise ValueError("Native report hash mismatch")
        report = json.loads(path.read_text())
        if report["source_sha256"] != sources or (report["symbol"], report["timeframe"]) != key:
            raise ValueError("Wrong native report")
        streams, provenance = wf.load_streams(row, report, receipts.get(key))
        raw = json.loads(gzip.decompress((directory / entry["file"]).read_bytes()))
        raw = [r for r in raw if int(r[6]) < manifest["server_time_ms"]]
        proxy = proxy_rows(raw)
        differences = overlap.compare(raw, streams["for"], manifest["server_time_ms"])["differing_bars"]
        fresh_start = next((i for i, r in enumerate(proxy) if r["time"] > manifest["cutoff_ms"]), len(proxy))
        fresh_signals = sum(bool(r["code"]) for r in proxy[fresh_start:])
        results.append(dict(symbol=key[0], timeframe=key[1], settings_provenance=provenance,
            payload_sha256=entry["payload_sha256"], native_reference_sha256=wf.sha(path),
            historical_parity=parity(proxy, streams["for"], differences),
            post_cutoff_proxy=dict(bars=len(proxy)-fresh_start, entries=fresh_signals,
                                   strong_moves=strong_move_metrics(proxy, fresh_start, len(proxy), 10))))
    summary = {k: sum(r["historical_parity"][k] for r in results)
               for k in ("common_bars", "proxy_entries", "native_entries", "exact_matches",
                         "proxy_only", "native_only")}
    return dict(scope="chart_only_st_proxy_not_native_pine", parameters=list(PARAMETERS), warmup_bars=WARMUP,
                snapshot_manifest_sha256=wf.sha(manifest_path), source_sha256=sources,
                script_sha256=wf.sha(Path(__file__)), summary=summary, results=results, release_eligible=False,
                limitations=["10/3 applies to these default Binance chart contexts",
                    "Proxy omits lower-timeframe exits, alerts and advisory events",
                    "Historical entry agreement does not verify Pine parity or execution",
                    "Post-cutoff results are proxy signals, not TradingView signals",
                    "Price mismatches and the following warmup are excluded from parity"])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--snapshot", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    result = run(args.snapshot)
    with args.out.open("x") as f:
        f.write(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print(f"Compared {len(result['results'])} chart-only proxy contexts")


if __name__ == "__main__":
    main()

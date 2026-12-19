#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Archive and explore 45m Binance spot candles from complete 15m bars."""
import argparse
import gzip
import json
from pathlib import Path
import time
from urllib.parse import urlencode

import collect_binance_snapshot as source
import research_snapshot_wf as common
import core_research_walk_forward as research


def collect(directory, plan):
    if directory.exists():
        raise ValueError("Output directory already exists")
    cutoff = json.loads(plan.read_text())["cutoff_ms"]
    now = int(json.loads(source.fetch(source.BASE + "/time"))["serverTime"])
    if abs(now - int(time.time()*1000)) > 300000 or now <= cutoff:
        raise ValueError("Invalid server time")
    payloads, entries = {}, []
    for symbol in source.SYMBOLS:
        end = now - 1
        combined = []
        pages = []
        for index in range(3):
            url = source.BASE + "/klines?" + urlencode(dict(symbol=symbol, interval="15m", endTime=end, limit=1000))
            raw = source.fetch(url)
            rows = json.loads(raw)
            if len(rows) != 1000:
                raise ValueError("Incomplete page")
            name = f"{symbol}-15m-{index}.json.gz"
            compressed = gzip.compress(raw, mtime=0)
            payloads[name] = compressed
            pages.append(dict(file=name, url=url, sha256=source.digest(compressed), raw_sha256=source.digest(raw)))
            combined = rows + combined
            end = int(rows[0][0]) - 1
        stats = source.inspect(json.dumps(combined).encode(), "15m", now, cutoff)
        entries.append(dict(symbol=symbol, pages=pages, stats=stats))
    directory.mkdir(parents=True)
    for name, data in payloads.items():
        (directory / name).write_bytes(data)
    manifest = dict(scope="binance_spot_15m_raw_pages", server_time_ms=now, cutoff_ms=cutoff,
                    plan_sha256=common.sha(plan), entries=entries)
    (directory / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")


def evaluate(directory, plan):
    manifest_path = directory / "manifest.json"
    m = json.loads(manifest_path.read_text())
    cutoff = json.loads(plan.read_text())["cutoff_ms"]
    if (m["scope"] != "binance_spot_15m_raw_pages" or m["plan_sha256"] != common.sha(plan)
            or m["cutoff_ms"] != cutoff or m["server_time_ms"] <= cutoff):
        raise ValueError("Manifest mismatch")
    if sorted(e["symbol"] for e in m["entries"]) != sorted(source.SYMBOLS):
        raise ValueError("Unexpected symbols")
    results = []
    for entry in m["entries"]:
        rows = []
        end = m["server_time_ms"] - 1
        if len(entry["pages"]) != 3:
            raise ValueError("Incomplete pages")
        for index, page in enumerate(entry["pages"]):
            name = f"{entry['symbol']}-15m-{index}.json.gz"
            url = source.BASE + "/klines?" + urlencode(dict(symbol=entry["symbol"], interval="15m", endTime=end, limit=1000))
            compressed = (directory / name).read_bytes()
            raw = gzip.decompress(compressed)
            if (page["file"] != name or page["url"] != url or source.digest(compressed) != page["sha256"]
                    or source.digest(raw) != page["raw_sha256"]):
                raise ValueError("Page provenance mismatch")
            part = json.loads(raw)
            if len(part) != 1000:
                raise ValueError("Incomplete page")
            rows = part + rows
            end = int(part[0][0]) - 1
        stats = source.inspect(json.dumps(rows).encode(), "15m", m["server_time_ms"], cutoff)
        if stats != entry["stats"]:
            raise ValueError("Statistics mismatch")
        closed = [(int(r[0]), *map(float, r[1:6])) for r in rows if int(r[6]) < m["server_time_ms"]]
        bars = common.to_45m(closed)
        length, factor = (14, 2.0) if entry["symbol"] == "ETHUSDT" else (10, 2.5)
        folds = research.evaluate(bars, length, factor, 10)
        results.append(dict(symbol=entry["symbol"], frame="45m", bars=len(bars),
                            first_ms=bars[0][0], last_ms=bars[-1][0], st_control=[length, factor], folds=folds))
    return dict(scope="exploratory_proxy_not_native_pine", promotion=False,
                manifest_sha256=common.sha(manifest_path), plan_sha256=common.sha(plan),
                script_sha256=common.sha(Path(__file__)),
                dependency_sha256={n: common.sha(Path(__file__).with_name(n)) for n in
                    ("collect_binance_snapshot.py", "research_snapshot_wf.py", "core_research_walk_forward.py",
                     "pilot_priority_st.py", "priority_coverage.py", "measure_priority_moves.py")},
                limits=["Previously viewed historical periods may overlap",
                        "Simplified Supertrend and breakout; not native secPhan or forPhan",
                        "Next-open fills and close-based exits; 5/10/20 bps assumed round-trip",
                        "No Exness costs, actual fills or intrabar stops"], results=results)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--snapshot", type=Path, required=True)
    p.add_argument("--plan", type=Path, required=True)
    p.add_argument("--collect", action="store_true")
    p.add_argument("--out", type=Path)
    a = p.parse_args()
    if a.collect:
        collect(a.snapshot, a.plan)
    else:
        if not a.out:
            p.error("--out required for evaluation")
        report = evaluate(a.snapshot, a.plan)
        with a.out.open("x") as f:
            f.write(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

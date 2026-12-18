#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Compare confirmed chart events across registered historical native pairs."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path

import compare_native_events as events
import native_retrospective_walk_forward as wf


def run():
    matrix_path = wf.SHARED / "ma-tran-nghien-cuu.json"
    matrix = json.loads(matrix_path.read_text())
    index = json.loads((wf.SHARED / "index.json").read_text())
    hashes = {r["file"]: r["sha256"] for r in index["reports"]}
    sources = {k: wf.sha(p) for k, p in wf.SOURCES.items()}
    if matrix["pine_sha256"] != sources:
        raise ValueError("Stale matrix")
    overlap_path = wf.SHARED / "doi-chieu" / wf.OVERLAP
    if wf.sha(overlap_path) != hashes[wf.OVERLAP]:
        raise ValueError("Stale overlap")
    overlap = json.loads(overlap_path.read_text())
    if overlap["source_sha256"] != sources:
        raise ValueError("Stale settings evidence")
    receipts = {(r["symbol"], r["timeframe"]): r for r in overlap["results"]}
    results = []
    for row in matrix["rows"]:
        name = row["native_pair_report"]
        if Path(name).name != name:
            raise ValueError("Invalid report name")
        path = wf.SHARED / "doi-chieu" / name
        if wf.sha(path) != hashes[name]:
            raise ValueError("Report hash mismatch")
        report = json.loads(path.read_text())
        key = row["feed"], {"D": "1D", "W": "1W"}.get(row["frame"], row["frame"])
        if report["source_sha256"] != sources or (report["symbol"], report["timeframe"]) != key:
            raise ValueError("Wrong native pair")
        streams, provenance = wf.load_streams(row, report, receipts.get(key))
        sec, candidate = streams["sec"], streams["for"]
        comparison = events.compare_rows(sec[events.WARMUP:], candidate[events.WARMUP:])
        delays = comparison.pop("matched_recorded_time_delta_ms")
        results.append(dict(symbol=key[0], timeframe=key[1], settings_provenance=provenance,
            reference_sha256=wf.sha(path), capture_sha256=report["capture_sha256"],
            scored_bars=max(0, len(sec)-events.WARMUP), events=comparison,
            closed_trades=events.compare_trades(sec[events.WARMUP:], candidate[events.WARMUP:]),
            matched_recorded_time_delta_ms=dict(count=len(delays), min=min(delays) if delays else None,
                                        max=max(delays) if delays else None,
                                        mean=sum(delays)/len(delays) if delays else None),
            metrics={k: events.score(v, events.WARMUP, len(v), 10) for k, v in streams.items()}))
    if len(results) != 96 or len({(r["symbol"], r["timeframe"]) for r in results}) != 96:
        raise ValueError("Expected 96 contexts")
    summary = {k: sum(r["events"][k] for r in results)
               for k in ("sec_entries", "for_entries", "sec_exits", "for_exits", "same_bar_direction")}
    summary.update(contexts=len(results), identical_event_contexts=sum(
        not r["events"]["differing_event_bars"] for r in results),
        differing_event_bars=sum(len(r["events"]["differing_event_bars"]) for r in results))
    summary["closed_trades"] = {k: sum(r["closed_trades"][k] for r in results) for k in
        ("sec_closed", "for_closed", "paired_closed", "identical_closed", "sec_only_closed", "for_only_closed")}
    for field, keys in (("candidate_exit_timing", ("earlier", "later", "same")),
                        ("candidate_exit_price", ("better", "worse", "same"))):
        summary[field] = {k: sum(r["closed_trades"][field][k] for r in results) for k in keys}
    expectancy = Counter()
    for row in results:
        a, b = (row["metrics"][k]["trade"]["expectancy_r"] for k in ("sec", "for"))
        label = ("unavailable" if a is None or b is None else
                 "same" if math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9) else
                 "for_higher" if b > a else "sec_higher")
        expectancy[label] += 1
    summary["expectancy_contexts"] = dict(expectancy)
    return dict(scope="historical_native_chart_events", source_sha256=sources,
                matrix_sha256=wf.sha(matrix_path), script_sha256=wf.sha(Path(__file__)),
                warmup_bars=events.WARMUP, cost_bps_assumed_round_trip=10,
                summary=summary, results=results, release_eligible=False,
                limitations=["Historical chart-bar events; no untouched OOS claim",
                    "17 contexts have settings verified only on the overlapping window",
                    "Event equality does not establish identical internal calculations",
                    "On reversal bars, recorded event_time can refer to the exit, not the entry",
                    "Costs assumed; live alerts, fills and lower-timeframe parity unverified"])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    result = run()
    with args.out.open("x") as f:
        f.write(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print(json.dumps(result["summary"]))


if __name__ == "__main__":
    main()

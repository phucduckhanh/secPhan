#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Retrospective sequential comparison of archived native streams. Never promotes."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path

from native_entry_filter_research import score
from native_window_pairs import common_window
from tv_audit_capture import SOURCES, align, read_capture, sha
from native_settings_fast_probe import verify

ROOT = Path(__file__).resolve().parents[2]
SHARED = ROOT / "nghien-cuu-chung"
ARCHIVE = ROOT / "forPhan/kiem-thu/native-captures-local"
OVERLAP = "forphan-settings-overlap-20261218.json"
COST = 10


def windows(n):
    for cut in (60, 70, 80, 90):
        train_end, val_end, test_end = (n * p // 100 for p in (cut-10, cut, cut+10))
        if 200 < train_end < val_end < test_end <= n:
            yield (200, train_end), (train_end, val_end), (val_end, test_end)


def selection(train, validation):
    a, b = validation["sec"], validation["for"]
    if min(train[k]["trade"]["trades"] for k in ("sec", "for")) < 10:
        return "sec", "insufficient_training_trades"
    if min(a["trade"]["trades"], b["trade"]["trades"]) < 5:
        return "sec", "insufficient_validation_trades"
    if any(s["trade"]["invalid_entries"] for s in (*train.values(), *validation.values())):
        return "sec", "invalid_entry_risk"
    if b["trade"]["expectancy_r"] <= 0 or b["trade"]["expectancy_r"] <= a["trade"]["expectancy_r"]:
        return "sec", "expectancy_not_above_sec"
    if b["trade"]["drawdown_r"] > 1.1 * a["trade"]["drawdown_r"]:
        return "sec", "drawdown_above_limit"
    for key in ("precision", "recall"):
        x, y = a["signals"][key], b["signals"][key]
        if x is None or y is None or y < x - .05:
            return "sec", key + "_below_limit_or_unavailable"
    return "for", "validation_criteria_met"


def select(train, validation):
    return selection(train, validation)[0]


def returns(rows, lo, hi, cost):
    """Closed R values with the same boundary convention as trade_metrics."""
    position, out = None, []
    for row in rows[lo:hi]:
        if row["code"] & 4:
            if position is not None and row["exit"] is not None:
                side, entry, risk = position
                out.append(((row["exit"]-entry)*side - entry*cost/10000)/risk)
            position = None
        if row["code"] & 3:
            side = 1 if row["code"] & 1 else -1
            entry, stop = row["entry"], row["stop"]
            if entry is not None and stop is not None and (entry-stop)*side > 0:
                position = side, entry, (entry-stop)*side
    return out


def pooled(parts):
    rs = [r for part in parts for r in part["returns"]]
    signals = [part["score"]["signals"] for part in parts]
    n = sum(s["signals"] for s in signals)
    moves = sum(s["strong_moves"] for s in signals)
    matched = sum(s["matched"] for s in signals)
    latency = sum(s["matched"] * s["mean_latency_bars"] for s in signals
                  if s["mean_latency_bars"] is not None)
    wins, losses = sum(max(r, 0) for r in rs), sum(max(-r, 0) for r in rs)
    equity = peak = dd = 0
    for r in rs:
        equity += r
        peak = max(peak, equity)
        dd = max(dd, peak-equity)
    return dict(trades=len(rs), expectancy_r=sum(rs)/len(rs) if rs else None,
                pf=wins/losses if losses else None, drawdown_r=dd,
                signals=n, strong_moves=moves, matched=matched, missed=moves-matched,
                precision=matched/n if n else None, recall=matched/moves if moves else None,
                mean_latency_bars=latency/matched if matched else None)


def evaluate(streams):
    align(streams["sec"], streams["for"])
    folds, parts = [], {k: [] for k in ("sec", "for", "selected")}
    for train, val, oos in windows(len(streams["sec"])):
        train_scores = {k: score(rows, *train, COST) for k, rows in streams.items()}
        val_scores = {k: score(rows, *val, COST) for k, rows in streams.items()}
        chosen, reason = selection(train_scores, val_scores)
        scores = {k: score(rows, *oos, COST) for k, rows in streams.items()}
        for tag, engine in (("sec", "sec"), ("for", "for"), ("selected", chosen)):
            rs = returns(streams[engine], *oos, COST)
            t = scores[engine]["trade"]
            if len(rs) != t["trades"] or (rs and not math.isclose(sum(rs)/len(rs), t["expectancy_r"], abs_tol=1e-9)):
                raise ValueError("Trade ledger mismatch")
            parts[tag].append(dict(returns=rs, score=scores[engine]))
        folds.append(dict(train=train, validation=val, oos=oos, selected=chosen, selection_reason=reason,
                          oos_start=streams["sec"][oos[0]]["time"],
                          oos_end=streams["sec"][oos[1]-1]["time"],
                          validation_metrics=val_scores, oos_metrics=scores))
    return dict(folds=folds, pooled_oos={k: pooled(v) for k, v in parts.items()},
                sufficient_windows=len(folds) >= 3, default_eligible=False)


def load_streams(row, report, overlap):
    def archive(tag, digest):
        path = ARCHIVE / f"{tag}-{digest}.csv"
        if sha(path) != digest:
            raise ValueError("Archive hash mismatch")
        return path

    original = {tag: archive(tag, report["capture_sha256"][tag]) for tag in ("sec", "for")}
    old, _ = common_window(*(read_capture(original[tag], tag) for tag in ("sec", "for")))
    if report.get("settings_receipt_verified") is True:
        for tag in ("sec", "for"):
            verify(original[tag], tag)
        return dict(zip(("sec", "for"), old)), "full_receipt"
    if overlap is None or overlap["reference_sha256"] != sha(SHARED / "doi-chieu" / row["native_pair_report"]):
        raise ValueError("Missing overlap receipt")
    newer = {tag: archive(tag, overlap["capture_sha256"][tag]) for tag in ("sec", "for")}
    for tag in ("sec", "for"):
        verify(newer[tag], tag)
    fresh, _ = common_window(*(read_capture(newer[tag], tag) for tag in ("sec", "for")))
    aligned, _ = common_window(old[0], fresh[0])
    shared = [r["time"] for r in aligned[0]]
    selected = []
    for before, after in zip(old, fresh):
        a, b = ({r["time"]: r for r in seq} for seq in (before, after))
        if any(a[t] != b[t] for t in shared):
            raise ValueError("Settings overlap differs")
        selected.append([a[t] for t in shared])
    return dict(zip(("sec", "for"), selected)), "receipt_overlap_only"


def run():
    sources = {tag: sha(path) for tag, path in SOURCES.items()}
    index = json.loads((SHARED / "index.json").read_text())
    hashes = {r["file"]: r["sha256"] for r in index["reports"]}
    matrix = json.loads((SHARED / "ma-tran-nghien-cuu.json").read_text())
    if matrix["pine_sha256"] != sources:
        raise ValueError("Stale matrix")
    overlap_path = SHARED / "doi-chieu" / OVERLAP
    if sha(overlap_path) != hashes[OVERLAP]:
        raise ValueError("Overlap report hash mismatch")
    overlap = json.loads(overlap_path.read_text())
    if overlap["source_sha256"] != sources:
        raise ValueError("Stale overlap report")
    overlaps = {(r["symbol"], r["timeframe"]): r for r in overlap["results"]}
    results = []
    for row in matrix["rows"]:
        name = row["native_pair_report"]
        if Path(name).name != name:
            raise ValueError("Invalid report name")
        path = SHARED / "doi-chieu" / name
        if sha(path) != hashes[name]:
            raise ValueError("Report hash mismatch")
        report = json.loads(path.read_text())
        key = row["feed"], {"D": "1D", "W": "1W"}.get(row["frame"], row["frame"])
        if report["source_sha256"] != sources or (report["symbol"], report["timeframe"]) != key:
            raise ValueError("Stale or mismatched report")
        streams, provenance = load_streams(row, report, overlaps.get(key))
        results.append(dict(symbol=key[0], timeframe=key[1], bars=len(streams["sec"]),
                            first_time=streams["sec"][0]["time"], last_time=streams["sec"][-1]["time"],
                            reference_sha256=sha(path), capture_sha256=report["capture_sha256"],
                            settings_overlap_capture_sha256=(overlaps[key]["capture_sha256"]
                                if provenance == "receipt_overlap_only" else None),
                            settings_provenance=provenance, **evaluate(streams)))
    if len(results) != 96 or len({(r["symbol"], r["timeframe"]) for r in results}) != 96:
        raise ValueError("Expected 96 unique contexts")
    comparable = [r for r in results if all(r["pooled_oos"][k]["expectancy_r"] is not None
                                             for k in ("sec", "for"))]
    summary = dict(contexts=len(results), sufficient_windows=sum(r["sufficient_windows"] for r in results),
                   comparable_expectancy=len(comparable),
                   for_above_sec_expectancy=sum(r["pooled_oos"]["for"]["expectancy_r"] >
                                                r["pooled_oos"]["sec"]["expectancy_r"] for r in comparable),
                   selected_for_folds=sum(f["selected"] == "for" for r in results for f in r["folds"]),
                   total_folds=sum(len(r["folds"]) for r in results))
    summary["selection_reasons"] = dict(sorted(Counter(f["selection_reason"] for r in results
                                                        for f in r["folds"]).items()))
    return dict(scope="retrospective_native_sequential_research_only", source_sha256=sources,
                matrix_sha256=sha(SHARED / "ma-tran-nghien-cuu.json"), cost_bps_round_trip=COST,
                script_sha256=sha(Path(__file__)), overlap_sha256=sha(overlap_path),
                summary=summary, results=results, default=None, release_eligible=False,
                limitations=["Historical samples were already inspected; OOS windows are retrospective",
                             "Selection compares fixed engines, not three advisory modes",
                             "Each window starts flat; trades spanning boundaries are excluded",
                             "Costs are assumed and no broker execution is verified"])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    result = run()
    with args.out.open("x") as f:
        f.write(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print(f"Reviewed {len(result['results'])} historical contexts; no promotion")


if __name__ == "__main__":
    main()

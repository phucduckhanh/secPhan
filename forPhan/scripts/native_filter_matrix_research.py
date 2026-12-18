#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Retrospective causal filter experiments on archived native entry streams."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path

import native_entry_filter_research as filters
import native_retrospective_walk_forward as wf
from tv_audit_capture import SOURCES


def rejection(name, train, validation):
    candidate = validation[name]
    if train[name]["trade"]["trades"] < 10:
        return "insufficient_training_trades"
    if any(validation[k]["trade"]["trades"] < 5 for k in (name, "for", "sec")):
        return "insufficient_validation_trades"
    if candidate["trade"]["invalid_entries"]:
        return "invalid_entry_risk"
    expectancy = candidate["trade"]["expectancy_r"]
    if expectancy is None or expectancy <= 0:
        return "nonpositive_expectancy"
    for key in ("for", "sec"):
        base = validation[key]
        if base["trade"]["expectancy_r"] is None or expectancy <= base["trade"]["expectancy_r"]:
            return "expectancy_not_above_" + key
        if candidate["trade"]["drawdown_r"] > 1.1 * base["trade"]["drawdown_r"]:
            return "drawdown_above_" + key
        for metric in ("precision", "recall"):
            a, b = base["signals"][metric], candidate["signals"][metric]
            if a is None or b is None or b < a - .05:
                return metric + "_below_limit_or_unavailable_" + key
    return "eligible"


def choose(train, validation):
    eligible = [name for name in filters.VARIANTS[1:] if rejection(name, train, validation) == "eligible"]
    return max(eligible, key=lambda k: validation[k]["trade"]["expectancy_r"]) if eligible else "for"


def meets_historical_thresholds(candidate, baseline, folds):
    if folds < 3 or min(candidate["trades"], baseline["trades"]) < 30:
        return False
    a, b = candidate["expectancy_r"], baseline["expectancy_r"]
    if a is None or b is None or a <= max(0, b):
        return False
    if candidate["drawdown_r"] > 1.1 * baseline["drawdown_r"]:
        return False
    return all(candidate[k] is not None and baseline[k] is not None
               and candidate[k] >= baseline[k] - .05 for k in ("precision", "recall"))


def evaluate(streams):
    feature = filters.features(streams["for"])
    series = {"sec": streams["sec"], "for": streams["for"]}
    series.update({name: filters.filtered_rows(streams["for"], name, feature)
                   for name in filters.VARIANTS[1:]})
    parts = {name: [] for name in (*series, "selected")}
    folds = []
    for train, validation, oos in wf.windows(len(streams["sec"])):
        train_scores = {k: filters.score(rows, *train, wf.COST) for k, rows in series.items()}
        val_scores = {k: filters.score(rows, *validation, wf.COST) for k, rows in series.items()}
        selected = choose(train_scores, val_scores)
        reasons = {name: rejection(name, train_scores, val_scores) for name in filters.VARIANTS[1:]}
        oos_scores = {k: filters.score(rows, *oos, wf.COST) for k, rows in series.items()}
        for name in parts:
            engine = selected if name == "selected" else name
            rs = wf.returns(series[engine], *oos, wf.COST)
            trade = oos_scores[engine]["trade"]
            if (len(rs) != trade["trades"] or
                    (rs and not math.isclose(sum(rs)/len(rs), trade["expectancy_r"], abs_tol=1e-9))):
                raise ValueError("Trade ledger mismatch")
            parts[name].append(dict(returns=rs, score=oos_scores[engine]))
        folds.append(dict(train=train, validation=validation, oos=oos, selected=selected,
                          candidate_decisions=reasons,
                          oos_start=streams["sec"][oos[0]]["time"],
                          oos_end=streams["sec"][oos[1]-1]["time"],
                          training_trades={k: v["trade"]["trades"] for k, v in train_scores.items()},
                          validation_metrics=val_scores, oos_metrics=oos_scores))
    return dict(folds=folds, pooled_oos={k: wf.pooled(v) for k, v in parts.items()},
                sufficient_windows=len(folds) >= 3)


def run():
    sources = {tag: wf.sha(path) for tag, path in SOURCES.items()}
    index = json.loads((wf.SHARED / "index.json").read_text())
    hashes = {r["file"]: r["sha256"] for r in index["reports"]}
    matrix_path = wf.SHARED / "ma-tran-nghien-cuu.json"
    matrix = json.loads(matrix_path.read_text())
    if matrix["pine_sha256"] != sources:
        raise ValueError("Stale matrix")
    overlap_path = wf.SHARED / "doi-chieu" / wf.OVERLAP
    if wf.sha(overlap_path) != hashes[wf.OVERLAP]:
        raise ValueError("Overlap hash mismatch")
    overlap = json.loads(overlap_path.read_text())
    if overlap["source_sha256"] != sources:
        raise ValueError("Stale overlap")
    overlaps = {(r["symbol"], r["timeframe"]): r for r in overlap["results"]}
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
            raise ValueError("Stale or mismatched report")
        streams, provenance = wf.load_streams(row, report, overlaps.get(key))
        results.append(dict(symbol=key[0], timeframe=key[1], bars=len(streams["sec"]),
                            reference_sha256=wf.sha(path), settings_provenance=provenance,
                            **evaluate(streams)))
    if len(results) != 96 or len({(r["symbol"], r["timeframe"]) for r in results}) != 96:
        raise ValueError("Expected 96 unique contexts")
    choices = Counter(f["selected"] for r in results for f in r["folds"])
    decisions = {name: dict(Counter(f["candidate_decisions"][name] for r in results for f in r["folds"]))
                 for name in filters.VARIANTS[1:]}
    comparisons = {}
    for variant in filters.VARIANTS:
        key = "for" if variant == filters.BASE else variant
        pairs = [(r["pooled_oos"][key], r["pooled_oos"]["for"]) for r in results]
        comparable = [(a, b) for a, b in pairs if a["expectancy_r"] is not None
                      and b["expectancy_r"] is not None]
        comparisons[variant] = dict(comparable=len(comparable),
            higher_expectancy=sum(a["expectancy_r"] > b["expectancy_r"] for a, b in comparable),
            lower_expectancy=sum(a["expectancy_r"] < b["expectancy_r"] for a, b in comparable),
            meets_historical_thresholds=sum(meets_historical_thresholds(a, b, len(r["folds"]))
                                            for r, (a, b) in zip(results, pairs)))
    return dict(scope="historical_native_entry_filter_counterfactual", source_sha256=sources,
                matrix_sha256=wf.sha(matrix_path), overlap_sha256=wf.sha(overlap_path),
                script_sha256=wf.sha(Path(__file__)), cost_bps_round_trip=wf.COST,
                rules=dict(adx=20, efficiency_period=10, efficiency_threshold=.30,
                           minimum_training_trades=10, minimum_validation_trades=5,
                           max_drawdown_ratio=1.1, max_signal_drop=.05),
                summary=dict(contexts=len(results), selections=dict(choices), candidate_decisions=decisions,
                             comparisons=comparisons),
                results=results, release_eligible=False, default=None,
                limitations=["Historical data was previously inspected",
                    "Filters reject captured entries and inherit original exits",
                    "No new entries are generated while the original engine held a position",
                    "This is not native Pine parity for a modified strategy",
                    "Trades crossing window boundaries are excluded; costs are assumed"])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    result = run()
    with args.out.open("x") as f:
        f.write(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print(json.dumps(result["summary"], ensure_ascii=False))


if __name__ == "__main__":
    main()

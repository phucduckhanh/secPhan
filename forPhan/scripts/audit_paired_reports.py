#!/usr/bin/env python3
"""Summarize saved paired Pine reports without promoting a default."""
import argparse
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPORTS = ROOT / "nghien-cuu-chung/doi-chieu"
SCOPE = "RESEARCH_ONLY_chart_bar_Pine_logs_fixed_settings"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def summarize(folds, engine):
    trades = sum(f[engine]["trades"] for f in folds)
    net = sum(f[engine]["trades"] * f[engine]["expectancy_r"]
              for f in folds if f[engine]["trades"])
    strong_key = "sec" if engine == "sec" else "for"
    strong = [f["strong_moves"][strong_key] for f in folds]
    signals = sum(m["signals"] for m in strong)
    moves = sum(m["strong_moves"] for m in strong)
    matched = sum(m["matched"] for m in strong)
    return dict(trades=trades, expectancy_r=net/trades if trades else None,
                max_fold_drawdown_r=max(f[engine]["drawdown_r"] for f in folds),
                signals=signals, strong_moves=moves, matched=matched, missed=moves-matched,
                precision=matched/signals if signals else None,
                recall=matched/moves if moves else None)


def audit():
    sources = {k: sha(ROOT / p) for k, p in
               (("sec", "secPhan/tradingview/secPhan.pine"),
                ("for", "forPhan/tradingview/forPhan.pine"))}
    index = json.loads((ROOT / "nghien-cuu-chung/index.json").read_text())
    entries = {e["file"]: e["sha256"] for e in index["reports"]}
    results, contexts, stale = [], set(), []
    for path in sorted(REPORTS.glob("tv-pine-*.json")):
        report = json.loads(path.read_text())
        if report.get("scope") != SCOPE:
            continue
        if sha(path) != entries.get(path.name):
            raise ValueError("Report hash changed: " + path.name)
        if report["source_sha256"] != sources:
            stale.append(path.name)
            continue
        context = report["symbol"], report["timeframe"]
        if context in contexts:
            raise ValueError("Duplicate context")
        contexts.add(context)
        folds = report["folds"]
        previous = -1
        for f in folds:
            lo, hi = f["oos"]
            if not (0 <= lo < hi <= report["bars"] and lo >= previous):
                raise ValueError("Invalid OOS windows: " + path.name)
            previous = hi
        if not folds:
            raise ValueError("Missing windows")
        sec, candidate = summarize(folds, "sec"), summarize(folds, "forphan")
        results.append(dict(symbol=context[0], timeframe=context[1], report=path.name,
                            report_sha256=sha(path), folds=len(folds), secPhan=sec,
                            forPhan=candidate, default_eligible=False,
                            reason="Fixed settings on previously inspected chart samples; no untouched promotion evidence"))
    if not results and not stale:
        raise ValueError("No paired Pine reports")
    return dict(scope="research_only_paired_fixed_settings", source_sha256=sources,
                results=results, stale_reports=stale, default=None,
                limits=["OOS windows are retrospective and settings were fixed",
                        "Drawdown is the maximum within a fold, not pooled drawdown",
                        "Mode changes advisories; confirmed trades remain independent of mode",
                        "No broker execution or verified costs; no release receipt"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.write_text(json.dumps(audit(), ensure_ascii=False, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

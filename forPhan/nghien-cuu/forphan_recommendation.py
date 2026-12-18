"""Fail-closed mode recommendation for forPhan research outputs.

The recommendation is intentionally conservative: a mode is not eligible for
the default unless every context has positive OOS expectancy, acceptable draw-
down, and a measured comparison against secPhan. Proxy results are useful for
diagnostics but can never satisfy the comparison requirement.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class ContextResult:
    context: str
    mode: str
    oos_expectancy_r: float
    oos_profit_factor: float
    oos_drawdown_r: float
    comparison_measured: bool
    beats_secphan: bool
    proxy_only: bool = True


def recommend(contexts: Iterable[ContextResult], max_drawdown_r: float = 8.0) -> dict:
    rows = list(contexts)
    if not rows:
        return {"default": None, "ready": False, "reason": "no_contexts"}
    modes = sorted({row.mode for row in rows})
    eligible = []
    for mode in modes:
        selected = [row for row in rows if row.mode == mode]
        if len(selected) != len(rows):
            continue
        if any(row.proxy_only or not row.comparison_measured or not row.beats_secphan for row in selected):
            continue
        if any(row.oos_expectancy_r <= 0 or row.oos_profit_factor <= 1 or row.oos_drawdown_r > max_drawdown_r for row in selected):
            continue
        eligible.append((sum(row.oos_expectancy_r for row in selected), mode))
    if not eligible:
        return {"default": None, "ready": False,
                "reason": "no_mode_passes_all_contexts_and_secphan_comparison"}
    return {"default": max(eligible)[1], "ready": True,
            "reason": "positive_oos_and_measured_secphan_outperformance"}


if __name__ == "__main__":
    print("No default: comparison and non-proxy OOS receipts are required.")

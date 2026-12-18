# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Canonical records for fair secPhan/forPhan evaluation."""
from typing import Optional

from dataclasses import dataclass


@dataclass(frozen=True)
class DatasetSpec:
    feed: str
    symbol: str
    timeframe: str
    start: str
    end: str
    warmup_bars: int = 250
    fee_bps: float = 0.0
    slippage_bps: float = 0.0


@dataclass(frozen=True)
class SignalRecord:
    version: str
    engine: str
    spec: DatasetSpec
    event_id: str
    event_type: str
    direction: int
    bar_time: int
    price: float


def compatible(a: SignalRecord, b: SignalRecord) -> bool:
    return a.spec == b.spec and a.direction in (-1, 1) and b.direction in (-1, 1)


def event_group(row):
    return "ENTRY" if row.event_type in {"CONFIRMED_ENTRY", "EARLY_ENTRY", "RE_ENTRY"} else row.event_type


def compare_signals(baseline: list[SignalRecord], candidate: list[SignalRecord], tolerance_bars: int = 1, *, bar_times: Optional[list[int]] = None) -> dict[str, float]:
    """Compare candidate timing against baseline under one canonical dataset.

    With bar_times, bar_time is a timestamp in the supplied chart calendar.
    Without it, bar_time must be a zero-based chart bar index. Matching uses
    chart bars, including across session gaps. Profitability needs trade evaluation.
    """
    rows = baseline + candidate
    if tolerance_bars < 0 or any(not compatible(rows[0], r) for r in rows):
        raise ValueError("signals must use the same dataset spec")
    if any(type(r.bar_time) is not int or r.bar_time < 0 for r in rows):
        raise ValueError("signal times must be nonnegative integers")
    if bar_times is not None:
        if (not bar_times or any(type(t) is not int or t < 0 for t in bar_times)
                or any(a >= b for a, b in zip(bar_times, bar_times[1:]))):
            raise ValueError("bar calendar must be strictly increasing")
        indices = {t: i for i, t in enumerate(bar_times)}
        if any(r.bar_time not in indices for r in rows):
            raise ValueError("signal time missing from chart calendar")
    else:
        if any(r.bar_time >= 100_000_000_000 for r in rows):
            raise ValueError("timestamp-like values require a chart calendar")
        indices = {r.bar_time: r.bar_time for r in rows}
    used = set()
    matched = 0
    earlier = 0
    added = 0
    for row in sorted(candidate, key=lambda r: (r.bar_time, r.event_id)):
        options = [
            (abs(indices[row.bar_time] - indices[base.bar_time]), indices[base.bar_time], i, base)
            for i, base in enumerate(baseline)
            if i not in used and row.direction == base.direction and event_group(row) == event_group(base)
        ]
        if not options:
            added += 1
            continue
        distance, _, index, base = min(options)
        if distance <= tolerance_bars:
            used.add(index)
            matched += 1
            if row.bar_time < base.bar_time:
                earlier += 1
        else:
            added += 1
    return {
        "baseline_signals": float(len(baseline)),
        "candidate_signals": float(len(candidate)),
        "matched": float(matched),
        "candidate_earlier": float(earlier),
        "candidate_added": float(added),
        "baseline_unmatched": float(len(baseline) - matched),
    }

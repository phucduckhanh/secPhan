"""Canonical records for fair secPhan/forPhan evaluation."""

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


def compare_signals(baseline: list[SignalRecord], candidate: list[SignalRecord], tolerance_bars: int = 1) -> dict[str, float]:
    """Compare candidate timing against baseline under one canonical dataset.

    Records are matched once by direction and nearest bar time. This measures
    timing/coverage only; profitability still requires the trade evaluator.
    """
    rows = baseline + candidate
    if tolerance_bars < 0 or any(not compatible(rows[0], r) for r in rows):
        raise ValueError("signals must use the same dataset spec")
    used = set()
    matched = 0
    earlier = 0
    added = 0
    for row in candidate:
        options = [
            (abs(row.bar_time - base.bar_time), i, base)
            for i, base in enumerate(baseline)
            if i not in used and row.direction == base.direction and event_group(row) == event_group(base)
        ]
        if not options:
            added += 1
            continue
        distance, index, base = min(options)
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

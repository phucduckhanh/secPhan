"""Numerical reference model for the forPhan risk design.

This mirrors the Pine research formulas without changing secPhan behavior.
It is deliberately small so walk-forward research can replace parameters
without touching the indicator.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class RiskProfile:
    sl_atr: float
    trail_atr: float
    min_risk_atr: float


PROFILES = {
    0: RiskProfile(1.8, 2.2, 0.8),  # metals
    1: RiskProfile(2.4, 2.8, 1.0),  # crypto
    2: RiskProfile(1.6, 1.8, 0.7),  # US/index
    3: RiskProfile(1.5, 1.7, 0.7),  # VN stocks
    4: RiskProfile(1.8, 2.1, 0.8),  # FX/CFD/other
}


def simulated_sl(group: int, direction: int, entry: float, supertrend: float,
                 swing: float, atr: float) -> float:
    p = PROFILES[group]
    structure = min(supertrend, swing) if direction == 1 else max(supertrend, swing)
    guard = entry - direction * max(p.sl_atr * atr, p.min_risk_atr * atr)
    return min(structure, guard) if direction == 1 else max(structure, guard)


def tp_max(direction: int, entry: float, atr: float, bb_edge: float,
           extreme52: float, tick: float) -> float:
    structural = max(bb_edge, extreme52) if direction == 1 else min(bb_edge, extreme52)
    fallback = entry + direction * max(3.0 * atr, tick)
    return fallback if (direction * (structural - entry) <= 0) else structural


def tp_ladder(group: int, direction: int, entry: float, target: float) -> tuple[float, float, float]:
    r1 = 0.25 if group == 1 else 0.35 if group == 2 else 0.30
    r2 = 0.60 if group == 1 else 0.70 if group == 2 else 0.65
    span = (target - entry) * direction
    return (entry + direction * span * r1,
            entry + direction * span * r2,
            target)


def trailing(group: int, direction: int, entry: float, best: float,
             atr: float, tp1: float, momentum_strong: bool) -> tuple[bool, float]:
    p = PROFILES[group]
    mult = p.trail_atr if momentum_strong else p.trail_atr * 0.8
    active = direction * (best - tp1) >= 0
    raw = best - direction * mult * atr
    protected = max(entry, raw) if direction == 1 else min(entry, raw)
    return active, protected


def monotonic_update(direction: int, old_sl: float, candidate_sl: float,
                     old_tp: float, candidate_tp: float) -> tuple[float, float]:
    """Accept only updates that reduce risk and expand profit potential."""
    if direction == 1:
        return max(old_sl, candidate_sl), max(old_tp, candidate_tp)
    return min(old_sl, candidate_sl), min(old_tp, candidate_tp)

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

"""Dependency-free evaluation primitives for secPhan/forPhan comparisons."""

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class TradeResult:
    r: float
    strong_move_captured: bool = False
    mfe_r: float = 0.0
    mae_r: float = 0.0
    signal_latency_bars: float = 0.0
    strong_move_missed: bool = False


def evaluate(trades: Iterable[TradeResult]) -> dict[str, float]:
    rows = list(trades)
    wins = [x.r for x in rows if x.r > 0]
    losses = [-x.r for x in rows if x.r < 0]
    equity = peak = drawdown = 0.0
    for row in rows:
        equity += row.r
        peak = max(peak, equity)
        drawdown = max(drawdown, peak - equity)
    gross_loss = sum(losses)
    return {
        "trades": float(len(rows)),
        "win_rate": len(wins) / len(rows) if rows else 0.0,
        "expectancy_r": sum(x.r for x in rows) / len(rows) if rows else 0.0,
        "profit_factor": sum(wins) / gross_loss if gross_loss else (float("inf") if wins else 0.0),
        "max_drawdown_r": drawdown,
        "strong_move_recall": sum(x.strong_move_captured for x in rows) / len(rows) if rows else 0.0,
        "avg_mfe_r": sum(x.mfe_r for x in rows) / len(rows) if rows else 0.0,
        "avg_mae_r": sum(x.mae_r for x in rows) / len(rows) if rows else 0.0,
        "avg_signal_latency_bars": sum(x.signal_latency_bars for x in rows) / len(rows) if rows else 0.0,
        "strong_moves_missed": float(sum(x.strong_move_missed for x in rows)),
    }

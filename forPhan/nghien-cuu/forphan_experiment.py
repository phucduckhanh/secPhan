"""Guards for reproducible forPhan mode experiments.

The guard deliberately rejects aggregate research tables: they cannot prove
timing, missed moves, or walk-forward performance for a new mode.
"""

REQUIRED_OHLC = frozenset({"time", "open", "high", "low", "close"})


def validate_ohlc_columns(columns):
    missing = sorted(REQUIRED_OHLC - {str(c).lower() for c in columns})
    if missing:
        raise ValueError("raw OHLC required; missing: " + ", ".join(missing))


def validate_experiment_spec(spec):
    required = ("feed", "symbol", "timeframe", "start", "end")
    missing = [key for key in required if not spec.get(key)]
    if missing:
        raise ValueError("experiment spec missing: " + ", ".join(missing))
    if spec.get("lookahead", False):
        raise ValueError("lookahead must be disabled")
    if spec.get("warmup_bars", 0) < 50:
        raise ValueError("warmup_bars must be at least 50")
    return True


"""Research hypotheses only. Never imported by the live Pine indicator."""
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class Instrument:
    feed: str
    ticker: str
    group: str
    focus: str
    volume: str


INSTRUMENTS = (
    Instrument("OANDA", "XAUUSD", "metal", "Spread và biến động lúc tin Mỹ", "tick_or_missing"),
    Instrument("OANDA", "XAGUSD", "metal", "Spread và độ rộng biên so với vàng", "tick_or_missing"),
    Instrument("BINANCE", "BTCUSDT", "crypto", "Nhịp cuối tuần và biến động liên tục", "spot_volume"),
    Instrument("BINANCE", "ETHUSDT", "crypto", "Độ trễ và nhiễu khi biến động tăng", "spot_volume"),
    Instrument("BINANCE", "SOLUSDT", "crypto", "Nến biên rộng và trượt giá", "spot_volume"),
    Instrument("OANDA", "EURUSD", "fx", "Spread theo phiên London và New York", "tick_or_missing"),
    Instrument("OANDA", "GBPUSD", "fx", "Nến giãn biên khi chuyển phiên", "tick_or_missing"),
    Instrument("OANDA", "USDJPY", "fx", "Phiên Tokyo và khoảng trống giá", "tick_or_missing"),
    Instrument("OANDA", "SPX500USD", "index_cfd", "Khoảng trống mở cửa Mỹ", "tick_or_missing"),
    Instrument("OANDA", "NAS100USD", "index_cfd", "Biên độ tại giờ mở cửa Mỹ", "tick_or_missing"),
    Instrument("BATS", "AAPL", "us_stock", "Gap và phiên chính thức", "feed_volume"),
    Instrument("BATS", "NVDA", "us_stock", "Gap, chia tách và phiên chính thức", "feed_volume"),
)

# Ordered from short to long. Horizons are hypotheses locked before testing.
FRAMES = {
    "1": {"name": "1m", "minutes": 1, "horizon": 20, "role": "scalp_research"},
    "5": {"name": "5m", "minutes": 5, "horizon": 16, "role": "intraday"},
    "15": {"name": "15m", "minutes": 15, "horizon": 12, "role": "intraday"},
    "45": {"name": "45m", "minutes": 45, "horizon": 10, "role": "intraday"},
    "60": {"name": "1h", "minutes": 60, "horizon": 10, "role": "swing"},
    "240": {"name": "4h", "minutes": 240, "horizon": 8, "role": "swing"},
    "D": {"name": "1D", "minutes": 1440, "horizon": 8, "role": "position"},
    "W": {"name": "1W", "minutes": 10080, "horizon": 6, "role": "context"},
}

# Existing measured profiles are scoped to the exact feed, symbol and frame.
SURVEYED = {
    ("OANDA", "XAUUSD", "45"): (14, 2.0),
    ("OANDA", "XAGUSD", "45"): (7, 3.0),
    ("BINANCE", "ETHUSDT", "45"): (14, 2.0),
    ("BATS", "COST", "D"): (14, 2.0),
}

# Research starting points for each symbol at 45m and 4h. These are hypotheses
# unless the exact key is in SURVEYED. Other frames start at the Pine base 10/3.
STARTING_POINTS = {
    "XAUUSD": {"45": (14, 2.0)}, "XAGUSD": {"45": (7, 3.0)},
    "BTCUSDT": {"45": (10, 2.5)}, "ETHUSDT": {"45": (14, 2.0)},
    "SOLUSDT": {"45": (10, 2.5)},
    "EURUSD": {}, "GBPUSD": {}, "USDJPY": {},
    "SPX500USD": {"240": (20, 5.0)}, "NAS100USD": {"240": (20, 5.0)},
    "AAPL": {"240": (20, 5.0)}, "NVDA": {"240": (20, 5.0)},
}

INDICATORS = {
    "supertrend": "confirmed direction and chart-frame exit baseline",
    "atr": 14, "ema": [50, 200], "momentum": "Pine squeeze momentum 20",
    "volume_ma": 20, "breakout_modes": [10, 20, 30],
    "volume_policy": "record missing and feed type; never substitute spot volume",
}

CRITERIA = {
    "warmup_bars": 200,
    "strong_move": "From each independently labelled start, 2 ATR favorable before 1 ATR adverse within horizon; ambiguous same-bar hits excluded",
    "precision": "matched signals / eligible signals",
    "recall": "matched independent moves / eligible independent moves",
    "latency": "signal bar minus labelled start bar, same direction, one-to-one",
    "returns": "net R after recorded spread, commission and slippage",
    "risk": ["max drawdown R", "drawdown recovery bars", "MFE R", "MAE R"],
    "minimum_oos_trades": 30, "minimum_oos_folds": 3,
    "max_drawdown_ratio": 1.10, "max_precision_drop": 0.05, "max_recall_drop": 0.05,
    "status": "proposed thresholds; lock before testing",
}


def profile(feed, ticker, frame):
    """Exact context only. No group result can silently become a symbol default."""
    feed, ticker, frame = feed.upper(), ticker.upper(), frame.upper()
    if frame not in FRAMES:
        raise ValueError("unknown timeframe")
    instrument = next((i for i in INSTRUMENTS if (i.feed, i.ticker) == (feed, ticker)), None)
    if instrument is None:
        raise ValueError("unknown feed or symbol")
    key = (feed, ticker, frame)
    length, factor = SURVEYED.get(key, STARTING_POINTS[ticker].get(frame, (10, 3.0)))
    return {
        **asdict(instrument), "frame": frame, **FRAMES[frame],
        "atr_length": length, "factor": factor,
        "status": "surveyed_not_oos" if key in SURVEYED else "hypothesis",
        "direction": "buy_exit" if instrument.group == "us_stock" else "both",
        "mode": "Cân bằng", "volume": instrument.volume,
    }


def matrix():
    return [profile(i.feed, i.ticker, f) for i in INSTRUMENTS for f in FRAMES]


def can_promote(evidence):
    """Conservative research gate. Input must come from reviewed, paired OOS runs."""
    required = ("exact_feed", "native_parity", "raw_ohlc", "costs_recorded",
                "untouched_oos", "reviewed")
    if not all(evidence.get(k) is True for k in required):
        return False
    import math
    names = ("oos_trades", "oos_folds", "expectancy", "baseline_expectancy",
             "drawdown", "baseline_drawdown", "precision", "baseline_precision",
             "recall", "baseline_recall")
    if not all(type(evidence.get(k)) in (int, float) and math.isfinite(evidence[k]) for k in names):
        return False
    e = evidence
    if not all(0 <= e[k] <= 1 for k in ("precision", "baseline_precision", "recall", "baseline_recall")):
        return False
    return (e["oos_trades"] >= CRITERIA["minimum_oos_trades"]
            and e["oos_folds"] >= CRITERIA["minimum_oos_folds"]
            and e["expectancy"] > max(0, e["baseline_expectancy"])
            and 0 <= e["drawdown"] <= e["baseline_drawdown"] * CRITERIA["max_drawdown_ratio"]
            and e["precision"] >= e["baseline_precision"] - CRITERIA["max_precision_drop"]
            and e["recall"] >= e["baseline_recall"] - CRITERIA["max_recall_drop"])


def group_summary(group, frame, results):
    """Summarize reviewed per-symbol results without assigning a group default.

    Each result has feed, ticker, frame, group and evidence. Missing or invalid
    members stay in the denominator. A group is never applied to other feeds.
    """
    from statistics import median
    if frame not in FRAMES:
        raise ValueError("unknown timeframe")
    members = {(i.feed, i.ticker) for i in INSTRUMENTS if i.group == group}
    if not members:
        raise ValueError("unknown group")
    seen, eligible = set(), []
    for row in results:
        key = (row.get("feed"), row.get("ticker"))
        if key not in members or row.get("frame") != frame or row.get("group") != group:
            raise ValueError("mismatched group, symbol or timeframe")
        if key in seen:
            raise ValueError("duplicate symbol")
        seen.add(key)
        if can_promote(row.get("evidence", {})):
            eligible.append(row["evidence"])
    return {"group": group, "frame": frame, "members": len(members),
            "reviewed_candidates_passing": len(eligible),
            "median_expectancy_improvement": median(e["expectancy"] - e["baseline_expectancy"] for e in eligible) if eligible else None,
            "group_default_enabled": False}

"""Bar-for-bar Python port of the confirmed signal path of secPhan 2.1.1 and forPhan 1.0.0.

Scope (default inputs, standard chart, two-sided crypto, 45m):
- Supertrend exactly as Pine v6 ``ta.supertrend`` (hl2, ``ta.atr`` = RMA of true range).
- Confirmed BUY/SELL: Supertrend direction flips on a closed bar, ATR14 and BB20 exist,
  entry at the close; exit when the chart Supertrend confirms the opposite direction,
  then reverse on the same close (``pos`` is reset before the entry check, as in Pine).
- LTF exit is off for both products in this scope: secPhan «Theo mã → loại» and forPhan
  «Theo nhóm» both disable it when a personal/type profile is active (BTC 45m: type
  profile 10/2.5, ETH 45m: personal profile 14/2).
- forPhan advisory events (early, continuation, re-entry) per mode, evaluated in the same
  order as the Pine script: after the exit, before the entry.

TP touches only produce information in both indicators (no automatic exit), so they are
not modelled here. This module has no third-party dependency.
"""
from __future__ import annotations

import csv
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

MODES = {"Bắt nhịp mạnh": 10, "Cân bằng": 20, "Bảo toàn": 30}

# Profiles copied from f_profile/f_pN/f_pF (identical in secPhan 2.1.1 and forPhan 1.0.0).
PROFILES = {
    ("BINANCE", "ETHUSDT", "45"): (14, 2.0),   # personal profile 1
    ("BINANCE", "BTCUSDT", "45"): (10, 2.5),   # crypto 45m type profile 4
}
BASE_PROFILE = (10, 3.0)


def profile_for(prefix: str, ticker: str, tf: str) -> tuple[int, float]:
    return PROFILES.get((prefix.upper(), ticker.upper(), tf), BASE_PROFILE)


@dataclass
class Bars:
    time: list[int]
    open: list[float]
    high: list[float]
    low: list[float]
    close: list[float]
    volume: list[float]

    def __len__(self) -> int:
        return len(self.close)

    def slice(self, start: int, stop: int) -> "Bars":
        return Bars(self.time[start:stop], self.open[start:stop], self.high[start:stop],
                    self.low[start:stop], self.close[start:stop], self.volume[start:stop])


def load_bars(path: Path) -> Bars:
    cols: dict[str, list] = {k: [] for k in ("time", "open", "high", "low", "close", "volume")}
    with Path(path).open(newline="") as handle:
        for row in csv.DictReader(handle):
            cols["time"].append(int(row["time"]))
            for key in ("open", "high", "low", "close", "volume"):
                cols[key].append(float(row[key]))
    return Bars(**cols)


# ---------------------------------------------------------------- Pine primitives
def rma(values: list[Optional[float]], length: int) -> list[Optional[float]]:
    """ta.rma: SMA seed over the first ``length`` non-na values, then alpha = 1/length."""
    out: list[Optional[float]] = [None] * len(values)
    seed: list[float] = []
    prev: Optional[float] = None
    for i, v in enumerate(values):
        if v is None:
            continue
        if prev is None:
            seed.append(v)
            if len(seed) == length:
                prev = sum(seed) / length
                out[i] = prev
        else:
            prev = (v + (length - 1) * prev) / length
            out[i] = prev
    return out


def true_range(b: Bars) -> list[float]:
    tr = [b.high[0] - b.low[0]]
    for i in range(1, len(b)):
        tr.append(max(b.high[i] - b.low[i], abs(b.high[i] - b.close[i - 1]), abs(b.low[i] - b.close[i - 1])))
    return tr


def atr(b: Bars, length: int) -> list[Optional[float]]:
    return rma(true_range(b), length)


def sma(values: list[float], length: int) -> list[Optional[float]]:
    out: list[Optional[float]] = [None] * len(values)
    run = 0.0
    for i, v in enumerate(values):
        run += v
        if i >= length:
            run -= values[i - length]
        if i >= length - 1:
            out[i] = run / length
    return out


def ema(values: list[float], length: int) -> list[Optional[float]]:
    """ta.ema: seeded with the SMA of the first ``length`` values."""
    out: list[Optional[float]] = [None] * len(values)
    alpha = 2 / (length + 1)
    prev: Optional[float] = None
    for i, v in enumerate(values):
        if prev is None:
            if i == length - 1:
                prev = sum(values[:length]) / length
                out[i] = prev
        else:
            prev = alpha * v + (1 - alpha) * prev
            out[i] = prev
    return out


def highest(values: list[float], length: int) -> list[Optional[float]]:
    return [max(values[i - length + 1:i + 1]) if i >= length - 1 else None for i in range(len(values))]


def lowest(values: list[float], length: int) -> list[Optional[float]]:
    return [min(values[i - length + 1:i + 1]) if i >= length - 1 else None for i in range(len(values))]


def shift(values: list, n: int = 1) -> list:
    return [None] * n + values[:-n] if n else list(values)


def linreg(values: list[Optional[float]], length: int) -> list[Optional[float]]:
    """ta.linreg(source, length, 0): fitted value at the newest sample."""
    out: list[Optional[float]] = [None] * len(values)
    mx = (length - 1) / 2
    den = sum((x - mx) ** 2 for x in range(length))
    for i in range(length - 1, len(values)):
        window = values[i - length + 1:i + 1]
        if any(v is None for v in window):
            continue
        my = sum(window) / length
        slope = sum((x - mx) * (y - my) for x, y in enumerate(window)) / den
        out[i] = my + slope * (length - 1 - mx)
    return out


def supertrend(b: Bars, factor: float, atr_period: int) -> tuple[list[Optional[float]], list[int]]:
    """Exact Pine v6 ta.supertrend. Direction -1 = uptrend, 1 = downtrend."""
    a = atr(b, atr_period)
    st: list[Optional[float]] = [None] * len(b)
    direction: list[int] = [1] * len(b)
    prev_lower = prev_upper = None   # modified band values at bar i-1 (None = na)
    for i in range(len(b)):
        src = (b.high[i] + b.low[i]) / 2
        upper = None if a[i] is None else src + factor * a[i]
        lower = None if a[i] is None else src - factor * a[i]
        pl = 0.0 if prev_lower is None else prev_lower
        pu = 0.0 if prev_upper is None else prev_upper
        c1 = b.close[i - 1] if i else None
        lower = lower if (lower is not None and lower > pl) or (c1 is not None and c1 < pl) else pl
        upper = upper if (upper is not None and upper < pu) or (c1 is not None and c1 > pu) else pu
        if i == 0 or a[i - 1] is None:
            d = 1
        elif st[i - 1] is not None and st[i - 1] == prev_upper:
            d = -1 if upper is not None and b.close[i] > upper else 1
        else:
            d = 1 if lower is not None and b.close[i] < lower else -1
        direction[i] = d
        st[i] = lower if d == -1 else upper
        prev_lower, prev_upper = lower, upper
    return st, direction


# ---------------------------------------------------------------- engine
@dataclass
class Trade:
    side: int
    entry_i: int
    exit_i: Optional[int]
    entry: float
    exit: Optional[float]
    initial_sl: float
    adds: list[tuple[int, float]] = field(default_factory=list)


@dataclass
class Event:
    kind: str          # CONFIRMED_ENTRY, CONFIRMED_EXIT, EARLY_ENTRY, CONTINUATION, RE_ENTRY
    direction: int
    i: int
    time: int
    price: float


@dataclass
class RunResult:
    trades: list[Trade]
    events: list[Event]
    trend: list[int]
    atr14: list[Optional[float]]


def run_engine(b: Bars, st_n: int, st_f: float, mode: str = "Cân bằng", side: str = "Cả hai",
               advisory: bool = False) -> RunResult:
    """Run the confirmed path; with ``advisory`` also emit forPhan advisory events.

    ``side``: "Cả hai" (crypto default), "Chỉ BUY" (cash stocks / spot long-only).
    """
    n = len(b)
    st_line, st_dir = supertrend(b, st_f, st_n)
    trend = [0 if st_line[i] is None else (1 if st_dir[i] < 0 else -1) for i in range(n)]
    atr14 = atr(b, 14)
    bb_mid = sma(b.close, 20)
    vol_ma = sma(b.volume, 20)
    ema50 = ema(b.close, 50)
    hh20, ll20, sma20 = highest(b.high, 20), lowest(b.low, 20), sma(b.close, 20)
    base = [None if hh20[i] is None else ((hh20[i] + ll20[i]) / 2 + sma20[i]) / 2 for i in range(n)]
    mom = linreg([None if base[i] is None else b.close[i] - base[i] for i in range(n)], 20)
    length = MODES[mode]
    f_hi = shift(highest(b.high, length))
    f_lo = shift(lowest(b.low, length))

    def strong(i: int, s: int) -> bool:
        if mom[i] is None or mom[i - 1] is None or vol_ma[i] is None or vol_ma[i] <= 0:
            return False
        vol_ok = b.volume[i] >= vol_ma[i]
        return (mom[i] > 0 and mom[i] > mom[i - 1] if s == 1 else mom[i] < 0 and mom[i] < mom[i - 1]) and vol_ok

    def fmom(i: int, s: int) -> bool:
        if strong(i, s):
            return True
        if mode != "Bắt nhịp mạnh" or mom[i] is None or mom[i - 1] is None:
            return False
        return mom[i] > 0 and mom[i] > mom[i - 1] if s == 1 else mom[i] < 0 and mom[i] < mom[i - 1]

    def cross_over(i: int, src: list, lvl: list) -> bool:
        return i > 0 and None not in (lvl[i], lvl[i - 1]) and src[i] > lvl[i] and src[i - 1] <= lvl[i - 1]

    def cross_under(i: int, src: list, lvl: list) -> bool:
        return i > 0 and None not in (lvl[i], lvl[i - 1]) and src[i] < lvl[i] and src[i - 1] >= lvl[i - 1]

    ema_list = ema50
    trades: list[Trade] = []
    events: list[Event] = []
    pos = 0
    cur: Optional[Trade] = None
    re_buy = re_sell = False
    for i in range(n):
        # exit (Pine: inside `if pos != 0`, closed bar, chart Supertrend)
        if pos != 0 and trend[i] != 0 and trend[i] != pos:
            cur.exit_i, cur.exit = i, b.close[i]
            events.append(Event("CONFIRMED_EXIT", pos, i, b.time[i], b.close[i]))
            pos, cur = 0, None
        flip = i > 0 and trend[i] != 0 and trend[i - 1] != 0 and trend[i] != trend[i - 1]
        if advisory and i > 0:
            if pos == 0 and not flip:
                if side != "Chỉ SELL" and cross_over(i, b.close, f_hi) and fmom(i, 1):
                    events.append(Event("EARLY_ENTRY", 1, i, b.time[i], b.close[i]))
                if side != "Chỉ BUY" and cross_under(i, b.close, f_lo) and fmom(i, -1):
                    events.append(Event("EARLY_ENTRY", -1, i, b.time[i], b.close[i]))
            if pos == 1 and cross_over(i, b.close, f_hi) and fmom(i, 1):
                events.append(Event("CONTINUATION", 1, i, b.time[i], b.close[i]))
                cur.adds.append((i, b.close[i]))
            if pos == -1 and cross_under(i, b.close, f_lo) and fmom(i, -1):
                events.append(Event("CONTINUATION", -1, i, b.time[i], b.close[i]))
                cur.adds.append((i, b.close[i]))
            if pos == 0 and ema_list[i] is not None:
                if trend[i] == 1 and b.low[i] <= ema_list[i]:
                    re_buy = True
                if trend[i] == -1 and b.high[i] >= ema_list[i]:
                    re_sell = True
            if pos == 0 and re_buy and trend[i] == 1 and cross_over(i, b.close, ema_list) and strong(i, 1):
                events.append(Event("RE_ENTRY", 1, i, b.time[i], b.close[i]))
                re_buy = False
            if pos == 0 and re_sell and trend[i] == -1 and cross_under(i, b.close, ema_list) and strong(i, -1):
                events.append(Event("RE_ENTRY", -1, i, b.time[i], b.close[i]))
                re_sell = False
        side_ok = side != "Chỉ SELL" if trend[i] == 1 else side != "Chỉ BUY"
        if flip and side_ok and pos == 0 and atr14[i] is not None and bb_mid[i] is not None:
            pos = trend[i]
            cur = Trade(pos, i, None, b.close[i], None, st_line[i])
            trades.append(cur)
            events.append(Event("CONFIRMED_ENTRY", pos, i, b.time[i], b.close[i]))
    return RunResult(trades, events, trend, atr14)


# ---------------------------------------------------------------- evaluation
def trade_returns(trades: list[Trade], cost_bps_per_side: float, with_adds: bool = False,
                  max_adds: int = 1) -> list[dict]:
    """Net return per closed trade (fraction of the initial unit; adds are extra units)."""
    c = cost_bps_per_side / 1e4
    out = []
    for t in trades:
        if t.exit is None:
            continue
        legs = [(t.entry_i, t.entry)] + (t.adds[:max_adds] if with_adds else [])
        net = sum(t.side * (t.exit / px - 1) - 2 * c for _, px in legs)
        risk = abs(t.entry - t.initial_sl) / t.entry if t.initial_sl else None
        out.append({"side": t.side, "entry_i": t.entry_i, "exit_i": t.exit_i, "net": net, "units": len(legs),
                    "r": (net / len(legs)) / risk if risk else None, "bars": t.exit_i - t.entry_i})
    return out


def metrics(rows: list[dict]) -> dict:
    if not rows:
        return {"trades": 0, "win_rate": 0.0, "net_return_pct": 0.0, "expectancy_pct": 0.0,
                "profit_factor": 0.0, "max_drawdown_pct": 0.0, "expectancy_r": 0.0, "avg_bars": 0.0}
    nets = [r["net"] for r in rows]
    wins, losses = [x for x in nets if x > 0], [-x for x in nets if x < 0]
    equity = peak = 1.0
    dd = 0.0
    for x in nets:   # one unit of equity per trade leg sum, compounded
        equity *= 1 + x
        peak = max(peak, equity)
        dd = max(dd, 1 - equity / peak)
    rs = [r["r"] for r in rows if r["r"] is not None]
    return {
        "trades": len(rows),
        "win_rate": round(len(wins) / len(rows), 4),
        "net_return_pct": round((equity - 1) * 100, 2),
        "expectancy_pct": round(sum(nets) / len(rows) * 100, 4),
        "profit_factor": round(sum(wins) / sum(losses), 3) if losses else None,
        "max_drawdown_pct": round(dd * 100, 2),
        "expectancy_r": round(sum(rs) / len(rs), 4) if rs else 0.0,
        "avg_bars": round(sum(r["bars"] for r in rows) / len(rows), 1),
    }


def strong_moves(b: Bars, atr14: list[Optional[float]], n_atr: float = 3.0, k: int = 16) -> list[tuple[int, int]]:
    """Pre-registered strong move: price reaches close ± n_atr×ATR14 within k bars.

    Returns non-overlapping (start_index, direction); scanning resumes after the bar
    where the move completed. The definition is fixed before looking at results.
    """
    moves = []
    i = 0
    while i < len(b) - 1:
        a = atr14[i]
        if a is None:
            i += 1
            continue
        up, dn = b.close[i] + n_atr * a, b.close[i] - n_atr * a
        hit = None
        for j in range(i + 1, min(i + k, len(b) - 1) + 1):
            hu, hd = b.high[j] >= up, b.low[j] <= dn
            if hu and not hd:
                hit = (j, 1)
            elif hd and not hu:
                hit = (j, -1)
            elif hu and hd:
                hit = (j, 0)
            if hit:
                break
        if hit and hit[1] != 0:
            moves.append((i, hit[1]))
            i = hit[0] + 1
        else:
            i += 1
    return moves


def strong_move_capture(trend_pos: list[int], moves: list[tuple[int, int]], window: int = 4) -> dict:
    """Captured: the engine holds the move direction at the start bar close or within ``window`` bars."""
    captured, latency = 0, []
    for i, d in moves:
        for lag in range(window + 1):
            j = i + lag
            if j < len(trend_pos) and trend_pos[j] == d:
                captured += 1
                latency.append(lag)
                break
    return {"strong_moves": len(moves), "captured": captured,
            "recall": round(captured / len(moves), 4) if moves else 0.0,
            "missed": len(moves) - captured,
            "avg_latency_bars": round(sum(latency) / len(latency), 2) if latency else None}


def position_series(n: int, trades: list[Trade]) -> list[int]:
    pos = [0] * n
    for t in trades:
        end = t.exit_i if t.exit_i is not None else n
        for j in range(t.entry_i, end):
            pos[j] = t.side
    return pos

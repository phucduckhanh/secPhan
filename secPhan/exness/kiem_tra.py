"""Kiểm tra secPhan Exness (Indie) bằng Python.

Chạy chính tệp secPhan-exness.indie5 trong Python với mô phỏng tối thiểu của thư viện
`indie`, rồi so từng nến với một bản tham chiếu viết theo thứ tự của Pine secPhan 2.1.2
(tắt 1m, tắt lọc tham chiếu, tắt thoát khung nhỏ). Hai bản dùng chung công thức
Supertrend/ATR/BB/pivot ở đây, nên phép kiểm này xác nhận cách dịch logic, độ trễ
một nến và hàm TP; không thay cho việc nạp mã vào Exness Terminal.

Chạy: python3 secPhan/exness/kiem_tra.py
"""
from __future__ import annotations

import math
import sys
import types
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
INDIE_FILE = HERE / "secPhan-exness.indie5"
DATA = [
    ("BTCUSDT 45m", ROOT / "du-lieu/binance/BTCUSDT_45m.csv", 0.01, 2),
    ("ETHUSDT 45m", ROOT / "du-lieu/binance/ETHUSDT_45m.csv", 0.01, 2),
]


# ---------- công thức dùng chung ----------
def rma(x: np.ndarray, n: int) -> np.ndarray:
    out = np.full(len(x), np.nan)
    seed: list[float] = []
    prev = np.nan
    for i, v in enumerate(x):
        if np.isnan(v):
            out[i] = prev
            continue
        if np.isnan(prev):
            seed.append(v)
            if len(seed) == n:
                prev = float(np.mean(seed))
        else:
            prev = (prev * (n - 1) + v) / n
        out[i] = prev
    return out


def atr(h, l, c, n):
    pc = np.r_[np.nan, c[:-1]]
    tr = np.nanmax(np.vstack([h - l, np.abs(h - pc), np.abs(l - pc)]), axis=0)
    tr[0] = h[0] - l[0]
    return rma(tr, n)


def supertrend(h, l, c, factor, n):
    """ta.supertrend: trả (đường, hướng); hướng < 0 là tăng, > 0 là giảm."""
    a = atr(h, l, c, n)
    hl2 = (h + l) / 2
    N = len(c)
    up = np.full(N, np.nan)
    dn = np.full(N, np.nan)
    line = np.full(N, np.nan)
    d = np.full(N, np.nan)
    for i in range(N):
        if np.isnan(a[i]):
            continue
        ub = hl2[i] + factor * a[i]
        lb = hl2[i] - factor * a[i]
        if i == 0 or np.isnan(a[i - 1]):
            up[i], dn[i], d[i] = ub, lb, 1.0
        else:
            dn[i] = lb if lb > dn[i - 1] or c[i - 1] < dn[i - 1] else dn[i - 1]
            up[i] = ub if ub < up[i - 1] or c[i - 1] > up[i - 1] else up[i - 1]
            if line[i - 1] == up[i - 1]:
                d[i] = -1.0 if c[i] > up[i] else 1.0
            else:
                d[i] = 1.0 if c[i] < dn[i] else -1.0
        line[i] = dn[i] if d[i] < 0 else up[i]
    return line, d


def bb(c, n, mult):
    s = pd.Series(c)
    mid = s.rolling(n).mean()
    dev = s.rolling(n).std(ddof=0)
    return (mid - mult * dev).to_numpy(), mid.to_numpy(), (mid + mult * dev).to_numpy()


def highest(x, n):
    return pd.Series(x).rolling(n).max().to_numpy()


def lowest(x, n):
    return pd.Series(x).rolling(n).min().to_numpy()


def pivots(x, left, right, high: bool):
    """Giá trị pivot xuất hiện ở nến xác nhận (trễ `right` nến), còn lại NaN."""
    N = len(x)
    out = np.full(N, np.nan)
    for i in range(left + right, N):
        c = i - right
        v = x[c]
        win_l = x[c - left:c]
        win_r = x[c + 1:i + 1]
        if high and v > win_l.max() and v >= win_r.max():
            out[i] = v
        if not high and v < win_l.min() and v <= win_r.min():
            out[i] = v
    return out


# ---------- mô phỏng thư viện indie ----------
class Series:
    def __init__(self, arr, ctx):
        self.arr = arr
        self.ctx = ctx

    def __getitem__(self, k):
        i = self.ctx._i - k
        return float(self.arr[i]) if i >= 0 else math.nan


class Var:
    def __init__(self, v):
        self.v = v

    def get(self):
        return self.v

    def set(self, v):
        self.v = v


class Drawn:
    def __init__(self, *a, **k):
        self.a = a
        self.k = k

    def value(self):
        return self


class FakeChart:
    def __init__(self):
        self.live = []

    def draw(self, obj):
        self.live.append(obj)

    def erase(self, obj):
        self.live.remove(obj)


class MainContextBase:
    def new_var(self, v):
        return Var(v)


class _Opt:
    def __getitem__(self, t):
        return lambda: None


def _decorator(*a, **k):
    return lambda f: f


class _Plot:
    line = staticmethod(_decorator)
    marker = staticmethod(_decorator)

    class marker_style:
        LABEL = "LABEL"

    class marker_position:  # noqa
        BELOW = "BELOW"
        ABOVE = "ABOVE"

    @staticmethod
    def Line(v, offset=0):
        return ("line", v, offset)

    @staticmethod
    def Marker(v, offset=0):
        return ("marker", v, offset)


class _Color:
    WHITE = "white"

    @staticmethod
    def rgba(*a):
        return a


class _Param:
    int = staticmethod(_decorator)
    float = staticmethod(_decorator)
    bool = staticmethod(_decorator)


def install_fake_indie(env):
    """env: dict tên thuật toán -> hàm (ctx, *args) -> mảng numpy."""
    indie = types.ModuleType("indie")
    indie.indicator = _decorator
    indie.param = _Param
    indie.plot = _Plot
    indie.color = _Color
    indie.MainContext = MainContextBase
    indie.Optional = _Opt()
    algos = types.ModuleType("indie.algorithms")

    def algo(name, multi=False):
        class A:
            @staticmethod
            def new(*args, **kw):
                ctx = env["ctx"]
                key = (name, tuple(id(a) if isinstance(a, Series) else a for a in args), tuple(sorted(kw.items())))
                if key not in env["cache"]:
                    env["cache"][key] = env[name](ctx, *args, **kw)
                res = env["cache"][key]
                if multi:
                    return tuple(Series(r, ctx) for r in res)
                return Series(res, ctx)
        A.__name__ = name
        return A

    algos.Supertrend = algo("Supertrend", True)
    algos.Atr = algo("Atr")
    algos.Bb = algo("Bb", True)
    algos.Highest = algo("Highest")
    algos.Lowest = algo("Lowest")
    algos.PivotHighLow = algo("PivotHighLow", True)
    drawings = types.ModuleType("indie.drawings")
    drawings.LabelAbs = Drawn
    drawings.LineSegment = Drawn
    drawings.AbsolutePosition = lambda t, p: (t, p)

    class _Anchor:
        TOP = "TOP"
        MIDDLE = "MIDDLE"
        BOTTOM = "BOTTOM"
        LEFT = "LEFT"
        CENTER = "CENTER"
        RIGHT = "RIGHT"

    drawings.vertical_anchor = _Anchor
    drawings.horizontal_anchor = _Anchor

    class callout_position:  # đúng 4 giá trị Exness Terminal báo có (19/12/2026)
        BOTTOM_LEFT = "BOTTOM_LEFT"
        BOTTOM_RIGHT = "BOTTOM_RIGHT"
        TOP_LEFT = "TOP_LEFT"
        TOP_RIGHT = "TOP_RIGHT"

    drawings.callout_position = callout_position

    class line_segment_style:
        DOTTED = "DOTTED"
        DASHED = "DASHED"

    drawings.line_segment_style = line_segment_style
    sys.modules["indie"] = indie
    sys.modules["indie.algorithms"] = algos
    sys.modules["indie.drawings"] = drawings


def run_indie(df, tick, prec, st_atr=10, st_factor=3.0):
    h, l, c, t = (df[k].to_numpy(float) for k in ("high", "low", "close", "time"))
    env = {"cache": {}}

    def arr(s):
        return s.arr

    env["Supertrend"] = lambda ctx, f, n, ma: supertrend(h, l, c, f, n)
    env["Atr"] = lambda ctx, n: atr(h, l, c, n)
    env["Bb"] = lambda ctx, src, n, m: bb(arr(src), n, m)
    env["Highest"] = lambda ctx, src, n: highest(arr(src), n)
    env["Lowest"] = lambda ctx, src, n: lowest(arr(src), n)

    def piv(ctx, src, left_bars, right_bars):
        x = arr(src)
        return pivots(x, left_bars, right_bars, True), pivots(x, left_bars, right_bars, False)

    env["PivotHighLow"] = piv
    install_fake_indie(env)
    ns: dict = {"__name__": "secphan_exness"}
    exec(compile(INDIE_FILE.read_text(encoding="utf-8"), str(INDIE_FILE), "exec"), ns)
    Main = ns["Main"]
    m = Main.__new__(Main)
    env["ctx"] = m
    m._i = 0
    m.chart = FakeChart()
    m.info = types.SimpleNamespace(tick_size=tick, price_precision=10 ** prec)  # Exness: hệ số giá, 100 = 2 số lẻ
    m.open = Series(df["open"].to_numpy(float), m)
    m.high = Series(h, m)
    m.low = Series(l, m)
    m.close = Series(c, m)
    m.time = Series(t / 1000.0, m)
    Main.__init__(m)
    N = len(df)
    out = {k: np.full(N, np.nan) for k in ("sl_long", "sl_short", "tp_long", "tp_short", "buy", "sell")}
    st_line, _ = supertrend(h, l, c, st_factor, st_atr)
    prev_pos = 0
    for i in range(N):
        m._i = i
        m.bar_index = i
        m.is_last_bar = i == N - 1
        Main.calc(m, st_atr, st_factor)
        # Trạng thái sau lượt tính ở nến i là của nến i-1 (nến đã đóng).
        j = i - 1
        if j < 0:
            continue
        pos = m._pos.get()
        if pos == 1:
            out["sl_long"][j], out["tp_long"][j] = st_line[j], m._target.get()
        elif pos == -1:
            out["sl_short"][j], out["tp_short"][j] = st_line[j], m._target.get()
        if pos != 0 and (pos != prev_pos or m._entry_t.get() == t[j] / 1000.0):
            if m._entry_t.get() == t[j] / 1000.0:
                out["buy" if pos == 1 else "sell"][j] = l[j] if pos == 1 else h[j]
        prev_pos = pos
    return out, m.chart.live


# ---------- tham chiếu theo thứ tự Pine (nến đã xác nhận, không trễ) ----------
def f_target(s, swing, best, px, rng, bbu, bbl, hh, ll, piv_h, piv_l, tick):
    cand, fam = [], []
    for p in (piv_h if s == 1 else piv_l):
        cand.append(p); fam.append(0)
    cand.append(bbu if s == 1 else bbl); fam.append(1)
    cand.append(hh if s == 1 else ll); fam.append(2)
    span = (best - swing) * s
    if span > 0:
        cand += [swing + s * 1.272 * span, swing + s * 1.618 * span]; fam += [3, 3]
    idx = sorted(range(len(cand)), key=lambda k: cand[k] * s)  # ổn định như array.sort_indices
    anchor = max(px, best) if s == 1 else min(px, best)
    res = None
    for a in range(len(idx)):
        x = cand[idx[a]]
        if (x - anchor) * s > max(0.5 * rng, tick) and a < len(idx) - 1 and res is None:
            for b in range(a + 1, len(idx)):
                y = cand[idx[b]]
                if fam[idx[a]] != fam[idx[b]] and abs(y - x) <= 0.5 * rng:
                    res = (x + y) / 2
                    break
                if abs(y - x) > 0.5 * rng:
                    break
        if res is not None:
            break
    if res is None:
        for k in idx:
            if (cand[k] - anchor) * s >= max(rng, tick):
                res = cand[k]
                break
    if res is None:
        res = anchor + s * max(3 * rng, tick)
    return math.floor(res / tick + 0.5) * tick


def run_pine_reference(df, tick, st_atr=10, st_factor=3.0):
    h, l, c = (df[k].to_numpy(float) for k in ("high", "low", "close"))
    line, d = supertrend(h, l, c, st_factor, st_atr)
    a14 = atr(h, l, c, 14)
    bbl, bbm, bbu = bb(c, 20, 2.0)
    hh52, ll52 = highest(h, 52), lowest(l, 52)
    hi20 = np.r_[np.nan, highest(h, 20)[:-1]]
    lo20 = np.r_[np.nan, lowest(l, 20)[:-1]]
    ph, pl = pivots(h, 5, 5, True), pivots(l, 5, 5, False)
    N = len(c)
    out = {k: np.full(N, np.nan) for k in ("sl_long", "sl_short", "tp_long", "tp_short", "buy", "sell")}
    piv_h, piv_l = [], []
    pos, entry, entry_bar, swing, best, target = 0, np.nan, -1, np.nan, np.nan, np.nan
    trend_prev = 0
    for i in range(N):
        if not np.isnan(ph[i]):
            piv_h = (piv_h + [ph[i]])[-12:]
        if not np.isnan(pl[i]):
            piv_l = (piv_l + [pl[i]])[-12:]
        trend = 0 if np.isnan(line[i]) else (1 if d[i] < 0 else -1)
        if pos != 0 and i > entry_bar:
            best = max(best, h[i]) if pos == 1 else min(best, l[i])
        if pos != 0 and trend != 0 and trend != pos:
            pos = 0
        flip = trend != 0 and trend_prev != 0 and trend != trend_prev
        if flip and pos == 0 and not np.isnan(a14[i]) and not np.isnan(bbm[i]):
            pos, entry, entry_bar = trend, c[i], i
            swing = lo20[i] if pos == 1 else hi20[i]
            best = entry
            target = f_target(pos, swing, best, c[i], a14[i], bbu[i], bbl[i], hh52[i], ll52[i], piv_h, piv_l, tick)
            out["buy" if pos == 1 else "sell"][i] = l[i] if pos == 1 else h[i]
        if pos != 0 and i > entry_bar:
            nt = f_target(pos, swing, best, c[i], a14[i], bbu[i], bbl[i], hh52[i], ll52[i], piv_h, piv_l, tick)
            if (nt - target) * pos > 0:
                target = nt
        if pos == 1:
            out["sl_long"][i], out["tp_long"][i] = line[i], target
        elif pos == -1:
            out["sl_short"][i], out["tp_short"][i] = line[i], target
        trend_prev = trend
    return out


def same(a, b):
    both_nan = np.isnan(a) & np.isnan(b)
    close = np.isclose(a, b, rtol=0, atol=1e-9)
    return both_nan | close


def main() -> int:
    ok = True
    for name, path, tick, prec in DATA:
        df = pd.read_csv(path)
        got, live = run_indie(df, tick, prec)
        ref = run_pine_reference(df, tick)
        # Nến cuối là nến đang chạy: bản Indie chưa xử lý, bỏ khỏi so sánh.
        sl = slice(0, len(df) - 1)
        bad = {k: int((~same(got[k][sl], ref[k][sl])).sum()) for k in got}
        n_buy = int((~np.isnan(got["buy"])).sum())
        n_sell = int((~np.isnan(got["sell"])).sum())
        labels = [x.a[0] if isinstance(x.a[0], str) else 'đường' for x in live]
        print(f"{name}: {len(df)} nến, BUY {n_buy}, SELL {n_sell}, lệch so với tham chiếu: {bad}")
        print(f"  hình vẽ lệnh hiện tại: {labels}")
        if any(bad.values()) or n_buy == 0 or n_sell == 0 or len(labels) != 10:  # 7 đường (vào lệnh 1, SL 3, TP 3) + 3 nhãn
            ok = False
        # TP luôn ở phía có lời và chỉ dời thuận chiều trong một lệnh.
        for side, s in (("tp_long", 1), ("tp_short", -1)):
            tp = got[side]
            for i in range(1, len(tp)):
                if not np.isnan(tp[i]) and not np.isnan(tp[i - 1]) and (tp[i] - tp[i - 1]) * s < -1e-9:
                    print(f"  LỖI: {side} lùi tại nến {i}")
                    ok = False
                    break
    print("KẾT QUẢ:", "ĐẠT" if ok else "LỖI")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

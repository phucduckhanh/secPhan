#!/usr/bin/env python3
# © 2026 @phucduckhanh · forPhan · Bảo lưu mọi quyền.
"""Exploratory 1m replay of anticipatory 5m scaling around confirmed 45m ST.

Long Spot only. OHLC cannot establish the intraminute path. Stops take priority.
All policies use one attempt per 45m downtrend and a common 1R risk budget.
"""
import argparse
import json
from bisect import bisect_left
from dataclasses import dataclass
from pathlib import Path
from statistics import median

import research_dynamic_tp as base
from evaluate_frozen_holdout import digest, month_start

OUT = base.ROOT / "forPhan/nghien-cuu/ket-qua/staged-reversals-20261218.json"
POLICIES = ("confirmed", "touch_full", "stage_entry", "stage_exit", "stage_both")
START = month_start("2026-10")
END = month_start("2026-12") + 17*86400000


def st_context(bars):
    """45m ST 10/2.5, published only at each 45m close."""
    candles = base.aggregate(bars, 45)
    result = {}
    atr = upper = lower = prev = None
    direction = -1
    seed = []
    for k, (t, o, h, l, c) in enumerate(candles):
        tr = h-l if prev is None else max(h-l, abs(h-prev), abs(l-prev))
        if atr is None:
            seed.append(tr)
            if len(seed) < 10:
                prev = c
                continue
            atr = sum(seed)/10
        else:
            atr = (atr*9+tr)/10
        bu, bl = (h+l)/2+2.5*atr, (h+l)/2-2.5*atr
        if upper is None:
            upper, lower = bu, bl
        else:
            upper = bu if bu < upper or prev > upper else upper
            lower = bl if bl > lower or prev < lower else lower
            direction = (1 if c > upper else -1) if direction == -1 else (-1 if c < lower else 1)
        prev = c
        if k >= 200:
            result[t+45*60000] = (direction, lower if direction == 1 else upper, atr)
    return result


def small_signals(bars):
    """Completed 5m breaks of the preceding three candles with EMA direction."""
    candles = base.aggregate(bars, 5)
    out = {}
    ema = prev = None
    for i, (t, o, h, l, c) in enumerate(candles):
        old = ema
        ema = c if ema is None else ema+(c-ema)/3
        if i >= 3:
            out[t+300000] = (c, prev, c > max(x[2] for x in candles[i-3:i]) and c > ema,
                             c < min(x[3] for x in candles[i-3:i]) and c < ema,
                             c > ema and ema > old)
        prev = c
    return out


@dataclass
class Position:
    start: int
    stop: float
    target_qty: float
    qty: float = 0
    avg: float = 0
    cash: float = 0
    confirmed: bool = False
    reducing: bool = False
    adds: int = 0
    reductions: int = 0
    max_risk: float = 0

    def buy(self, price, desired, cost):
        unit_risk = price-self.stop+cost*(price+self.stop)
        if unit_risk <= 0:
            return
        used = self.qty*(self.avg-self.stop+cost*(self.avg+self.stop))
        qty = min(desired, max(0, 1-used)/unit_risk)
        if qty <= 1e-12:
            return
        self.avg = (self.avg*self.qty+price*qty)/(self.qty+qty)
        self.qty += qty
        self.cash -= qty*price*(1+cost)
        self.adds += 1
        self.max_risk = max(self.max_risk, self.qty*(self.avg-self.stop+cost*(self.avg+self.stop)))

    def sell(self, price, qty, cost):
        qty = min(qty, self.qty)
        if qty <= 1e-12:
            return
        self.cash += qty*price*(1-cost)
        self.qty -= qty
        self.reductions += 1


def new_position(t, price, atr, cost):
    distance = 2.4*atr
    stop = price-distance
    if stop <= 0 or distance <= 0:
        raise ValueError("invalid stop")
    return Position(t, stop, 1/(distance+cost*(price+stop)))


def replay(bars, policy, contexts, signals, start=START, end=END, cost=.0005):
    if policy not in POLICIES:
        raise ValueError("unknown policy")
    stage_in = policy in ("stage_entry", "stage_both")
    stage_out = policy in ("stage_exit", "stage_both")
    confirmed_only = policy == "confirmed"
    pos = None
    ctx = None
    used = False
    trades = []
    last_bar = None

    def close(price, t, reason):
        nonlocal pos
        pos.sell(price, pos.qty, cost)
        trades.append(dict(start=pos.start, end=t, r=pos.cash, reason=reason,
                           adds=pos.adds, reductions=pos.reductions, max_risk=pos.max_risk))
        pos = None

    def enter(t, price, atr, fraction, confirmed=False):
        nonlocal pos, used
        pos = new_position(t, price, atr, cost)
        pos.confirmed = confirmed
        pos.buy(price, pos.target_qty*fraction, cost)
        used = True

    for t, o, h, l, c in bars:
        if t+60000 > end:
            break
        last_bar = (t, c)
        previous = ctx
        if t in contexts:
            ctx = contexts[t]
            if previous and previous[0] == 1 and ctx[0] == -1:
                used = False
        if not ctx or t < start or t+60000 > end:
            continue
        direction, st, atr = ctx
        f = signals.get(t)  # last completed 5m, available at this open only
        flip_up = previous is not None and previous[0] == -1 and direction == 1
        flip_down = previous is not None and previous[0] == 1 and direction == -1

        # Existing protection is executed first when the opening price gaps through it.
        if pos and o <= pos.stop:
            close(o, t, "gap_stop")
        if pos and t-pos.start >= base.HORIZON*60000:
            close(o, t, "time")
        if pos and flip_down:
            close(o, t, "confirmed_down")

        if pos and flip_up:
            pos.confirmed = True
            if stage_in and not pos.reducing:
                pos.buy(o, pos.target_qty-pos.qty, cost)
        elif not pos and flip_up and not used:
            enter(t, o, atr, 1, True)

        if stage_in and direction == -1 and f:
            fc, fp, bull, bear, strong = f
            if not pos and not used and bull:
                enter(t, o, atr, .2)
            elif pos and not pos.confirmed:
                if bear:
                    close(o, t, "early_invalidated")
                elif strong and fc > fp and not pos.reducing:
                    pos.buy(o, min(.2*pos.target_qty, max(0, .8*pos.target_qty-pos.qty)), cost)

        if pos and stage_out and f:
            fc, fp, bull, bear, strong = f
            if bear:
                pos.reducing = True
            if pos.reducing and fc < fp:
                # Retain up to 20% of the original target for the ST exit.
                qty = min(.2*pos.target_qty, max(0, pos.qty-.2*pos.target_qty))
                pos.sell(o, qty, cost)

        if pos and l <= pos.stop:
            close(min(o, pos.stop), t, "stop")
        if confirmed_only:
            continue

        if direction == 1 and pos and pos.confirmed and l <= st:
            close(min(o, st), t, "st_touch")
            continue
        if direction == -1 and h >= st and not used:
            price = max(o, st)
            if not pos:
                enter(t, price, atr, 1)
            elif stage_in and not pos.reducing:
                pos.buy(price, pos.target_qty-pos.qty, cost)
            if pos and l <= pos.stop:
                close(pos.stop, t, "ambiguous_touch_stop")

    if pos and last_bar:
        close(last_bar[1], last_bar[0]+60000, "end")
    return trades


def latency_diagnostic(bars, contexts, signals, start=START, end=END):
    """Retrospective only. First matching 5m break inside the confirming 45m."""
    rows = []
    previous = None
    closes = {b[0]+60000: b[4] for b in bars}
    times = [b[0] for b in bars]
    for t, ctx in sorted(contexts.items()):
        if previous and ctx[0] != previous[0] and start <= t <= end:
            direction, _, atr = ctx
            candidates = [(s, f[0]) for s, f in signals.items()
                          if t-45*60000 < s <= t and f[2 if direction == 1 else 3]]
            if candidates and t in closes:
                s, price = min(candidates)
                advantage = (closes[t]-price)*direction
                fraction = None
                if t+base.HORIZON*60000 <= bars[-1][0]+60000:
                    path = bars[bisect_left(times, s):bisect_left(times, t+base.HORIZON*60000)]
                    extreme = max((b[2] if direction == 1 else -b[3]) for b in path)
                    total = extreme-price*direction
                    if total > 0:
                        fraction = max(0, advantage)/total
                rows.append(dict(direction=direction, lead_minutes=(t-s)/60000,
                                 price_advantage_atr=advantage/atr,
                                 fraction_before_confirmation=fraction))
            else:
                rows.append(dict(direction=direction, lead_minutes=None, price_advantage_atr=None,
                                 fraction_before_confirmation=None))
        previous = ctx
    out = {}
    for direction in (1, -1):
        sample = [r for r in rows if r["direction"] == direction]
        matched = [r for r in sample if r["lead_minutes"] is not None]
        fractions = [r["fraction_before_confirmation"] for r in matched
                     if r["fraction_before_confirmation"] is not None]
        out["up" if direction == 1 else "down"] = dict(
            flips=len(sample), matching_5m_breaks=len(matched),
            median_lead_minutes=median(r["lead_minutes"] for r in matched) if matched else None,
            median_price_advantage_atr=median(r["price_advantage_atr"] for r in matched) if matched else None,
            fraction_samples=len(fractions),
            median_fraction_before_confirmation=median(fractions) if fractions else None)
    return out


def summarize(trades):
    return dict(**base.metrics([x["r"] for x in trades]),
                max_modelled_risk_r=round(max((x["max_risk"] for x in trades), default=0), 6),
                mean_entries=round(sum(x["adds"] for x in trades)/len(trades), 3) if trades else None,
                mean_exits=round(sum(x["reductions"] for x in trades)/len(trades), 3) if trades else None)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    old = json.loads(base.MANIFEST.read_text())
    monthly_path = base.ROOT / "forPhan/nghien-cuu/ket-qua/holdout-202610-11-manifest.json"
    daily_path = base.ROOT / "forPhan/nghien-cuu/ket-qua/holdout-dec-entry-manifest.json"
    manifests = [base.MANIFEST, monthly_path, daily_path]
    combined = {"archives": [a for path in manifests for a in json.loads(path.read_text())["archives"]]}
    result = dict(scope="exploratory_previously_viewed_long_spot_not_native",
                  script_sha256=digest(__file__), base_sha256=digest(base.__file__),
                  manifest_sha256={p.name: digest(p) for p in manifests},
                  period_utc=["2026-10-01", "2026-12-18"],
                  assumptions={
                      "entry": "45m ST10/2.5; 5m break of prior 3 bars + EMA5 for early 20% steps, cap 80% before ST touch",
                      "exit": "5m bearish break and subsequent falling closes reduce 20% steps; ST touch or confirmed down exits rest",
                      "touch": "last confirmed 45m ST level, 1m OHLC; stop before touch on ambiguous minute",
                      "risk": "fixed 1R budget including modelled fees; initial stop 2.4 ATR10 from first fill; gap may exceed budget",
                      "costs": "5 and 10 bp per side, no separate slippage or order book",
                      "limits": "long only, 12h timeout, one attempt per downtrend; no live fills, no native parity; history already viewed"},
                  symbols={})
    for symbol in ("BTCUSDT", "ETHUSDT", "SOLUSDT"):
        bars = base.read_bars(symbol, combined)
        contexts, signals = st_context(bars), small_signals(bars)
        data = {"latency": latency_diagnostic(bars, contexts, signals), "cost_bps_per_side": {}}
        for bps in (5, 10):
            data["cost_bps_per_side"][str(bps)] = {}
            for policy in POLICIES:
                trades = replay(bars, policy, contexts, signals, cost=bps/10000)
                data["cost_bps_per_side"][str(bps)][policy] = summarize(trades)
        result["symbols"][symbol] = data
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False)+"\n")
    for symbol, data in result["symbols"].items():
        print(symbol, data["latency"], {p: (m["trades"], m["net_r"], m["max_closed_trade_dd_r"])
              for p, m in data["cost_bps_per_side"]["5"].items()})


if __name__ == "__main__":
    main()

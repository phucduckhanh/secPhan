#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Research-only causal entry variants on verified Binance OHLC.

All variants share next-open fills and the same close-based exit policy.
The ST-flip control is a proxy, not native secPhan or forPhan execution.
"""
import argparse
import hashlib
import json
from pathlib import Path

from pilot_priority_st import supertrend
from priority_coverage import MANIFEST, ARCHIVES, read_symbol, aggregate
from measure_priority_moves import move_blocks

ROOT = Path(__file__).resolve().parents[2]
VARIANTS = ("st_flip", "breakout10", "breakout20")
BASE = VARIANTS[0]
FRAMES = (15, 45, 60, 240)
HOLD = 40
COSTS = (5, 10, 20)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def features(bars, length, factor):
    st = supertrend(bars, length, factor)
    ema = []
    for b in bars:
        ema.append(b[4] if not ema else ema[-1] + 2 / 21 * (b[4] - ema[-1]))
    atr, previous, seed = [], None, []
    for b in bars:
        tr = b[2] - b[3] if previous is None else max(b[2]-b[3], abs(b[2]-previous), abs(b[3]-previous))
        if len(seed) < 14:
            seed.append(tr)
            atr.append(sum(seed) / 14 if len(seed) == 14 else None)
        else:
            atr.append((13 * atr[-1] + tr) / 14)
        previous = b[4]
    signals = {v: [0] * len(bars) for v in VARIANTS}
    for i in range(200, len(bars)):
        if st[i] and st[i-1] and st[i][0] != st[i-1][0]:
            signals[BASE][i] = st[i][0]
        for length in (10, 20):
            window = bars[i-length:i]
            close = bars[i][4]
            up = close > max(b[2] for b in window) and close > ema[i] > ema[i-1]
            down = close < min(b[3] for b in window) and close < ema[i] < ema[i-1]
            signals["breakout" + str(length)][i] = 1 if up else -1 if down else 0
    return signals, ema, atr


def replay(bars, signal, ema, atr, lo, hi):
    """Start flat, decide on close, fill next open. Never use a partial exit."""
    position = pending = None
    trades = []
    for i in range(max(200, lo), hi):
        if pending is not None:
            action, side, risk = pending
            price = bars[i][1]
            if action == "exit" and position:
                j, direction, entry, unit = position
                middle = bars[j:i]
                favorable = max([0] + [b[2]-entry if direction == 1 else entry-b[3] for b in middle] + [(price-entry)*direction])
                adverse = max([0] + [entry-b[3] if direction == 1 else b[2]-entry for b in middle] + [(entry-price)*direction])
                trades.append(dict(entry_bar=j, exit_bar=i, direction=direction, entry=entry,
                                   exit=price, risk=unit, mfe=favorable/unit, mae=adverse/unit))
                position = None
            elif action == "enter" and position is None and risk > 0:
                position = (i, side, price, risk)
            pending = None
        if position:
            j, side, entry, risk = position
            close = bars[i][4]
            if (close-entry)*side <= -risk or (close-ema[i])*side < 0 or i-j >= HOLD-1:
                pending = ("exit", side, risk)
        elif signal[i]:
            pending = ("enter", signal[i], 2 * atr[i])
    return trades


def metrics(trades, cost):
    rs = [((t["exit"]-t["entry"])*t["direction"] - t["entry"]*cost/10000) / t["risk"] for t in trades]
    wins, losses = sum(max(r, 0) for r in rs), sum(max(-r, 0) for r in rs)
    equity = peak = dd = 0
    for r in rs:
        equity += r
        peak = max(peak, equity)
        dd = max(dd, peak-equity)
    n = len(rs)
    return dict(trades=n, expectancy_r=sum(rs)/n if n else None,
                pf=wins/losses if losses else None, drawdown_r=dd,
                mfe_r=sum(t["mfe"] for t in trades)/n if n else None,
                mae_r=sum(t["mae"] for t in trades)/n if n else None)


def signal_metrics(signal, blocks):
    count = matched = moves = 0
    delays = []
    for a, end, direction, hit in blocks:
        events = [(i, signal[i]) for i in range(a, end) if signal[i]]
        count += len(events)
        moves += bool(direction)
        valid = [i for i, side in events if side == direction and hit is not None and i < hit]
        if valid:
            matched += 1
            delays.append(valid[0]-a)
    return dict(signals=count, strong_moves=moves, matched=matched, missed=moves-matched,
                precision=matched/count if count else None, recall=matched/moves if moves else None,
                latency_bars=sum(delays)/len(delays) if delays else None)


def evaluate(bars, length, factor, horizon):
    n = len(bars)
    signals, ema, atr = features(bars, length, factor)
    def score(lo, hi):
        blocks = move_blocks(bars, max(200, lo), hi, horizon)
        result = {}
        for v in VARIANTS:
            trades = replay(bars, signals[v], ema, atr, lo, hi)
            result[v] = dict(costs={str(c): metrics(trades, c) for c in COSTS},
                             signals=signal_metrics(signals[v], blocks))
        return result
    folds = []
    for cut in (60, 70, 80, 90):
        train_end, val_end, test_end = (n*(cut-10)//100, n*cut//100, n*(cut+10)//100)
        if train_end < 300 or val_end-train_end < 30 or test_end-val_end < 30:
            continue
        # A HOLD-bar gap prevents trade outcome overlap across selection boundaries.
        train = score(200, train_end-HOLD)
        val = score(train_end, val_end-HOLD)
        base = val[BASE]["costs"]["10"]
        eligible = [v for v in VARIANTS if train[v]["costs"]["10"]["trades"] >= 5
                    and val[v]["costs"]["10"]["trades"] >= 3
                    and val[v]["costs"]["10"]["drawdown_r"] <= 1.1 * base["drawdown_r"]]
        chosen = max(eligible, key=lambda v: val[v]["costs"]["10"]["expectancy_r"]
                     - 0.25*val[v]["costs"]["10"]["drawdown_r"]/val[v]["costs"]["10"]["trades"]) if eligible else BASE
        test = score(val_end, test_end)
        folds.append(dict(train=[200, train_end-HOLD], validation=[train_end, val_end-HOLD],
                          oos=[val_end, test_end], selected=chosen, fallback=not bool(eligible),
                          validation_metrics=val, oos_metrics=test))
    return folds


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--manifest", type=Path, default=MANIFEST)
    p.add_argument("--archives", type=Path, default=ARCHIVES)
    a = p.parse_args()
    manifest = json.loads(a.manifest.read_text())
    results = []
    for symbol in sorted({r["symbol"] for r in manifest["archives"]}):
        raw = read_symbol(symbol, manifest, a.archives)
        for minutes in FRAMES:
            bars = list(aggregate(raw, minutes))
            length, factor = (14, 2.0) if symbol == "ETHUSDT" and minutes == 45 else (10, 2.5) if minutes == 45 else (10, 3.0)
            horizon = {15: 12, 45: 10, 60: 10, 240: 8}[minutes]
            results.append(dict(symbol=symbol, minutes=minutes, bars=len(bars),
                                first_ms=bars[0][0], last_ms=bars[-1][0],
                                st_control=[length, factor], folds=evaluate(bars, length, factor, horizon)))
    report = dict(scope="research_proxy_not_native_secPhan_or_forPhan", source="BINANCE_SPOT",
                  manifest_sha256=digest(a.manifest), script_sha256=digest(Path(__file__)),
                  dependencies_sha256={name: digest(Path(__file__).with_name(name)) for name in
                      ("pilot_priority_st.py", "priority_coverage.py", "measure_priority_moves.py")},
                  costs_bps_assumed_round_trip=COSTS, max_hold_bars=HOLD,
                  rules=["ST flip or close breakout of prior 10/20 bars with EMA20 slope",
                         "Next-open fills; close-based 2 ATR14 loss, EMA20 reversal or 40-bar timeout",
                         "Selection uses validation expectancy minus drawdown penalty; 10% drawdown tolerance",
                         "Strong moves use independent non-overlapping ATR blocks; ambiguous blocks excluded"],
                  limits=["All historical windows have been inspected during research",
                          "Control is simplified ST, not the native secPhan trade engine",
                          "No intrabar stops, lower-timeframe exits, execution or native Pine parity",
                          "Spot shorts may not be executable; costs are assumptions",
                          "No promotion or live trading authorization"], results=results, promotion=False)
    a.out.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print("Saved", len(results), "research combinations")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exploratory closed-bar ST signals against independent, fixed-window moves.

No Pine parity or execution claim. Each block starts at a known close and ATR.
Only the subsequent bars determine the label. Ambiguous intrabar hits are excluded.
"""
import argparse
import json
from pathlib import Path
from statistics import mean
import sys

from pilot_priority_st import (BASE, PARAMS, MANIFEST, ARCHIVES, aggregate,
                               read_symbol, supertrend, replay, metrics)
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "nghien-cuu"))
from forphan_research_catalog import FRAMES


def atr_series(bars, length=14):
    out = []
    seed = []
    atr = previous = None
    for _, _, high, low, close, _ in bars:
        tr = high - low if previous is None else max(high-low, abs(high-previous), abs(low-previous))
        if atr is None:
            seed.append(tr)
            if len(seed) == length:
                atr = sum(seed) / length
        else:
            atr = (atr * (length-1) + tr) / length
        out.append(atr)
        previous = close
    return out


def move_blocks(bars, start, end, horizon=12):
    """Non-overlapping blocks. Return (anchor, end-exclusive, direction, hit).

    A direction requires 2 ATR favorable before 1 ATR adverse. Signals on
    the hit bar are too late. Unknown intrabar order excludes the block.
    """
    if horizon < 2:
        raise ValueError("horizon must be >= 2")
    atr = atr_series(bars)
    blocks = []
    for a in range(start, end-horizon, horizon+1):
        if atr[a] is None or atr[a] <= 0:
            continue
        price, unit = bars[a][4], atr[a]
        up = down = True
        direction, hit, ambiguous = 0, None, False
        for i in range(a+1, a+horizon+1):
            hi, lo = bars[i][2], bars[i][3]
            up_target, up_stop = hi >= price+2*unit, lo <= price-unit
            dn_target, dn_stop = lo <= price-2*unit, hi >= price+unit
            if (up and up_target and up_stop) or (down and dn_target and dn_stop):
                ambiguous = True
                break
            if up and up_target:
                direction, hit = 1, i
                break
            if down and dn_target:
                direction, hit = -1, i
                break
            up = up and not up_stop
            down = down and not dn_stop
        if not ambiguous:
            blocks.append((a, a+horizon+1, direction, hit))
    return blocks


def signal_metrics(st, blocks):
    signals = {i: st[i][0] for i in range(1, len(st))
               if st[i] is not None and st[i-1] is not None and st[i][0] != st[i-1][0]}
    total = matched = moves = 0
    delays = []
    for a, end, direction, hit in blocks:
        moves += direction != 0
        events = [(i, signals[i]) for i in range(a, end) if i in signals]
        total += len(events)
        valid = [i for i, d in events if d == direction and hit is not None and i < hit]
        if direction and valid:
            matched += 1
            delays.append(valid[0]-a)
    return dict(signals=total, strong_moves=moves, matched=matched,
                precision=matched/total if total else None,
                recall=matched/moves if moves else None, missed=moves-matched,
                latency_bars=mean(delays) if delays else None)


def evaluate(bars, horizon):
    n = len(bars)
    if n < 250:
        return []
    states = {p: supertrend(bars, *p) for p in PARAMS}
    trades = {p: replay(bars, *p) for p in PARAMS}
    folds = []
    for cut in (60, 70, 80, 90):
        train_end, val_end, test_end = [n*x//100 for x in (cut-10, cut, cut+10)]
        if train_end < 200 or test_end <= val_end:
            continue
        val_blocks = move_blocks(bars, train_end, val_end, horizon)
        test_blocks = move_blocks(bars, val_end, test_end, horizon)
        val = {p: metrics(trades[p], train_end, val_end) for p in PARAMS}
        train = {p: metrics(trades[p], 200, train_end) for p in PARAMS}
        eligible = [p for p in PARAMS if train[p]["trades"] >= 5 and val[p]["trades"] >= 3
                    and val[p]["drawdown_r"] <= val[BASE]["drawdown_r"]*1.1]
        chosen = max(eligible, key=lambda p: val[p]["expectancy_r"] - 0.25*val[p]["drawdown_r"]/val[p]["trades"]) if eligible else BASE
        def report(p, lo, hi, blocks):
            return dict(parameters=list(p), trade_metrics=metrics(trades[p], lo, hi),
                        signal_metrics=signal_metrics(states[p], blocks))
        folds.append(dict(train=[200, train_end], validation_range=[train_end, val_end],
                          oos=[val_end, test_end], selection_fallback=not bool(eligible),
                          validation=report(chosen, train_end, val_end, val_blocks),
                          oos_candidate=report(chosen, val_end, test_end, test_blocks),
                          oos_chart_st_baseline=report(BASE, val_end, test_end, test_blocks)))
    return folds


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, default=MANIFEST)
    parser.add_argument("--archives", type=Path, default=ARCHIVES)
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text())
    results = []
    for symbol in sorted({r["symbol"] for r in manifest["archives"]}):
        raw = read_symbol(symbol, manifest, args.archives)
        for frame, spec in FRAMES.items():
            bars = list(aggregate(raw, spec["minutes"], frame == "W"))
            results.append(dict(symbol=symbol, frame=spec["name"], bars=len(bars),
                                horizon=spec["horizon"], folds=evaluate(bars, spec["horizon"])))
    args.out.write_text(json.dumps(dict(scope="PROXY_chart_ST_not_secPhan_or_forPhan_Pine",
        source="BINANCE_SPOT", cost_bps_assumed=5, horizons="research catalog per timeframe",
        label="fixed non-overlapping blocks; 2 ATR favorable before 1 ATR adverse; ambiguous excluded",
        limitations=["Fewer than 250 bars or insufficient folds yields no OOS result",
                     "Chart-only ST; no Pine parity, lower-timeframe exits or advisory events",
                     "Fixed anchor sampling and omitted ambiguous blocks can bias estimates",
                     "Two-sided analytical trades; spot shorts may be unavailable",
                     "OOS excludes crossing trades; no native release evidence"],
        results=results), indent=2, allow_nan=False) + "\n")
    print("saved", len(results), "symbol/timeframe results")


if __name__ == "__main__":
    main()

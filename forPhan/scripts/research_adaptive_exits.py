#!/usr/bin/env python3
# © 2026 @phucduckhanh · forPhan · Bảo lưu mọi quyền.
"""Exploratory paired exits. Uses the same opportunities as research_dynamic_tp."""
import argparse
import hashlib
import json
from pathlib import Path

import research_dynamic_tp as base

OUT = base.ROOT / "forPhan/nghien-cuu/ket-qua/adaptive-exits-20261218.json"
POLICIES = (
    "fixed_2R", "fixed_ladder", "adaptive_allocation",
    "fixed_delay0", "fixed_delay1", "adaptive_delay",
    "adaptive_prices", "fixed_allocation_adaptive_delay",
)


def features(bars):
    candles = base.aggregate(bars, 5)
    result = {}
    ema = atr = prev_close = None
    seed = []
    for i, (t, o, h, l, c) in enumerate(candles):
        old_ema = ema
        ema = c if ema is None else ema + (c-ema)/3
        tr = h-l if prev_close is None else max(h-l, abs(h-prev_close), abs(l-prev_close))
        if atr is None:
            seed.append(tr)
            if len(seed) == 14:
                atr = sum(seed)/14
        else:
            atr = (atr*13+tr)/14
        if i >= 3 and atr is not None:
            result[t+300000] = {
                "close": c, "open": o, "level": min(x[3] for x in candles[i-3:i]),
                "strong": c > ema and ema > old_ema,
                "atr": atr,
                "projection": max(x[2] for x in candles[max(0, i-11):i+1]) + 0.5*atr,
            }
        prev_close = c
    return result


def simulate(bars, i, risk, feats, policy):
    if policy not in POLICIES or risk <= 0 or i + base.HORIZON > len(bars):
        raise ValueError("invalid simulation")
    entry = bars[i][1]
    stop = entry-risk
    remaining = 1.0
    pnl = -base.COST * entry
    targets = [entry + x*risk for x in (1, 2, 3)]
    hit = set()
    pending = None
    wait = 0
    waited = 0
    scheduled = False
    last = feats.get(bars[i][0], {})
    reversal = policy in ("fixed_delay0", "fixed_delay1", "adaptive_delay",
                          "adaptive_prices", "fixed_allocation_adaptive_delay")
    fixed_fraction = policy in ("fixed_ladder", "fixed_allocation_adaptive_delay")

    def sell(price, fraction):
        nonlocal pnl, remaining
        fraction = min(fraction, remaining)
        pnl += fraction*(price-entry) - base.COST*fraction*price
        remaining -= fraction

    for j in range(i, i+base.HORIZON):
        t, o, h, l, c = bars[j]
        if scheduled:
            sell(o, remaining)
            break
        if l <= stop:
            sell(min(o, stop), remaining)
            break
        if policy == "fixed_2R":
            if h >= entry+2*risk:
                sell(entry+2*risk, remaining)
                break
        else:
            for k, target in enumerate(targets):
                if k in hit or h < target:
                    continue
                hit.add(k)
                if k == 2:
                    fraction = remaining
                elif fixed_fraction:
                    fraction = .3
                elif k == 0:
                    fraction = .2 if last.get("strong", False) else .4
                else:
                    fraction = .3 if last.get("strong", False) else .5
                sell(target, fraction)
            if remaining < 1e-9:
                break
            f = feats.get(t+60000)
            if f is not None:
                last = f
                if reversal and 0 in hit:
                    if pending is not None:
                        if f["close"] < pending:
                            waited += 1
                            scheduled = waited >= wait
                        else:
                            pending = None
                            waited = 0
                    elif f["close"] < f["level"]:
                        if policy == "fixed_delay0":
                            wait = 0
                        elif policy == "fixed_delay1":
                            wait = 1
                        else:
                            # A decisive break acts at the next open.
                            wait = 0 if (f["level"]-f["close"] >= .25*f["atr"]
                                         and f["close"] < f["open"]) else 1
                        if wait == 0:
                            scheduled = True
                        else:
                            pending = f["level"]
                            waited = 0
                if policy == "adaptive_prices":
                    # Reprice only unfilled targets after a completed 5m candle.
                    span = min(3.4, max(2.6, (f["projection"]-entry)/risk))
                    for k, part in enumerate((1/3, 2/3, 1)):
                        candidate = entry + span*part*risk
                        if k not in hit and candidate > f["close"]:
                            targets[k] = candidate
        if j+1 == i+base.HORIZON:
            sell(c, remaining)
    return pnl/risk


def run(bars):
    opportunities = base.entries_45m(bars)
    feats = features(bars)
    rows = [(i, {p: simulate(bars, i, risk, feats, p) for p in POLICIES})
            for i, risk in opportunities]
    start, end = bars[0][0], bars[-1][0]+60000
    span = end-start

    def section(a, b):
        lo, hi = start+span*a//100, start+span*b//100
        return [r for i, r in rows if lo <= bars[i][0] and bars[i][0]+base.HORIZON*60000 <= hi]

    def score(rs):
        return {p: base.metrics([r[p] for r in rs]) for p in POLICIES}

    folds, pooled = [], []
    for train_end, valid_end, test_end in ((20,40,60), (40,60,80), (60,80,100)):
        train, valid, test = section(0,train_end), section(train_end,valid_end), section(valid_end,test_end)
        folds.append({"boundaries_percent": [0,train_end,valid_end,test_end],
                      "train": score(train), "validation": score(valid), "oos": score(test)})
        pooled.extend(test)
    return {"bars_1m": len(bars), "opportunities": len(rows), "folds": folds,
            "pooled_oos": score(pooled), "all_period": score([r for _, r in rows])}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=OUT)
    parser.add_argument("--cost-bps-per-side", type=float, default=5)
    args = parser.parse_args()
    if not 0 <= args.cost_bps_per_side <= 10000:
        parser.error("cost must be between 0 and 10000 bps")
    base.COST = args.cost_bps_per_side/10000
    manifest = json.loads(base.MANIFEST.read_text())
    result = {"scope": "exploratory_long_spot_proxy_previously_viewed",
              "cost_bps_per_side": args.cost_bps_per_side,
              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "base_sha256": hashlib.sha256(Path(base.__file__).read_bytes()).hexdigest(),
              "manifest_sha256": hashlib.sha256(base.MANIFEST.read_bytes()).hexdigest(),
              "assumptions": {
                  "entry": "45m ST 10/2.5 flip, next 1m open; 200 bar warmup",
                  "stop": "2.4 x 45m ATR10, fixed; stop first on ambiguous minute",
                  "allocation": "20/40% at TP1 and 30/50% at TP2 of original size by completed 5m EMA5 strength",
                  "adaptive_delay": "0 extra bars if break exceeds 0.25 ATR5 with bearish body, else 1 extra 5m close below original break",
                  "adaptive_prices": "project 12-bar 5m high + 0.5 ATR5; clamp span 2.6-3.4R; reprice unfilled targets on 5m close only",
                  "execution": "target at level, scheduled exit next 1m open, gap stop at worse open; 12h window",
                  "limitations": "no live fills, shorts, order book or slippage; closed-trade drawdown; no selection of defaults"},
              "symbols": {}}
    for symbol in ("BTCUSDT", "ETHUSDT", "SOLUSDT"):
        result["symbols"][symbol] = run(base.read_bars(symbol, manifest))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False)+"\n")
    for symbol, data in result["symbols"].items():
        print(symbol, {p: m["net_r"] for p, m in data["pooled_oos"].items()})


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# © 2026 @phucduckhanh · forPhan · Bảo lưu mọi quyền.
"""Research-only paired long Spot exits on verified Binance 1m archives.

All policies share entries, initial stops and a fixed 12h opportunity window.
This is a proxy, not native Pine execution or a portfolio simulation.
"""
import argparse
import csv
import hashlib
import json
import math
import zipfile
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[2]
RESULT = ROOT / "forPhan/nghien-cuu/ket-qua/dynamic-tp-20261218.json"
MANIFEST = ROOT / "forPhan/nghien-cuu/ket-qua/priority-binance-manifest.json"
HORIZON = 720
COST = 0.0005  # assumed 5 bp per side, applied to traded notional
POLICIES = ("fixed_2R", "fixed_ladder", "adaptive_targets", "dynamic_0", "dynamic_1", "dynamic_2")


def read_bars(symbol, manifest):
    bars = []
    entries = sorted((x for x in manifest["archives"] if x["symbol"] == symbol),
                     key=lambda x: x["month"])
    if not entries:
        raise ValueError("missing archives")
    for item in entries:
        path = ROOT / "du-lieu/binance/forphan-priority" / f"{symbol}-1m-{item['month']}.zip"
        if hashlib.sha256(path.read_bytes()).hexdigest() != item["sha256"]:
            raise ValueError(f"hash mismatch {path}")
        with zipfile.ZipFile(path) as archive:
            with archive.open(archive.namelist()[0]) as stream:
                for row in csv.reader(line.decode() for line in stream):
                    t = int(row[0])
                    if t > 10**14:
                        t //= 1000
                    o, h, l, c = map(float, row[1:5])
                    if not all(math.isfinite(x) and x > 0 for x in (o, h, l, c)):
                        raise ValueError("invalid OHLC")
                    if not l <= min(o, c) <= max(o, c) <= h:
                        raise ValueError("inconsistent OHLC")
                    if t % 60000 or (bars and t - bars[-1][0] != 60000):
                        raise ValueError("missing or unordered minute")
                    bars.append((t, o, h, l, c))
    return bars


def aggregate(bars, minutes):
    out = []
    width = minutes * 60000
    i = 0
    while i < len(bars):
        start = bars[i][0] // width * width
        j = i + 1
        while j < len(bars) and bars[j][0] < start + width:
            j += 1
        if j - i == minutes and bars[i][0] == start:
            out.append((start, bars[i][1], max(x[2] for x in bars[i:j]),
                        min(x[3] for x in bars[i:j]), bars[j-1][4]))
        i = j
    return out


def entries_45m(bars):
    """Supertrend proxy 10/2.5, Wilder ATR. Enter next minute open after flip."""
    candles = aggregate(bars, 45)
    atr = upper = lower = prev_close = None
    direction = -1
    tr_seed = []
    index = {b[0]: i for i, b in enumerate(bars)}
    opportunities = []
    next_allowed = 0
    for k, (t, o, h, l, c) in enumerate(candles):
        tr = h-l if prev_close is None else max(h-l, abs(h-prev_close), abs(l-prev_close))
        if atr is None:
            tr_seed.append(tr)
            if len(tr_seed) < 10:
                prev_close = c
                continue
            atr = mean(tr_seed)
        else:
            atr = (atr * 9 + tr) / 10
        mid = (h+l)/2
        bu, bl = mid + 2.5*atr, mid - 2.5*atr
        old_dir = direction
        if upper is None:
            upper, lower = bu, bl
        else:
            upper = bu if bu < upper or prev_close > upper else upper
            lower = bl if bl > lower or prev_close < lower else lower
            direction = (1 if c > upper else -1) if old_dir == -1 else (-1 if c < lower else 1)
        prev_close = c
        entry_i = index.get(t + 45*60000)
        if k >= 200 and old_dir == -1 and direction == 1 and entry_i is not None:
            if entry_i >= next_allowed and entry_i + HORIZON < len(bars):
                # Stop distance uses only ATR available at the signal close.
                opportunities.append((entry_i, 2.4 * atr))
                next_allowed = entry_i + HORIZON
    return opportunities


def features_5m(bars):
    """Only completed 5m candles can affect the following minute."""
    candles = aggregate(bars, 5)
    features = {}
    ema = None
    for i, (t, o, h, l, c) in enumerate(candles):
        old_ema = ema
        ema = c if ema is None else ema + (c-ema)/3  # EMA 5
        if i >= 3:
            level = min(x[3] for x in candles[i-3:i])
            features[t + 5*60000] = (c, level, old_ema is not None and c > ema and ema > old_ema)
    return features


def simulate(bars, entry_i, risk, features, policy):
    """Returns net R. Stops take priority on ambiguous 1m bars."""
    entry = bars[entry_i][1]
    if risk <= 0:
        raise ValueError("invalid risk")
    stop = entry-risk
    remaining = 1.0
    pnl = -COST * entry
    hit = set()
    pending_level = None
    waited = 0
    scheduled = False
    strong = features.get(bars[entry_i][0], (None, None, False))[2]
    delay = int(policy[-1]) if policy.startswith("dynamic_") else None

    def sell(price, fraction):
        nonlocal pnl, remaining
        fraction = min(fraction, remaining)
        pnl += fraction * (price-entry) - COST * fraction * price
        remaining -= fraction

    for i in range(entry_i, entry_i + HORIZON):
        t, o, h, l, c = bars[i]
        if scheduled:
            sell(o, remaining)
            break
        if l <= stop:
            sell(min(o, stop), remaining)
            break
        if policy == "fixed_2R":
            if h >= entry + 2*risk:
                sell(entry + 2*risk, remaining)
                break
        else:
            # Use the latest completed 5m feature known at this minute's open.
            for target, idx in ((1, 1), (2, 2), (3, 3)):
                if idx in hit or h < entry + target*risk:
                    continue
                hit.add(idx)
                if idx == 3:
                    fraction = remaining
                elif policy == "fixed_ladder":
                    fraction = 0.3
                elif idx == 1:
                    fraction = 0.2 if strong else 0.4
                else:
                    fraction = 0.3 if strong else 0.5
                sell(entry + target*risk, fraction)
                if remaining < 1e-9:
                    return pnl/risk
            # A feature closed at this minute's end is usable from the next minute.
            feature = features.get(t + 60000)
            if feature is not None:
                close5, level, strong = feature
                if delay is not None and 1 in hit:
                    if pending_level is not None:
                        if close5 < pending_level:
                            waited += 1
                            if waited >= delay:
                                scheduled = True
                        else:
                            pending_level = None
                            waited = 0
                    elif close5 < level:
                        if delay == 0:
                            scheduled = True
                        else:
                            pending_level = level
                            waited = 0
        if i + 1 == entry_i + HORIZON:
            sell(c, remaining)
    return pnl/risk


def metrics(rs):
    gains = sum(x for x in rs if x > 0)
    losses = -sum(x for x in rs if x < 0)
    equity = peak = dd = 0.0
    for x in rs:
        equity += x
        peak = max(peak, equity)
        dd = max(dd, peak-equity)
    return {"trades": len(rs), "net_r": round(sum(rs), 4),
            "expectancy_r": round(mean(rs), 5) if rs else None,
            "pf": round(gains/losses, 4) if losses else None,
            "max_closed_trade_dd_r": round(dd, 4)}


def run_symbol(bars):
    opps = entries_45m(bars)
    features = features_5m(bars)
    results = [(i, {p: simulate(bars, i, risk, features, p) for p in POLICIES})
               for i, risk in opps]
    start, end = bars[0][0], bars[-1][0] + 60000
    span = end-start
    def section(a, b):
        lo, hi = start + span*a//100, start + span*b//100
        return [r for i, r in results if lo <= bars[i][0] and bars[i][0]+HORIZON*60000 <= hi]
    def score(rows):
        return {p: metrics([r[p] for r in rows]) for p in POLICIES}
    folds = []
    selected_oos = []
    for train_end, valid_end, test_end in ((20,40,60), (40,60,80), (60,80,100)):
        train = score(section(0, train_end))
        valid = score(section(train_end, valid_end))
        test_rows = section(valid_end, test_end)
        test = score(test_rows)
        base = valid["fixed_2R"]
        # Predeclared simple validation rule, with no OOS selection.
        eligible = [p for p in POLICIES if valid[p]["trades"] >= 10
                    and valid[p]["expectancy_r"] is not None
                    and valid[p]["max_closed_trade_dd_r"] <= 1.1*base["max_closed_trade_dd_r"]]
        chosen = max(eligible, key=lambda p: valid[p]["expectancy_r"]) if eligible else "fixed_2R"
        selected_oos.extend(r[chosen] for r in test_rows)
        folds.append({"percent_boundaries": [0,train_end,valid_end,test_end],
                      "train": train, "validation": valid, "oos": test, "chosen": chosen})
    return {"bars_1m": len(bars), "first_ms": start, "end_ms": end,
            "opportunities": len(opps), "all_period": score([r for _, r in results]),
            "folds": folds, "selected_oos": metrics(selected_oos)}


def main():
    global COST
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=RESULT)
    parser.add_argument("--cost-bps-per-side", type=float, default=5)
    args = parser.parse_args()
    if not math.isfinite(args.cost_bps_per_side) or args.cost_bps_per_side < 0:
        parser.error("cost must be finite and nonnegative")
    COST = args.cost_bps_per_side / 10000
    manifest = json.loads(MANIFEST.read_text())
    result = {"scope": "research_proxy_long_spot_only_not_native_pine",
              "assumptions": {"entry": "next 1m open after 45m ST 10/2.5 flip, 200 bar warmup",
              "risk": "2.4 x ST ATR10 at signal close",
              "stop": "2.4 x ST ATR10; static, no trailing",
              "horizon_minutes": HORIZON, "cost_per_side": COST,
              "fill": "stop first on ambiguous minute, stop gap at open, target at level",
              "dynamic": "after TP1, 5m close below previous 3 lows; wait N more 5m closes below initial level, exit remainder next 1m open",
              "allocation": "dynamic: TP1 20/40%, TP2 30/50% of initial size by last completed 5m EMA strength, TP3 remainder",
              "limitations": "no order book, funding, shorting or live fills; closed-trade drawdown; fixed opportunity windows; previously viewed data"},
              "manifest_sha256": hashlib.sha256(MANIFEST.read_bytes()).hexdigest(),
              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "symbols": {}}
    for symbol in ("BTCUSDT", "ETHUSDT", "SOLUSDT"):
        result["symbols"][symbol] = run_symbol(read_bars(symbol, manifest))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n")
    print(args.out)
    for symbol, data in result["symbols"].items():
        print(symbol, data["all_period"])
        print("OOS selected", data["selected_oos"], "choices", [f["chosen"] for f in data["folds"]])


if __name__ == "__main__":
    main()

"""Fail-closed research proxy for the Pine forPhan breakout modes.

This is deliberately not a release engine: it reproduces the documented
breakout/momentum policy on raw OHLCV and labels its output PROXY until Pine
fixtures are reconciled bar-for-bar.
"""
from __future__ import annotations

import argparse, csv, json
from pathlib import Path
from statistics import mean

MODES = {"Bắt nhịp mạnh": (10, False), "Cân bằng": (20, True), "Bảo toàn": (30, True)}

def sma(xs, n, i):
    if i + 1 < n: return None
    return mean(xs[i - n + 1:i + 1])

def linreg_endpoint(xs):
    """Return ta.linreg(source, len(xs), 0), not the slope.

    Pine's ta.linreg() returns the fitted value at the last sample.  The
    previous proxy used only the slope, which changed the sign and scale of
    the momentum condition relative to the indicator.
    """
    n = len(xs); mx = (n - 1) / 2
    my = mean(xs); den = sum((x - mx) ** 2 for x in range(n))
    slope = sum((x - mx) * (y - my) for x, y in enumerate(xs)) / den if den else 0.0
    return (my - slope * mx) + slope * (n - 1)


def rolling_base(close, high, low, i):
    if i + 1 < 20:
        return None
    return ((max(high[i - 19:i + 1]) + min(low[i - 19:i + 1])) / 2 + mean(close[i - 19:i + 1])) / 2


def momentum_at(close, high, low, i):
    if i + 1 < 39:
        return None
    values = []
    for j in range(i - 19, i + 1):
        base = rolling_base(close, high, low, j)
        if base is None:
            return None
        values.append(close[j] - base)
    return linreg_endpoint(values)


def momentum_series(close, high, low):
    bases = [rolling_base(close, high, low, i) for i in range(len(close))]
    result = [None] * len(close)
    for i in range(38, len(close)):
        values = [close[j] - bases[j] for j in range(i - 19, i + 1)]
        result[i] = linreg_endpoint(values)
    return result

def load(path):
    with path.open() as f: return [{k: float(v) if k != "time" else int(v) for k, v in r.items()} for r in csv.DictReader(f)]

def run(rows, length, require_activity):
    close = [r["close"] for r in rows]; high = [r["high"] for r in rows]; low = [r["low"] for r in rows]; vol = [r["volume"] for r in rows]
    momenta = momentum_series(close, high, low)
    trades = []; position = 0; entry = stop = target = entry_i = None; best = worst = None
    for i in range(55, len(rows)):
        atr_values = [max(high[j]-low[j], abs(high[j]-close[j-1]), abs(low[j]-close[j-1])) for j in range(i-13, i+1)]
        atr = mean(atr_values); vma = sma(vol, 20, i)
        mom = momenta[i]
        prev_mom = momenta[i - 1]
        if mom is None or prev_mom is None:
            continue
        activity = vma is not None and vol[i] >= vma
        momentum_up = mom > 0 and mom > prev_mom
        momentum_down = mom < 0 and mom < prev_mom
        long_signal = close[i] > max(high[i-length:i]) and momentum_up and (activity or not require_activity)
        short_signal = close[i] < min(low[i-length:i]) and momentum_down and (activity or not require_activity)
        if position:
            hit = (position == 1 and (low[i] <= stop or high[i] >= target)) or (position == -1 and (high[i] >= stop or low[i] <= target))
            best = max(best, high[i]) if position == 1 else min(best, low[i])
            worst = min(worst, low[i]) if position == 1 else max(worst, high[i])
            if hit:
                exit_px = stop if (position == 1 and low[i] <= stop) or (position == -1 and high[i] >= stop) else target
                r = (exit_px - entry) * position / max(abs(entry - stop), 1e-12)
                risk = max(abs(entry - stop), 1e-12)
                trades.append({"entry": rows[entry_i]["time"], "exit": rows[i]["time"], "r": r,
                               "mfe_r": abs(best-entry)/risk, "mae_r": abs(worst-entry)/risk,
                               "strong_move": (best-entry) * position >= 2*risk})
                position = 0
        if not position and (long_signal or short_signal):
            position = 1 if long_signal else -1; entry = close[i]; entry_i = i; best = worst = entry
            stop = entry - position * 1.8 * atr; target = entry + position * 3.0 * atr
    rs = [x["r"] for x in trades]; wins = [x for x in rs if x > 0]; losses = [-x for x in rs if x < 0]
    equity = peak = dd = 0.0
    for r in rs: equity += r; peak = max(peak, equity); dd = max(dd, peak-equity)
    strong = [x for x in trades if x["strong_move"]]
    return {"label": "PROXY", "trades": len(rs), "win_rate": len(wins)/len(rs) if rs else 0,
            "expectancy_r": mean(rs) if rs else 0, "profit_factor": sum(wins)/sum(losses) if losses else (float("inf") if wins else 0),
            "max_drawdown_r": dd, "avg_mfe_r": mean(x["mfe_r"] for x in trades) if trades else 0,
            "avg_mae_r": mean(x["mae_r"] for x in trades) if trades else 0,
            "fraction_trades_reaching_2r": len(strong)/len(trades) if trades else 0}

def rolling(rows):
    # Last fifth held out from rolling research. Earlier windows advance by 10%.
    step = len(rows) // 10
    if step < 100:
        raise ValueError("too few bars for rolling windows")
    folds = []
    for i in range(4):
        window = rows[i*step:(i+5)*step]
        folds.append(dict(start=window[0]["time"], end=window[-1]["time"],
                          **walk_forward(window)))
    return folds


def walk_forward(rows):
    cut1, cut2 = len(rows) * 3 // 5, len(rows) * 4 // 5
    train, valid, test = rows[:cut1], rows[cut1:cut2], rows[cut2:]
    train_scores = {mode: run(train, *policy) for mode, policy in MODES.items()}
    chosen = max(train_scores, key=lambda mode: train_scores[mode]["expectancy_r"] - 0.25 * train_scores[mode]["max_drawdown_r"])
    validation = run(valid, *MODES[chosen]); out_of_sample = run(test, *MODES[chosen])
    return {"label": "PROXY_WALK_FORWARD", "chosen_on_train": chosen,
            "train": train_scores[chosen], "validation": validation, "out_of_sample": out_of_sample}

def main():
    p = argparse.ArgumentParser(); p.add_argument("paths", nargs="+", type=Path); p.add_argument("--out", type=Path, default=Path("out/forphan-proxy.json")); a = p.parse_args()
    result = {str(path): {"modes": {mode: run(load(path), *policy) for mode, policy in MODES.items()},
                          "rolling_proxy": rolling(load(path)), "walk_forward": walk_forward(load(path))} for path in a.paths}
    a.out.parent.mkdir(parents=True, exist_ok=True); a.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n"); print(json.dumps(result, indent=2, ensure_ascii=False))
if __name__ == "__main__": main()

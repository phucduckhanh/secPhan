#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Evaluate causal entry filters on captured native events. Research only.

Accepted entries inherit their original native exits. A full Pine replay is
required before treating this counterfactual as a candidate implementation.
"""
import argparse
import hashlib
import json
from pathlib import Path

from tv_audit_capture import align, read_capture, sha, SOURCES, trade_metrics, strong_move_metrics

BASE = "native"
VARIANTS = (BASE, "adx14", "efficiency10", "both")


def features(rows):
    """Wilder-smoothed DMI/ADX and signed close-path efficiency, using past bars."""
    n = len(rows)
    adx, plus, minus, efficiency = ([None] * n for _ in range(4))
    tr, dm_pos, dm_neg = [], [], []
    atr = up_avg = down_avg = adx_avg = None
    dx_seed = []
    changes = []
    for i in range(1, n):
        a, b = rows[i-1], rows[i]
        up, down = b["h"] - a["h"], a["l"] - b["l"]
        t = max(b["h"]-b["l"], abs(b["h"]-a["c"]), abs(b["l"]-a["c"]))
        p, m = (up if up > down and up > 0 else 0), (down if down > up and down > 0 else 0)
        if atr is None:
            tr.append(t)
            dm_pos.append(p)
            dm_neg.append(m)
            if len(tr) == 14:
                atr, up_avg, down_avg = (sum(x)/14 for x in (tr, dm_pos, dm_neg))
        else:
            atr, up_avg, down_avg = ((13*x+y)/14 for x, y in ((atr,t),(up_avg,p),(down_avg,m)))
        if atr is not None and atr > 0:
            plus[i], minus[i] = 100*up_avg/atr, 100*down_avg/atr
            den = plus[i] + minus[i]
            dx = 100*abs(plus[i]-minus[i])/den if den else 0
            if adx_avg is None:
                dx_seed.append(dx)
                if len(dx_seed) == 14:
                    adx_avg = sum(dx_seed)/14
            else:
                adx_avg = (13*adx_avg+dx)/14
            adx[i] = adx_avg
        changes.append(abs(b["c"]-a["c"]))
        if i >= 10:
            path = sum(changes[-10:])
            efficiency[i] = (b["c"]-rows[i-10]["c"])/path if path else 0
    return adx, plus, minus, efficiency


def accepts(variant, side, i, feature):
    adx, plus, minus, efficiency = feature
    dmi_ok = (adx[i] is not None and adx[i] >= 20 and plus[i] is not None
              and (plus[i]-minus[i])*side > 0)
    eff_ok = efficiency[i] is not None and efficiency[i]*side >= .30
    return {BASE: True, "adx14": dmi_ok, "efficiency10": eff_ok,
            "both": dmi_ok and eff_ok}[variant]


def filtered_rows(rows, variant, feature):
    """Preserve each accepted native trade's original exit and same-bar reversals."""
    result = []
    active = None
    for i, row in enumerate(rows):
        code = row["code"]
        out = 0
        if code & 4:
            if active:
                out |= 4
            active = None
        if code & 3:
            if active is not None:
                raise ValueError("Overlapping native positions")
            side = 1 if code & 1 else -1
            risk = (row["entry"]-row["stop"])*side
            active = risk > 0 and accepts(variant, side, i, feature)
            if active:
                out |= 1 if side == 1 else 2
        result.append(dict(row, code=out))
    return result


def score(rows, lo, hi, cost):
    return dict(trade=trade_metrics(rows, lo, hi, cost),
                signals=strong_move_metrics(rows, lo, hi, 10))


def eligible(candidate, baseline, train):
    c, b = candidate["trade"], baseline["trade"]
    cs, bs = candidate["signals"], baseline["signals"]
    return (train["trade"]["trades"] >= 10 and c["trades"] >= 5 and b["trades"] >= 5
            and c["expectancy_r"] is not None and b["expectancy_r"] is not None
            and c["expectancy_r"] > b["expectancy_r"]
            and c["drawdown_r"] <= 1.1*b["drawdown_r"]
            and all(cs[k] is not None and bs[k] is not None and cs[k] >= bs[k]-.05
                    for k in ("precision", "recall")))


def evaluate(sec_path, for_path, cost):
    sec, candidate = read_capture(sec_path, "sec"), read_capture(for_path, "for")
    a, b = ({r["time"]: r for r in rows} for rows in (sec, candidate))
    times = sorted(a.keys() & b.keys())
    if len(times) < 500:
        raise ValueError("At least 500 common bars required")
    sec, candidate = ([rows[t] for t in times] for rows in (a, b))
    align(sec, candidate)
    feature = features(candidate)
    streams = {v: filtered_rows(candidate, v, feature) for v in VARIANTS}
    n = len(times)
    folds = []
    for cut in (60, 80):
        train_end, val_end, test_end = (n*x//100 for x in (cut-20, cut, cut+20))
        # Ten-bar labels must not cross a selection boundary.
        train = {v: score(r, 200, train_end-10, cost) for v, r in streams.items()}
        val = {v: score(r, train_end, val_end-10, cost) for v, r in streams.items()}
        choices = [v for v in VARIANTS[1:] if eligible(val[v], val[BASE], train[v])]
        chosen = max(choices, key=lambda v: val[v]["trade"]["expectancy_r"]) if choices else BASE
        oos = {v: score(r, val_end, test_end, cost) for v, r in streams.items()}
        folds.append(dict(train=[200, train_end-10], validation=[train_end, val_end-10],
                          oos=[val_end, test_end], selected=chosen, validation_metrics=val,
                          oos_metrics=oos, sec_oos=score(sec, val_end, test_end, cost)))
    return dict(symbol=candidate[0]["symbol"], timeframe=candidate[0]["tf"], bars=n,
                first_time=times[0], last_time=times[-1],
                capture_sha256={k: hashlib.sha256(p.read_bytes()).hexdigest()
                                for k, p in (("sec", sec_path), ("for", for_path))},
                folds=folds)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--pair", nargs=2, type=Path, action="append", required=True, metavar=("SEC", "FOR"))
    p.add_argument("--cost-bps", type=float, default=10)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    import math
    if not math.isfinite(a.cost_bps) or a.cost_bps < 0:
        p.error("cost must be finite and nonnegative")
    results = [evaluate(sec, candidate, a.cost_bps) for sec, candidate in a.pair]
    report = dict(scope="counterfactual_native_entry_filter_research_only",
                  source_sha256={k: sha(v) for k, v in SOURCES.items()},
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  cost_bps_assumed_round_trip=a.cost_bps,
                  rules={"adx14": "ADX14 >= 20 and DI direction agrees",
                         "efficiency10": "signed 10-bar close efficiency >= 0.30",
                         "both": "both filters pass"},
                  selection="validation expectancy above native, drawdown <= 1.10x, precision/recall drop <= 0.05; else native",
                  limits=["Accepted trades retain captured native exits, state changes are not replayed",
                          "20% windows were chosen after 10% windows proved too sparse; all results are exploratory",
                          "Historical samples were previously inspected; OOS is not an untouched final holdout",
                          "ADX implementation needs Pine parity verification",
                          "Costs are assumed, not broker verified; no release evidence"],
                  results=results, promotion=False)
    a.out.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)+"\n")
    print("Saved", len(results), "native-event research pairs")


if __name__ == "__main__":
    main()

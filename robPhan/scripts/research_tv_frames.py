#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Compare fixed Supertrend rules on archived native TradingView OHLC."""
import argparse
from bisect import bisect_left, bisect_right
from collections import defaultdict
import hashlib
import json
import math
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/"forPhan/scripts"))
from pilot_priority_st import supertrend

SYMBOLS = ("OANDA:XAUUSD", "OANDA:XAGUSD", "BINANCE:BTCUSDT", "BINANCE:ETHUSDT",
           "BINANCE:SOLUSDT", "OANDA:EURUSD", "OANDA:GBPUSD", "OANDA:USDJPY",
           "OANDA:SPX500USD", "OANDA:NAS100USD", "BATS:AAPL", "BATS:NVDA")
FRAMES = ("15", "45", "60", "240", "1D", "1W")
PARAMS = ((10, 3.0), (14, 2.5), (20, 4.0))
MINUTE = 60000
WARMUP = 200


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_captures(directory):
    bars = defaultdict(dict)
    provenance = defaultdict(set)
    for path in sorted(directory.glob("*.csv")):
        content = path.read_text(errors="replace")
        found = set()
        for match in re.finditer(r"FPAUDIT1\|[^\s]+", content):
            a = match.group().split("|")
            if len(a) != 17 or a[-1] != "END" or a[1] not in ("sec", "for"):
                continue
            sym, tf = a[3:5]
            if sym not in SYMBOLS or tf not in (*FRAMES, "1", "5"):
                continue
            t, end = int(a[5]), int(a[6])
            o, h, l, c = map(float, a[7:11])
            if (end <= t or not all(math.isfinite(x) and x > 0 for x in (o,h,l,c))
                    or not l <= min(o,c) <= max(o,c) <= h):
                raise ValueError(f"Invalid OHLC in {path.name}")
            key, value = (sym, tf), (t, o, h, l, c, end)
            if t in bars[key] and bars[key][t] != value:
                raise ValueError(f"Conflicting native OHLC for {key} at {t}")
            bars[key][t] = value
            found.add(key)
        if found:
            h = digest(path)
            for key in found:
                provenance[key].add(h)
    return {k: [v[t] for t in sorted(v)] for k,v in bars.items()}, provenance


def replay(bars, params, long_only=False):
    """Close-confirmed ST, next observed open, fixed stop, no intrabar ordering assumptions."""
    states = supertrend(bars, *params)
    trades, pos = [], None
    def close(t, price, reason):
        nonlocal pos
        entry, side, stop, start = pos
        trades.append(dict(start=start, end=t, entry=entry, exit=price, side=side,
                           risk=abs(entry-stop), reason=reason))
        pos = None
    for i in range(WARMUP, len(bars)):
        t, o, h, l, c, end = bars[i]
        prev, last = states[i-2], states[i-1]
        if pos and (o-pos[2])*pos[1] <= 0:
            close(t, o, "gap_stop")
        if prev and last and prev[0] != last[0]:
            side, stop = last
            if pos:
                close(t, o, "flip")
            if (not long_only or side == 1) and (o-stop)*side > 0:
                pos = (o, side, stop, t)
        if pos and (l <= pos[2] if pos[1] == 1 else h >= pos[2]):
            close(end, pos[2], "stop")
    return trades  # Open positions at the end are excluded.


def score(trades, lo, hi, bps):
    selected = [t for t in trades if lo <= t["start"] < t["end"] <= hi]
    rs = [((t["exit"]-t["entry"])*t["side"] - t["entry"]*bps/10000)/t["risk"]
          for t in selected]
    gains, losses = sum(max(0,r) for r in rs), sum(max(0,-r) for r in rs)
    equity = peak = dd = 0.0
    for r in rs:
        equity += r
        peak = max(peak,equity)
        dd = max(dd,peak-equity)
    return dict(trades=len(rs), net_r=equity, expectancy_r=equity/len(rs) if rs else None,
                pf=gains/losses if losses else None, sequential_dd_r=dd,
                win_rate=sum(r>0 for r in rs)/len(rs) if rs else None)


def filtered_m15(m15, higher, params=(10,3), long_only=False):
    """Filter M15 entries using the latest higher-frame close at signal time."""
    if len(higher) <= WARMUP or len(m15) <= WARMUP:
        return [], []
    higher_states = supertrend(higher, *params)
    closes = [b[5] for b in higher]
    opens = [b[0] for b in m15]
    base = replay(m15, params, long_only)
    eligible, aligned = [], []
    for trade in base:
        i = bisect_left(opens, trade["start"])
        if i == 0 or i >= len(opens) or opens[i] != trade["start"]:
            continue
        signal_close = m15[i-1][5]
        j = bisect_right(closes, signal_close)-1
        if j < WARMUP or higher_states[j] is None:
            continue
        eligible.append(trade)
        if higher_states[j][0] == trade["side"]:
            aligned.append(trade)
    return eligible, aligned


def micro_compare(m15, m1, m5):
    """Paired directional outcomes at 4 next M15 closes, using only closed micro bars."""
    if min(len(m15),len(m1),len(m5)) <= WARMUP:
        return dict(eligible=0, variants={})
    s15 = supertrend(m15,10,3)
    def micro_map(bars):
        st = supertrend(bars,10,3)
        return {b[5]: (d[0],b[4]) for b,d in zip(bars[WARMUP:],st[WARMUP:]) if d}
    s1, s5 = micro_map(m1), micro_map(m5)
    values = {k: [] for k in ("immediate","M1_wait","M1_aligned","M5_wait","M5_aligned")}
    for i in range(WARMUP, len(m15)-4):
        if not s15[i] or not s15[i-1] or s15[i][0] == s15[i-1][0]:
            continue
        t, side = m15[i][5], s15[i][0]
        # Exclude session gaps in the forward horizon and missing micro bars.
        if any(m15[j+1][0] != m15[j][5] for j in range(i,i+4)):
            continue
        if t+MINUTE not in s1 or t+5*MINUTE not in s5:
            continue
        a, p1 = s1[t+MINUTE]
        b, p5 = s5[t+5*MINUTE]
        end_price = m15[i+4][4]
        for name, price, allowed in (
            ("immediate",m15[i][4],True), ("M1_wait",p1,True),
            ("M1_aligned",p1,a==side), ("M5_wait",p5,True), ("M5_aligned",p5,b==side)):
            if allowed:
                values[name].append(side*(end_price/price-1)*10000)
    return dict(eligible=len(values["immediate"]), variants={
        k:dict(count=len(v), correct=sum(x>0 for x in v),
               precision=sum(x>0 for x in v)/len(v) if v else None,
               mean_signed_bps=sum(v)/len(v) if v else None)
        for k,v in values.items()})


def run(directory):
    data, prov = load_captures(directory)
    result = dict(scope="native_tv_ohlc_fixed_rules_research", promotion=False,
        assumptions=["Historical TradingView Pine log OHLC; duplicate bars merged only when identical",
          "Fixed Supertrend 10/3, 14/2.5, 20/4; 200-bar warmup per frame",
          "Next observed open after confirmed flip, initial fixed ST stop, gap at open",
          "Cash equities BATS:AAPL/NVDA long only; other symbols allow hypothetical shorts",
          "10/20 bps assumed round trip, no spread, swaps, ticks, portfolio or broker execution",
          "Full per-frame and shared calendar window reported separately; closed trades only",
          "Chronological 50/25/25 windows are descriptive fixed-rule splits, crossing trades excluded",
          "M1/M5 comparison uses closed native bars, 10/3, next four M15 closes; directional proxy only",
          "Micro comparison needs shared warmup and complete contiguous forward M15 bars",
          "Higher-frame filters on M15 use only the last closed higher bar at signal time",
          "No parameter fitting or untouched holdout; sample selection and source differences remain"],
        script_sha256=digest(Path(__file__)), symbols={})
    for sym in SYMBOLS:
        available = {tf:data.get((sym,tf),[]) for tf in (*FRAMES,"1","5")}
        usable = [tf for tf in FRAMES if len(available[tf])>WARMUP+5]
        if not usable:
            result["symbols"][sym] = dict(error="insufficient history")
            continue
        common_lo = max(available[tf][WARMUP][0] for tf in usable)
        common_hi = min(available[tf][-1][5] for tf in usable)
        out = dict(common_start_ms=common_lo, common_end_ms=common_hi, common_valid=common_lo < common_hi, frames={}, pairwise_vs_15={}, filters_on_15={},
                   micro= micro_compare(available["15"],available["1"],available["5"]))
        for tf in (*FRAMES,"1","5"):
            rows = available[tf]
            frame = dict(bars=len(rows), first_ms=rows[0][0] if rows else None,
                last_close_ms=rows[-1][5] if rows else None,
                capture_sha256=sorted(prov.get((sym,tf),set())))
            if tf in usable:
                lo, hi = rows[WARMUP][0], rows[-1][5]
                cuts = [lo+(hi-lo)*j//4 for j in (0,2,3,4)]
                frame["rules"] = {}
                for n,f in PARAMS:
                    trades = replay(rows,(n,f),sym.startswith("BATS:"))
                    frame["rules"][f"{n}/{f:g}"] = dict(
                        full={str(b):score(trades,lo,hi,b) for b in (10,20)},
                        common={str(b):score(trades,common_lo,common_hi,b) for b in (10,20)} if common_lo < common_hi else None,
                        splits=[dict(start_ms=a,end_ms=z,metrics=score(trades,a,z,20))
                                for a,z in zip(cuts,cuts[1:])])
            out["frames"][tf] = frame
        if "15" in usable:
            for tf in usable:
                if tf == "15":
                    continue
                lo = max(available["15"][WARMUP][0], available[tf][WARMUP][0])
                hi = min(available["15"][-1][5], available[tf][-1][5])
                pair = dict(start_ms=lo, end_ms=hi, valid=lo < hi, rules={})
                if lo < hi:
                    for n,f in PARAMS:
                        pair["rules"][f"{n}/{f:g}"] = {
                            frame: {str(b):score(replay(available[frame],(n,f),sym.startswith("BATS:")),lo,hi,b)
                                    for b in (10,20)} for frame in ("15",tf)}
                out["pairwise_vs_15"][tf] = pair
                higher = available[tf]
                eligible, aligned = filtered_m15(available["15"], higher, long_only=sym.startswith("BATS:"))
                lo = max(available["15"][WARMUP][0], higher[WARMUP][5])
                hi = min(available["15"][-1][5], higher[-1][5])
                out["filters_on_15"][tf] = dict(start_ms=lo, end_ms=hi, valid=lo < hi,
                    eligible=len(eligible), aligned=len(aligned),
                    metrics={str(b):dict(unfiltered=score(eligible,lo,hi,b),
                                        aligned=score(aligned,lo,hi,b)) for b in (10,20)}
                            if lo < hi else {})
        result["symbols"][sym] = out
    return result


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--captures", type=Path, default=ROOT/"forPhan/kiem-thu/native-captures-local")
    p.add_argument("--out", type=Path, required=True)
    args=p.parse_args()
    result=run(args.captures)
    with args.out.open("x") as f:
        json.dump(result,f,indent=2,allow_nan=False)
        f.write("\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Exploratory rolling portfolio replay. No broker orders or promotion."""
import argparse
from bisect import bisect_left
import hashlib
from itertools import groupby
import json
from itertools import combinations
from math import sqrt
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
sys.path.insert(0, str(ROOT / "robPhan/scripts"))
from priority_coverage import MANIFEST, ARCHIVES, read_symbol, aggregate
from pilot_priority_st import supertrend
from research_portfolio import load, CAPTURES, GROUPS, EA_ORDER, rank


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def stop_replay(rows, trades):
    """Apply an emergency SL after entry. A gap fills at the worse open."""
    times = [r["time"] for r in rows]
    out = []
    for trade in trades:
        t = dict(trade)
        j = bisect_left(times, t["time"])
        end = t["exit_time"]
        for bar in rows[j:]:
            if end is not None and bar["close_time"] > end:
                break
            if bar["close_time"] <= t["time"]:
                continue
            hit = bar["l"] <= t["stop"] if t["side"] == 1 else bar["h"] >= t["stop"]
            if hit:
                px = min(bar["o"], t["stop"]) if t["side"] == 1 else max(bar["o"], t["stop"])
                t.update(exit_time=bar["close_time"], exit=px)
                break
        out.append(t)
    return out


def crypto_data():
    manifests = [json.loads(p.read_text()) for p in crypto_manifests()]
    manifest = dict(archives=[a for m in manifests for a in m["archives"]])
    data = {}
    for symbol in ("BTCUSDT", "ETHUSDT", "SOLUSDT"):
        bars = list(aggregate(read_symbol(symbol, manifest, ARCHIVES), 45))
        rows = [dict(time=b[0], close_time=b[0]+2700000, o=b[1], h=b[2], l=b[3], c=b[4]) for b in bars]
        st = supertrend(bars, 10, 3)
        trades, pos = [], None
        for i in range(1, len(rows)):
            if st[i] is None or st[i-1] is None or st[i][0] == st[i-1][0]:
                continue
            if pos:
                pos.update(exit_time=rows[i]["close_time"], exit=rows[i]["c"])
                trades.append(pos)
                pos = None
            side, stop = st[i]
            if (rows[i]["c"]-stop)*side > 0:
                pos = dict(time=rows[i]["close_time"], entry=rows[i]["c"], stop=stop,
                           side=side, exit_time=None, exit=None)
        if pos:
            trades.append(pos)
        data["BINANCE:"+symbol] = rows, stop_replay(rows, trades)
    return data


def crypto_manifests():
    return [MANIFEST, MANIFEST.with_name("holdout-202610-11-manifest.json"),
            MANIFEST.with_name("holdout-dec-entry-manifest.json")]


def native_data():
    data, hashes = load(CAPTURES)
    return {s: (rows, stop_replay(rows, trades)) for s, (rows, trades) in data.items()}, hashes


def prepare(data, symbols, lo, hi):
    """Build chronological events once per window, with closed-bar marks only."""
    events = []
    for priority, s in enumerate(symbols):
        rows, trades = data[s]
        for row in rows:
            if lo <= row["close_time"] < hi:
                events.append((row["close_time"], 0, priority, s, row["c"], None))
        for i, t in enumerate(trades):
            if lo <= t["time"] < hi:
                events.append((t["time"], 2, priority, s, i, t))
                if t["exit_time"] is not None and t["exit_time"] < hi:
                    events.append((t["exit_time"], 1, priority, s, i, t))
    events.sort(key=lambda e: e[:3])
    return events


def replay(events, slots, risk_pct, cost_bps, leverage, group_slots=None,
           total_risk_pct=4, group_risk_pct=2):
    cash = peak = 1.0
    dd = 0.0
    positions, marks = {}, {}
    closed = skipped = 0

    def equity():
        return cash + sum(n*(marks.get(s, t["entry"])-t["entry"])*t["side"]/t["entry"]
                          for (s, _), (n, _, _, t) in positions.items())

    for _, batch in groupby(events, key=lambda e: e[0]):
        batch = list(batch)
        # All prices at the same timestamp are applied before sizing new entries.
        # Exits precede marks so a stopped position cannot create a fictitious peak.
        for _, kind, _, s, value, t in batch:
            if kind == 1:
                p = positions.pop((s, value), None)
                if p:
                    n, _, _, entry = p
                    cash += n*(t["exit"]-entry["entry"])*entry["side"]/entry["entry"]
                    closed += 1
        for _, kind, _, s, value, _ in batch:
            if kind == 0:
                marks[s] = value
        for _, kind, _, s, value, t in batch:
            if kind != 2:
                continue
            eq = equity()
            if eq <= 0 or len(positions) >= slots or any(k[0] == s for k in positions):
                skipped += 1
                continue
            if group_slots is not None and sum(GROUPS[k[0]] == GROUPS[s] for k in positions) >= group_slots:
                skipped += 1
                continue
            risk = sum(p[1] for p in positions.values())
            group = sum(p[1] for (sym, _), p in positions.items() if GROUPS[sym] == GROUPS[s])
            margin = sum(p[2] for p in positions.values())
            budget = min(eq*risk_pct/100, eq*total_risk_pct/100-risk, eq*group_risk_pct/100-group)
            margin_left = eq*.20-margin
            frac = abs(t["entry"]-t["stop"])/t["entry"] + cost_bps/10000
            if budget <= eq*1e-8 or margin_left <= 0 or frac <= 0:
                skipped += 1
                continue
            n = min(budget/frac, margin_left*leverage)
            cash -= n*cost_bps/10000
            marks[s] = t["entry"]
            positions[(s, value)] = (n, n*frac, n/leverage, t)
        eq = equity()
        peak = max(peak, eq)
        dd = max(dd, (peak-eq)/peak)
    return dict(return_pct=(equity()-1)*100, mtm_drawdown_pct=dd*100,
                closed=closed, open_at_end=len(positions), skipped=skipped)


def study(data, symbols, label):
    # Common interval after 200 bars of warmup, then five non-overlapping OOS windows.
    lo = max(data[s][0][200]["close_time"] for s in symbols)
    hi = min(data[s][0][-1]["close_time"] for s in symbols)
    cuts = [lo+(hi-lo)*x//10 for x in range(5, 11)]
    configs = [(slots, risk, cost, lev) for slots in (1, 2, 3, 4, 6, 12)
               for risk in (.5, 1.0) for cost in (10, 20) for lev in (20, 100)]
    folds = []
    for start, end in zip(cuts, cuts[1:]):
        events = prepare(data, symbols, start, end)
        folds.append(dict(start_ms=start, end_ms=end,
                          results=[dict(slots=n, risk_pct=r, cost_bps=c, leverage=l,
                                        **replay(events, n, r, c, l)) for n, r, c, l in configs]))
    summary = []
    for idx, (n, r, c, l) in enumerate(configs):
        rows = [f["results"][idx] for f in folds]
        growth = 1.0
        for row in rows:
            growth *= 1+row["return_pct"]/100
        summary.append(dict(slots=n, risk_pct=r, cost_bps=c, leverage=l,
                            compounded_oos_pct=(growth-1)*100,
                            worst_fold_mtm_dd_pct=max(x["mtm_drawdown_pct"] for x in rows),
                            positive_folds=sum(x["return_pct"] > 0 for x in rows),
                            closed=sum(x["closed"] for x in rows), skipped=sum(x["skipped"] for x in rows)))
    return dict(source=label, symbols=list(symbols), folds=folds, summary=summary)


def subset_study(data, symbols):
    lo = max(data[s][0][200]["close_time"] for s in symbols)
    hi = min(data[s][0][-1]["close_time"] for s in symbols)
    cuts = [lo+(hi-lo)*x//10 for x in range(5, 11)]
    sizes = [n for n in (1, 2, 3, 4, 6, 8) if n < len(symbols)] + [len(symbols)]
    folds = []
    for start, end in zip(cuts, cuts[1:]):
        ranking = rank(data, lo, start, 10)
        ordered = [s for s, _, _ in ranking]
        results = []
        for size in sizes:
            chosen = set(symbols if size == len(symbols) else ordered[:size])
            active = [s for s in symbols if s in chosen]
            events = prepare(data, active, start, end)
            for slots in (2, 4):
                for cost in (10, 20):
                    results.append(dict(universe_cap=size, selected=active, slots=slots, cost_bps=cost,
                                        **replay(events, slots, .5, cost, 100)))
        folds.append(dict(start_ms=start, end_ms=end, ranking=ranking, results=results))
    summary = []
    for i, first in enumerate(folds[0]["results"]):
        rows = [f["results"][i] for f in folds]
        growth = 1.0
        for row in rows:
            growth *= 1+row["return_pct"]/100
        summary.append(dict(universe_cap=first["universe_cap"], slots=first["slots"],
                            cost_bps=first["cost_bps"], compounded_oos_pct=(growth-1)*100,
                            worst_fold_mtm_dd_pct=max(x["mtm_drawdown_pct"] for x in rows),
                            positive_folds=sum(x["return_pct"] > 0 for x in rows),
                            closed=sum(x["closed"] for x in rows)))
    return dict(ranking_rule="Expanding past closed net R at 10 bps, minimum 3 trades",
                risk_pct=.5, leverage=100, folds=folds, summary=summary)


def correlations(data, symbols):
    changes = {}
    for s in symbols:
        rows = data[s][0]
        changes[s] = {b["close_time"]: b["c"]/a["c"]-1 for a, b in zip(rows, rows[1:])
                      if b["close_time"]-a["close_time"] == 2700000}
    result = []
    for a, b in combinations(symbols, 2):
        common = changes[a].keys() & changes[b].keys()
        if len(common) < 30:
            continue
        xs, ys = zip(*((changes[a][t], changes[b][t]) for t in sorted(common)))
        mx, my = sum(xs)/len(xs), sum(ys)/len(ys)
        cov = sum((x-mx)*(y-my) for x, y in zip(xs, ys))
        den = sqrt(sum((x-mx)**2 for x in xs)*sum((y-my)**2 for y in ys))
        if den:
            result.append(dict(a=a, b=b, bars=len(xs), correlation=cov/den))
    return sorted(result, key=lambda x: -abs(x["correlation"]))


def group_study(data, symbols):
    lo = max(data[s][0][200]["close_time"] for s in symbols)
    hi = min(data[s][0][-1]["close_time"] for s in symbols)
    cuts = [lo+(hi-lo)*x//10 for x in range(5, 11)]
    folds = []
    for start, end in zip(cuts, cuts[1:]):
        events = prepare(data, symbols, start, end)
        folds.append([dict(group_slots=g, cost_bps=c,
                           **replay(events, 2, .5, c, 100, g, 1, .5 if g else 1))
                      for g in (None, 1) for c in (10, 20)])
    summary = []
    for i, first in enumerate(folds[0]):
        rows = [f[i] for f in folds]
        growth = 1.0
        for row in rows:
            growth *= 1+row["return_pct"]/100
        summary.append(dict(group_slots=first["group_slots"], cost_bps=first["cost_bps"],
                            compounded_oos_pct=(growth-1)*100,
                            worst_fold_mtm_dd_pct=max(x["mtm_drawdown_pct"] for x in rows),
                            positive_folds=sum(x["return_pct"] > 0 for x in rows)))
    return dict(slots=2, risk_pct=.5, total_risk_pct=1, group_risk_pct=.5,
                leverage=100, folds=folds, summary=summary)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True, type=Path)
    a = p.parse_args()
    native, hashes = native_data()
    crypto = crypto_data()
    crypto_order = [s for s in EA_ORDER if s in crypto]
    result = dict(scope="exploratory_fixed_policy_rolling_oos", promotion=False,
                  source_sha256=sha(Path(__file__)), native_capture_sha256=hashes,
                  dependency_sha256={str(p.relative_to(ROOT)): sha(p) for p in
                      (ROOT / "robPhan/scripts/research_portfolio.py",
                       ROOT / "forPhan/scripts/priority_coverage.py",
                       ROOT / "forPhan/scripts/pilot_priority_st.py",
                       ROOT / "forPhan/scripts/tv_audit_capture.py",
                       ROOT / "nghien-cuu-chung/doi-chieu/forphan-secphan-native-events-matrix-20261218.json",
                       ROOT / "forPhan/kiem-thu/fixtures/forPhan-v1.0.1-historical.pine")},
                  crypto_manifest_sha256={p.name: sha(p) for p in crypto_manifests()},
                  assumptions=["Five adjacent OOS windows, each starts flat, first half reserved for warmup",
                      "Fixed policies evaluated on previously inspected history; no untouched holdout",
                      "Native historical Pine signals or Binance 45m ST 10/3 proxy, emergency stop on subsequent bars",
                      "Stop fills at stop or worse opening gap, timestamped at bar close; intrabar order unknown",
                      "Mark-to-market drawdown at bar closes and event times only, no tick-level drawdown",
                      "Fixed initial-risk caps 4% total and 2% per group, margin cap 20%",
                      "Group-policy comparison uses 0.5% per trade, 1% total and 0.5% per group",
                      "Simulated reserved initial risk differs from EA current-price-to-stop risk",
                      "Universe ranking uses only past closed trades; multiple policies create selection bias",
                      "Costs round trip 10/20 bps, leverage 20/100 assumed uniformly, no lot steps or swaps",
                      "Priority follows EA symbol order, no dynamic ranking, no cross-window positions",
                      "Crypto Spot shorts are hypothetical. Feeds and fees differ from Exness"],
                  studies=[study(native, EA_ORDER, "historical_native_12_45m"),
                           study(crypto, crypto_order, "binance_spot_3_45m_st_proxy")],
                  universe_tests=dict(native=subset_study(native, EA_ORDER),
                                      crypto=subset_study(crypto, crypto_order)),
                  group_tests=dict(native=group_study(native, EA_ORDER),
                                   crypto=group_study(crypto, crypto_order)),
                  correlations=dict(native=correlations(native, EA_ORDER), crypto=correlations(crypto, crypto_order)))
    with a.out.open("x") as f:
        json.dump(result, f, indent=2, allow_nan=False)
        f.write("\n")


if __name__ == "__main__":
    main()

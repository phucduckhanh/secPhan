#!/usr/bin/env python3
# © 2026 @phucduckhanh · forPhan · Bảo lưu mọi quyền.
"""Frozen higher-timeframe entry filter on December Spot data."""
import json

import research_dynamic_tp as base
from evaluate_frozen_holdout import digest, month_start

PROTOCOL = base.ROOT / "forPhan/nghien-cuu/holdout-dec-entry-protocol.json"
MANIFEST = base.ROOT / "forPhan/nghien-cuu/ket-qua/holdout-dec-entry-manifest.json"
NOV_MANIFEST = base.ROOT / "forPhan/nghien-cuu/ket-qua/holdout-202610-11-manifest.json"
OUT = base.ROOT / "forPhan/nghien-cuu/ket-qua/holdout-dec-entry-results.json"


def context_4h(bars):
    """Map the end of each completed 4h candle to the filter decision."""
    result = {}
    ema = None
    history = []
    for t, o, h, l, c in base.aggregate(bars, 240):
        ema = c if ema is None else ema + (c-ema)*2/51
        history.append(ema)
        if len(history) >= 53:
            result[t+240*60000] = c > ema and ema > history[-4]
    return result


def context_at(context, timestamp):
    """Use only the most recent fully closed UTC 4h candle."""
    width = 240*60000
    return context.get(timestamp // width * width, False)


def evaluate(bars, protocol):
    context = context_4h(bars)
    start = month_start("2026-12")
    end = bars[-1][0]+60000
    opportunities = [(i, risk) for i, risk in base.entries_45m(bars)
                     if start <= bars[i][0] and bars[i][0]+base.HORIZON*60000 <= end]
    results = {}
    for bps in protocol["cost_bps_per_side"]:
        base.COST = bps/10000
        rows = [(context_at(context, bars[i][0]), base.simulate(bars, i, risk, {}, "fixed_2R"))
                for i, risk in opportunities]
        control = base.metrics([r for _, r in rows])
        filtered = base.metrics([r for accepted, r in rows if accepted])
        skipped = base.metrics([r for accepted, r in rows if not accepted])
        passed = (filtered["trades"] >= 30 and filtered["expectancy_r"] is not None
                  and filtered["expectancy_r"] > 0
                  and filtered["max_closed_trade_dd_r"] <= control["max_closed_trade_dd_r"])
        results[str(bps)] = dict(control=control, filtered=filtered, skipped=skipped,
                                 passes_research_screen=passed)
    return dict(cost_bps_per_side=results,
                passes_both_costs=all(x["passes_research_screen"] for x in results.values()))


def main():
    protocol = json.loads(PROTOCOL.read_text())
    manifest = json.loads(MANIFEST.read_text())
    if manifest["protocol_sha256"] != digest(PROTOCOL):
        raise ValueError("protocol changed after download")
    november = [x for x in json.loads(NOV_MANIFEST.read_text())["archives"] if x["month"] == "2026-11"]
    combined = {"archives": november+manifest["archives"]}
    result = dict(scope="frozen_entry_proxy_not_native", protocol_sha256=digest(PROTOCOL),
                  manifest_sha256=digest(MANIFEST), warmup_manifest_sha256=digest(NOV_MANIFEST),
                  script_sha256=digest(__file__), base_sha256=digest(base.__file__), symbols={})
    for symbol in protocol["symbols"]:
        bars = base.read_bars(symbol, combined)
        if bars[0][0] != month_start("2026-11") or bars[-1][0]+60000 != month_start("2026-12")+17*86400000:
            raise ValueError("incomplete December holdout")
        result["symbols"][symbol] = evaluate(bars, protocol)
    OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False)+"\n")
    for symbol, data in result["symbols"].items():
        print(symbol, data)


if __name__ == "__main__":
    main()

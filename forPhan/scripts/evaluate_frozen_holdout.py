#!/usr/bin/env python3
# © 2026 @phucduckhanh · forPhan · Bảo lưu mọi quyền.
"""Evaluate predeclared forPhan research candidates on a new monthly holdout."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import research_dynamic_tp as base
import research_adaptive_exits as lab

PROTOCOL = base.ROOT / "forPhan/nghien-cuu/holdout-202610-11-protocol.json"
MANIFEST = base.ROOT / "forPhan/nghien-cuu/ket-qua/holdout-202610-11-manifest.json"
OUT = base.ROOT / "forPhan/nghien-cuu/ket-qua/holdout-202610-11-results.json"


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def month_start(month):
    return int(datetime.strptime(month, "%Y-%m").replace(tzinfo=timezone.utc).timestamp()*1000)


def evaluate(bars, protocol, symbol):
    feats = lab.features(bars)
    start = month_start(protocol["months"][0])
    # End is the final candle close, checked against the expected full month below.
    end = bars[-1][0]+60000
    opps = [(i, r) for i, r in base.entries_45m(bars)
            if start <= bars[i][0] and bars[i][0]+base.HORIZON*60000 <= end]
    policies = [protocol["primary_control"], protocol["secondary_control"],
                protocol["candidates"][symbol]]
    output = {}
    for bps in protocol["cost_bps_per_side"]:
        base.COST = bps/10000
        rows = [(bars[i][0], {p: lab.simulate(bars, i, risk, feats, p) for p in policies})
                for i, risk in opps]
        pooled = {p: base.metrics([r[p] for _, r in rows]) for p in policies}
        monthly = {}
        for month in protocol["months"]:
            monthly[month] = {p: base.metrics([r[p] for t, r in rows
                              if datetime.fromtimestamp(t/1000, timezone.utc).strftime("%Y-%m") == month])
                              for p in policies}
        candidate, control = pooled[policies[-1]], pooled[policies[0]]
        passed = (candidate["trades"] >= 30 and candidate["expectancy_r"] is not None
                  and candidate["expectancy_r"] > 0
                  and candidate["max_closed_trade_dd_r"] <= 1.1*control["max_closed_trade_dd_r"])
        output[str(bps)] = {"pooled": pooled, "by_entry_month": monthly,
                            "passes_research_screen": passed}
    return {"candidate": policies[-1], "first_holdout_ms": start, "end_ms": end,
            "cost_bps_per_side": output,
            "passes_research_screen_both_costs": all(x["passes_research_screen"] for x in output.values())}


def main():
    protocol = json.loads(PROTOCOL.read_text())
    fresh = json.loads(MANIFEST.read_text())
    if fresh["protocol_sha256"] != digest(PROTOCOL):
        raise ValueError("protocol changed after download")
    prior = json.loads(base.MANIFEST.read_text())
    warmup = [a for a in prior["archives"] if a["month"] == "2026-09"]
    combined = {"archives": warmup+fresh["archives"]}
    results = {"scope": "frozen_proxy_holdout_not_native_or_live",
               "protocol_sha256": digest(PROTOCOL), "manifest_sha256": digest(MANIFEST),
               "script_sha256": digest(__file__), "base_sha256": digest(base.__file__),
               "lab_sha256": digest(lab.__file__), "symbols": {}}
    for symbol in protocol["candidates"]:
        bars = base.read_bars(symbol, combined)
        if bars[0][0] != month_start("2026-09") or bars[-1][0]+60000 != month_start("2026-12"):
            raise ValueError("incomplete holdout or warmup")
        results["symbols"][symbol] = evaluate(bars, protocol, symbol)
    OUT.write_text(json.dumps(results, indent=2, ensure_ascii=False, allow_nan=False)+"\n")
    for symbol, data in results["symbols"].items():
        print(symbol, data["candidate"], data["passes_research_screen_both_costs"],
              {cost: item["pooled"] for cost, item in data["cost_bps_per_side"].items()})


if __name__ == "__main__":
    main()

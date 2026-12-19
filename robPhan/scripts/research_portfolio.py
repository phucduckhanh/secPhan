#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Historical native-Pine portfolio allocation pilot. No broker orders."""
import argparse
from bisect import bisect_right
import hashlib
import json
from pathlib import Path
import sys
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
from tv_audit_capture import SOURCES, read_capture, sha

MATRIX = ROOT / "nghien-cuu-chung/doi-chieu/forphan-secphan-native-events-matrix-20261218.json"
FIXTURE = ROOT / "forPhan/kiem-thu/fixtures/forPhan-v1.0.1-historical.pine"
CAPTURES = ROOT / "forPhan/kiem-thu/native-captures-local"
GROUPS = {
    **dict.fromkeys(("BINANCE:BTCUSDT", "BINANCE:ETHUSDT", "BINANCE:SOLUSDT"), "crypto"),
    **dict.fromkeys(("OANDA:XAUUSD", "OANDA:XAGUSD"), "metals"),
    **dict.fromkeys(("OANDA:EURUSD", "OANDA:GBPUSD", "OANDA:USDJPY"), "fx_usd"),
    **dict.fromkeys(("OANDA:SPX500USD", "OANDA:NAS100USD", "BATS:AAPL", "BATS:NVDA"), "us_equity"),
}
EA_ORDER = ("OANDA:XAUUSD", "OANDA:XAGUSD", "BINANCE:BTCUSDT", "BINANCE:ETHUSDT",
            "BINANCE:SOLUSDT", "OANDA:EURUSD", "OANDA:GBPUSD", "OANDA:USDJPY",
            "OANDA:SPX500USD", "OANDA:NAS100USD", "BATS:AAPL", "BATS:NVDA")


def trades_from_rows(rows):
    """Reconstruct confirmed entries and exits. Ignore orphan exits."""
    trades, position = [], None
    for row in rows:
        if row["code"] & 4 and position:
            position.update(exit_time=row["event_time"], exit=row["exit"])
            trades.append(position)
            position = None
        if row["code"] & 3:
            if position:
                raise ValueError("Overlapping source positions")
            side = 1 if row["code"] & 1 else -1
            entry, stop = row["entry"], row["stop"]
            if entry is None or stop is None or (entry-stop)*side <= 0:
                continue
            position = dict(time=row["close_time"], entry=entry, stop=stop, side=side,
                            exit_time=None, exit=None)
    if position:
        trades.append(position)
    return trades


def net_r(t, bps):
    return ((t["exit"]-t["entry"])*t["side"]-t["entry"]*bps/10000) / abs(t["entry"]-t["stop"])


def load(directory):
    matrix = json.loads(MATRIX.read_text())
    if sha(FIXTURE) != matrix["source_sha256"]["for"]:
        raise ValueError("Historical source mismatch")
    files = {sha(p): p for p in directory.iterdir() if p.is_file()}
    data, hashes = {}, {}
    with patch.dict(SOURCES, {"for": FIXTURE}):
        for item in matrix["results"]:
            if item["timeframe"] != "45":
                continue
            digest = item["capture_sha256"]["for"]
            rows = read_capture(files[digest], "for")
            symbol = item["symbol"]
            if any((r["symbol"], r["tf"]) != (symbol, "45") for r in rows):
                raise ValueError("Wrong chart")
            data[symbol] = (rows, trades_from_rows(rows))
            hashes[symbol] = digest
    if len(data) != 12:
        raise ValueError("Expected 12 markets")
    return data, hashes


def rank(data, lo, hi, bps):
    scores = []
    for symbol, (_, trades) in data.items():
        closed = [t for t in trades if lo <= t["time"] < hi and t["exit_time"] is not None
                  and t["exit_time"] < hi]
        if len(closed) >= 3:
            scores.append((symbol, sum(net_r(t, bps) for t in closed), len(closed)))
    return sorted(scores, key=lambda x: (-x[1], x[0]))


def simulate(data, symbols, lo, hi, slots, bps, leverage, group_cap=None):
    # Events are processed chronologically. Exits precede entries at equal times.
    events = []
    for priority, symbol in enumerate(symbols):
        for i, t in enumerate(data[symbol][1]):
            if lo <= t["time"] < hi:
                events.append((t["time"], 1, priority, symbol, i, t))
                if t["exit_time"] is not None and t["exit_time"] < hi:
                    events.append((t["exit_time"], 0, priority, symbol, i, t))
    events.sort(key=lambda x: x[:3])
    equity = peak = 1.0
    dd = 0.0
    active = {}
    count = 0
    for _, kind, _, symbol, i, t in events:
        key = (symbol, i)
        if kind == 0:
            if key not in active:
                continue
            notional, risk, margin = active.pop(key)
            equity += notional*((t["exit"]-t["entry"])*t["side"]/t["entry"]-bps/10000)
            count += 1
            peak = max(peak, equity)
            dd = max(dd, (peak-equity)/peak)
        else:
            if len(active) >= slots or equity <= 0 or any(k[0] == symbol for k in active):
                continue
            risk_budget = min(equity*min(.01, .04/slots), equity*.04-sum(v[1] for v in active.values()))
            if group_cap is not None:
                group_risk = sum(v[1] for (s, _), v in active.items() if GROUPS[s] == GROUPS[symbol])
                risk_budget = min(risk_budget, equity*group_cap-group_risk)
            margin_budget = equity*.20-sum(v[2] for v in active.values())
            stop_fraction = abs(t["entry"]-t["stop"])/t["entry"] + bps/10000
            if risk_budget <= equity*1e-8 or min(margin_budget, stop_fraction) <= 0:
                continue
            notional = min(risk_budget/stop_fraction, margin_budget*leverage)
            active[key] = (notional, notional*stop_fraction, notional/leverage)
    # Mark remaining positions at the last known close before the boundary.
    marked = equity
    for (symbol, i), (notional, _, _) in active.items():
        rows, trades = data[symbol]
        t = trades[i]
        ends = [r["close_time"] for r in rows]
        j = bisect_right(ends, hi)-1
        if j < 0:
            raise ValueError("Missing mark")
        marked += notional*((rows[j]["c"]-t["entry"])*t["side"]/t["entry"]-bps/10000)
    dd = max(dd, (peak-marked)/peak)
    return dict(return_pct=(marked-1)*100, realized_drawdown_pct=dd*100,
                closed_trades=count, open_at_end=len(active))


def run(directory):
    data, hashes = load(directory)
    lo = max(rows[200]["time"] for rows, _ in data.values())
    hi = min(rows[-1]["close_time"] for rows, _ in data.values())
    train_end, val_end = lo+(hi-lo)//2, lo+3*(hi-lo)//4
    ranking = rank(data, lo, train_end, 10)
    ranked = [s for s, _, _ in ranking]
    universe = sorted(data)
    results = []
    for mode in ("top_ranked", "all_markets"):
        for slots in (1, 2, 4, 6, 8, 12):
            # Priority for simultaneous entries is fixed using training only.
            ordered = (ranked[:slots] if mode == "top_ranked" and slots < 12
                       else ranked + [s for s in universe if s not in ranked])
            for cost in (0, 10, 20):
                for leverage in (100, 20):
                    results.append(dict(universe_mode=mode, slots=slots, symbols=ordered, cost_bps=cost, leverage=leverage,
                        validation=simulate(data, ordered, train_end, val_end, slots, cost, leverage),
                        test=simulate(data, ordered, val_end, hi, slots, cost, leverage)))
    return dict(scope="historical_native_forphan_portfolio_research_only", promotion=False,
                matrix_sha256=sha(MATRIX), pine_sha256=sha(FIXTURE),
                script_sha256=sha(Path(__file__)), capture_sha256=hashes,
                windows=dict(start=lo, train_end=train_end, validation_end=val_end, end=hi),
                training_rank=[dict(symbol=s, net_r=r, trades=n) for s, r, n in ranking],
                assumptions=dict(risk_per_trade="min(1%, 4% / slots)",
                    open_risk_cap_pct=4, margin_cap_pct=20, ranking="training net R, min 3 closed trades, 10 bps",
                    limitations=["Historical source already inspected; test is chronological only",
                        "Uniform leverage and costs; no Exness contract sizes, lot steps or slippage",
                        "Equal-time entries use training rank, except unranked symbols sorted by name",
                        "Closed-equity drawdown plus final mark only; intratrade drawdown unavailable",
                        "Each window starts flat; boundary positions marked at last known close",
                        "45m only; historical forPhan source predates release display changes"]),
                results=results,
                ea_order_baseline=dict(priority=EA_ORDER, slots=4, cost_bps=10, leverage=100,
                    validation=simulate(data, EA_ORDER, train_end, val_end, 4, 10, 100),
                    test=simulate(data, EA_ORDER, val_end, hi, 4, 10, 100)),
                group_cap_pilot=dict(groups=GROUPS, priority=EA_ORDER, slots=4, group_risk_cap_pct=2, cost_bps=10, leverage=100,
                    validation=simulate(data, EA_ORDER, train_end, val_end, 4, 10, 100, .02),
                    test=simulate(data, EA_ORDER, val_end, hi, 4, 10, 100, .02)))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--captures", type=Path, default=CAPTURES)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    result = run(a.captures)
    with a.out.open("x") as f:
        json.dump(result, f, ensure_ascii=False, indent=2, allow_nan=False)
        f.write("\n")

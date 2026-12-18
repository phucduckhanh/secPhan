#!/usr/bin/env python3
"""Generate temporary Pine capture probes and audit their TradingView log copies.

Capture is limited to chart-bar events. Keep 1m entry/exit options off.
Reports are research evidence and never create release receipts automatically.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
SOURCES = {
    "sec": ROOT / "secPhan/tradingview/secPhan.pine",
    "for": ROOT / "forPhan/tradingview/forPhan.pine",
}
MODES = {"strong": "Bắt nhịp mạnh", "balanced": "Cân bằng", "protect": "Bảo toàn"}
sys.path.insert(0, str(ROOT / "forPhan/scripts"))
from measure_priority_moves import move_blocks


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def probe(tag, out, mode=None):
    if mode and tag != "for":
        raise ValueError("Advisory modes apply to forPhan only")
    src = SOURCES[tag]
    if out.resolve() in (p.resolve() for p in SOURCES.values()):
        raise ValueError("Refusing to overwrite production Pine")
    text = src.read_text()
    text, count = re.subn(r'indicator\("[^"]+", shorttitle = "[^"]+"',
                          f'indicator("FPA {tag}", shorttitle = "FPA {tag}"', text, count=1)
    if count != 1:
        raise ValueError("Missing indicator declaration")
    start = text.find("// Bảng hướng dẫn độc lập")
    end = text.find("// 7. BẢN QUYỀN", start)
    if start >= 0 and end > start:
        text = text[:start] + text[end:]
    if mode:
        text = text.replace('indicator("FPA for", shorttitle = "FPA for"',
                            f'indicator("FPA {mode}", shorttitle = "FPA {mode}"', 1)
        text, count = re.subn(r'forphanMode = input.string\("[^"]+"',
                              f'forphanMode = input.string("{MODES[mode]}"', text, count=1)
        if count != 1:
            raise ValueError("Missing mode input")
        for name in ("earlySignalOn", "continuationSignalOn", "reEntrySignalOn"):
            text, count = re.subn(rf'({name} = input.bool)\(false', r'\1(true', text, count=1)
            if count != 1:
                raise ValueError(f"Missing input {name}")
    text += '''
// Temporary TradingView research capture. Chart-bar events only.
f_auditNum(float v) => na(v) ? "na" : str.tostring(v, "#.##########")
if m1Buy or m1Sell or m1Exit
    runtime.error("FPAudit requires 1m BUY/SELL/exit disabled")
if barstate.isconfirmed and bar_index >= last_bar_index - 1199
    int code = (buyEvent ? 1 : 0) + (sellEvent ? 2 : 0) + (exitEvent ? 4 : 0)
    log.info("FPAUDIT1|TAG|HASH|" + syminfo.tickerid + "|" + timeframe.period + "|" + str.tostring(time) + "|" + str.tostring(time_close) + "|" + f_auditNum(open) + "|" + f_auditNum(high) + "|" + f_auditNum(low) + "|" + f_auditNum(close) + "|" + str.tostring(code) + "|" + f_auditNum(buyEvent or sellEvent ? entry : na) + "|" + f_auditNum(buyEvent or sellEvent ? initialSL : na) + "|" + f_auditNum(exitEvent ? exitPrice : na) + "|" + str.tostring(exitEvent ? exitTime : time_close) + "|END")
'''.replace("TAG", tag).replace("HASH", sha(src))
    if mode:
        text += f'''
if barstate.isconfirmed and bar_index >= last_bar_index - 1199
    int adv = (earlyBuyEvent ? 1 : 0) + (earlySellEvent ? 2 : 0) + (continuationBuyEvent ? 4 : 0) + (continuationSellEvent ? 8 : 0) + (reEntryBuyEvent ? 16 : 0) + (reEntrySellEvent ? 32 : 0)
    log.info("FPAADV1|{mode}|{sha(src)}|" + str.tostring(time) + "|" + str.tostring(adv) + "|END")
'''
    out.write_text(text)


def read_advisory(path, mode, base):
    matches = re.findall(r"FPAADV1\|([^|\s]+)\|([^|\s]+)\|(\d+)\|(\d+)\|END", path.read_text())
    events = {}
    for label, digest, time, code in matches:
        time, code = int(time), int(code)
        if label != mode or digest != sha(SOURCES["for"]) or time in events or code > 63:
            raise ValueError("Invalid advisory capture")
        events[time] = code
    if set(events) != {r["time"] for r in base}:
        raise ValueError("Advisory and chart bars differ")
    return events


def analyze_modes(paths):
    base = None
    results = {}
    for mode, path in paths.items():
        rows = read_capture(path, "for")
        if base is None:
            base = rows
        else:
            align(base, rows)
            if any(any(x[k] != y[k] for k in ("code", "entry", "stop", "exit", "event_time"))
                   for x, y in zip(base, rows)):
                raise ValueError("Confirmed trade streams differ across advisory modes")
        events = read_advisory(path, mode, rows)
        # Score one directional advisory per bar, preserving category counts separately.
        scored = []
        for r in rows:
            code = events[r["time"]]
            buy, sell = bool(code & 21), bool(code & 42)
            if buy and sell:
                raise ValueError("Conflicting advisory directions")
            scored.append(dict(r, code=1 if buy else 2 if sell else 0))
        n = len(rows)
        results[mode] = dict(category_counts={
            name: sum(bool(v & bit) for v in events.values())
            for name, bit in (("early_buy", 1), ("early_sell", 2), ("continuation_buy", 4),
                              ("continuation_sell", 8), ("reentry_buy", 16), ("reentry_sell", 32))
        }, full_after_warmup=strong_move_metrics(scored, 200, n, 10),
            folds=[dict(oos=[lo, hi], metrics=strong_move_metrics(scored, lo, hi, 10))
                  for lo, hi in ((n*70//100, n*80//100), (n*80//100, n*90//100), (n*90//100, n))])
    return dict(scope="RESEARCH_ONLY_advisory_fixed_settings", symbol=base[0]["symbol"],
                timeframe=base[0]["tf"], bars=len(base), first_time=base[0]["time"],
                last_time=base[-1]["time"], source_sha256=sha(SOURCES["for"]),
                confirmed_trade_streams_identical=True,
                limitations=["All advisory switches enabled for probes",
                             "No parameter selection or rolling retraining",
                             "Non-overlapping 10-bar blocks, 2 ATR target before 1 ATR adverse",
                             "Advisories do not open positions; no execution PnL or release receipt"], results=results)


def read_capture(path, tag):
    pattern = r"FPAUDIT1\|[^\s]+"
    rows = {}
    for match in re.finditer(pattern, path.read_text(errors="replace")):
        fields = match.group().split("|")
        if len(fields) != 17 or fields[1] != tag or fields[2] != sha(SOURCES[tag]):
            raise ValueError("Wrong capture schema, tag or source hash")
        _, _, _, symbol, tf, ts, tc, o, h, l, c, code, entry, stop, exitp, event_time = fields[:16]
        if fields[16] != "END":
            raise ValueError("Missing capture terminator")
        ts, tc, code, event_time = map(int, (ts, tc, code, event_time))
        o, h, l, c = map(float, (o, h, l, c))
        if not all(math.isfinite(v) for v in (o, h, l, c)) or not (l <= min(o, c) <= max(o, c) <= h):
            raise ValueError("Invalid OHLC")
        if tc <= ts or not ts <= event_time <= tc or code not in (0, 1, 2, 4, 5, 6):
            raise ValueError("Invalid chart-bar event")
        def number(s):
            v = None if s == "na" else float(s)
            if v is not None and not math.isfinite(v):
                raise ValueError("Nonfinite event value")
            return v
        row = dict(symbol=symbol, tf=tf, time=ts, close_time=tc, o=o, h=h, l=l, c=c,
                   code=code, entry=number(entry), stop=number(stop), exit=number(exitp),
                   event_time=event_time)
        if code & 3 and (row["entry"] is None or row["stop"] is None):
            raise ValueError("Missing entry or initial stop")
        if code & 4 and row["exit"] is None:
            raise ValueError("Missing exit price")
        if ts in rows and rows[ts] != row:
            raise ValueError("Conflicting duplicate bar")
        rows[ts] = row
    if len(rows) < 250:
        raise ValueError("At least 250 distinct chart bars required")
    return [rows[t] for t in sorted(rows)]


def align(a, b):
    if len(a) != len(b):
        raise ValueError("Different bar counts")
    for x, y in zip(a, b):
        if any(x[k] != y[k] for k in ("symbol", "tf", "time", "close_time", "o", "h", "l", "c")):
            raise ValueError("Feed, timeframe, session or OHLC differs")
    if len({(r["symbol"], r["tf"]) for r in a}) != 1:
        raise ValueError("Mixed chart identities")


def trade_metrics(rows, lo, hi, cost_bps):
    position = None
    trades, orphan, invalid = [], 0, 0
    for i in range(lo, hi):
        row = rows[i]
        if row["code"] & 4:
            if position is None:
                orphan += 1
            elif row["exit"] is None:
                raise ValueError("Missing exit price")
            else:
                j, side, entry, risk = position
                price = row["exit"]
                # Exclude boundary candle extremes because intrabar order is unknown.
                middle = rows[j+1:i]
                favorable = [0, (price-entry)*side] + [
                    (r["h"]-entry if side == 1 else entry-r["l"]) for r in middle]
                adverse = [0, (entry-price)*side] + [
                    (entry-r["l"] if side == 1 else r["h"]-entry) for r in middle]
                r = ((price-entry)*side - entry*cost_bps/10000) / risk
                trades.append((r, max(favorable)/risk, max(adverse)/risk))
            position = None
        if row["code"] & 3:
            if position is not None:
                raise ValueError("Overlapping positions")
            side = 1 if row["code"] & 1 else -1
            entry, stop = row["entry"], row["stop"]
            if entry is None or stop is None or (entry-stop)*side <= 0:
                invalid += 1
                continue
            position = (i, side, entry, (entry-stop)*side)
    rs = [x[0] for x in trades]
    wins, losses = sum(max(x, 0) for x in rs), sum(max(-x, 0) for x in rs)
    equity = peak = dd = 0.0
    for r in rs:
        equity += r
        peak = max(peak, equity)
        dd = max(dd, peak-equity)
    n = len(rs)
    return dict(trades=n, expectancy_r=sum(rs)/n if n else None,
                pf=wins/losses if losses else None, drawdown_r=dd,
                mfe_r=sum(x[1] for x in trades)/n if n else None,
                mae_r=sum(x[2] for x in trades)/n if n else None,
                orphan_exits=orphan, invalid_entries=invalid, open_at_end=position is not None)


def entry_comparison(a, b, lo, hi):
    x = [(r["time"], 1 if r["code"] & 1 else -1) for r in a[lo:hi] if r["code"] & 3]
    y = [(r["time"], 1 if r["code"] & 1 else -1) for r in b[lo:hi] if r["code"] & 3]
    xa, ya = set(x), set(y)
    return dict(sec_entries=len(x), for_entries=len(y), same_bar_direction=len(xa & ya),
                sec_only=len(xa-ya), for_only=len(ya-xa))


def strong_move_metrics(rows, lo, hi, horizon):
    """Score confirmed entries against independent, non-overlapping ATR blocks."""
    bars = [(r["time"], r["o"], r["h"], r["l"], r["c"], 0) for r in rows]
    blocks = move_blocks(bars, lo, hi, horizon)
    signals = matched = moves = 0
    delays = []
    for anchor, end, direction, hit in blocks:
        events = [(i, 1 if rows[i]["code"] & 1 else -1)
                  for i in range(anchor, end) if rows[i]["code"] & 3]
        signals += len(events)
        moves += direction != 0
        valid = [i for i, side in events if side == direction and hit is not None and i < hit]
        if direction and valid:
            matched += 1
            delays.append(valid[0] - anchor)
    return dict(signals=signals, strong_moves=moves, matched=matched,
                missed=moves-matched, precision=matched/signals if signals else None,
                recall=matched/moves if moves else None,
                mean_latency_bars=sum(delays)/len(delays) if delays else None,
                scored_blocks=len(blocks))


def analyze(a, b, cost_bps):
    align(a, b)
    if not math.isfinite(cost_bps) or cost_bps < 0:
        raise ValueError("Negative cost")
    n = len(a)
    folds = []
    for left, right in ((70, 80), (80, 90), (90, 100)):
        lo, hi = n*left//100, n*right//100
        folds.append(dict(train=[0, n*60//100], validation=[n*60//100, n*70//100],
                          oos=[lo, hi], comparison=entry_comparison(a, b, lo, hi),
                          sec=trade_metrics(a, lo, hi, cost_bps),
                          forphan=trade_metrics(b, lo, hi, cost_bps),
                          strong_moves={k: strong_move_metrics(r, lo, hi, 10)
                                        for k, r in (("sec", a), ("for", b))}))
    return dict(scope="RESEARCH_ONLY_chart_bar_Pine_logs_fixed_settings",
                symbol=a[0]["symbol"], timeframe=a[0]["tf"], bars=n,
                first_time=a[0]["time"], last_time=a[-1]["time"],
                source_sha256={k: sha(v) for k, v in SOURCES.items()},
                cost_bps_assumed_round_trip=cost_bps,
                comparison=entry_comparison(a, b, 200, n),
                full_after_warmup={k: dict(trade=trade_metrics(r, 200, n, cost_bps),
                                           strong_moves=strong_move_metrics(r, 200, n, 10))
                                   for k, r in (("sec", a), ("for", b))}, folds=folds,
                limitations=["Fixed settings; no parameter selection or rolling retraining",
                             "OOS starts flat and excludes boundary-crossing trades",
                             "MFE/MAE exclude boundary candle extremes",
                             "Strong moves use non-overlapping 10-bar blocks, 2 ATR target before 1 ATR adverse; ambiguous blocks excluded",
                             "Latency is measured from block anchor; alert delivery is not verified",
                             "Verify chart settings, session and source manually; no release receipt generated"])


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="command", required=True)
    g = sub.add_parser("probe")
    g.add_argument("tag", choices=SOURCES)
    g.add_argument("output", type=Path)
    g.add_argument("--mode", choices=MODES)
    m = sub.add_parser("modes")
    for mode in MODES:
        m.add_argument(f"--{mode}", type=Path, required=True)
    m.add_argument("--out", type=Path, required=True)
    c = sub.add_parser("analyze")
    c.add_argument("sec_log", type=Path)
    c.add_argument("for_log", type=Path)
    c.add_argument("--cost-bps", type=float, required=True)
    c.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    if args.command == "probe":
        probe(args.tag, args.output, args.mode)
    elif args.command == "modes":
        report = analyze_modes({mode: getattr(args, mode) for mode in MODES})
        args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    else:
        report = analyze(read_capture(args.sec_log, "sec"), read_capture(args.for_log, "for"), args.cost_bps)
        args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

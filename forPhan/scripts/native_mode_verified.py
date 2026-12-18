#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Generate attested advisory probes and compare three native modes on common bars."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re

import native_settings_fast_probe as fast
from native_mode_walk_forward import BASE, select, windows
from tv_audit_capture import MODES, SOURCES, align, read_advisory, read_capture, sha, strong_move_metrics, trade_metrics


def generate(mode):
    if mode not in MODES:
        raise ValueError("Unknown mode")
    text, _ = fast.generate("for")
    marker = '\nif barstate.islastconfirmedhistory\n    log.info("FPSET2|'
    if text.count(marker) != 1:
        raise ValueError("Unexpected fast probe")
    prefix = text.split(marker)[0]
    old = 'forphanMode = input.string("Cân bằng"'
    old_check = 'fpDefaultsMatch := fpDefaultsMatch and forphanMode == "Cân bằng"'
    if prefix.count(old) != 1 or prefix.count(old_check) != 1:
        raise ValueError("Unexpected mode declaration")
    prefix = prefix.replace(old, f'forphanMode = input.string("{MODES[mode]}"', 1)
    prefix = prefix.replace(old_check, f'fpDefaultsMatch := fpDefaultsMatch and forphanMode == "{MODES[mode]}"', 1)
    for name in ("earlySignalOn", "continuationSignalOn", "reEntrySignalOn"):
        declaration = name + " = input.bool(false"
        check = f"fpDefaultsMatch := fpDefaultsMatch and {name} == false"
        if prefix.count(declaration) != 1 or prefix.count(check) != 1:
            raise ValueError("Unexpected advisory input: " + name)
        prefix = prefix.replace(declaration, name + " = input.bool(true", 1)
        prefix = prefix.replace(check, f"fpDefaultsMatch := fpDefaultsMatch and {name} == true", 1)
    indicator = 'indicator("FPA for", shorttitle = "FPA for"'
    if prefix.count(indicator) != 1:
        raise ValueError("Unexpected probe declaration")
    prefix = prefix.replace(indicator, f'indicator("FP Mode {mode}", shorttitle = "FP Mode {mode}"', 1)
    prefix += f'''
if barstate.isconfirmed and bar_index >= last_bar_index - 599
    int adv = (earlyBuyEvent ? 1 : 0) + (earlySellEvent ? 2 : 0) + (continuationBuyEvent ? 4 : 0) + (continuationSellEvent ? 8 : 0) + (reEntryBuyEvent ? 16 : 0) + (reEntrySellEvent ? 32 : 0)
    log.info("FPAADV1|{mode}|{sha(SOURCES["for"])}|" + str.tostring(time) + "|" + str.tostring(adv) + "|END")
'''
    digest = hashlib.sha256(prefix.encode()).hexdigest()
    receipt = (f'\nif barstate.islastconfirmedhistory\n    log.info("FPAMSET1|{mode}|'
               f'{sha(SOURCES["for"])}|{digest}|" + str.tostring(time) + "|" + '
               '(fpDefaultsMatch ? "1" : "0") + "|END")\n')
    return prefix + receipt, digest


def capture(path, mode):
    _, digest = generate(mode)
    matches = re.findall(r"FPAMSET1\|[^\s]*?\|END", path.read_text(errors="replace"))
    if len(matches) != 1:
        raise ValueError("Exactly one mode settings receipt required")
    fields = matches[0].split("|")
    if (len(fields) != 7 or fields[:4] != ["FPAMSET1", mode, sha(SOURCES["for"]), digest]
            or fields[5:] != ["1", "END"]):
        raise ValueError("Invalid mode settings receipt")
    rows = read_capture(path, "for")
    if int(fields[4]) not in {r["time"] for r in rows}:
        raise ValueError("Receipt outside capture")
    return rows, read_advisory(path, mode, rows), dict(probe_prefix_sha256=digest, capture_sha256=sha(path))


def evaluate(paths, cost, after_ms=None, allowed_times=None):
    if set(paths) != set(MODES) or not math.isfinite(cost) or cost < 0:
        raise ValueError("Three modes and finite nonnegative cost required")
    captures = {m: capture(p, m) for m, p in paths.items()}
    common = set.intersection(*({r["time"] for r in data[0]} for data in captures.values()))
    if after_ms is not None:
        common = {t for t in common if t > after_ms}
    if allowed_times is not None:
        common &= set(allowed_times)
    times = sorted(common)
    if len(times) < 250:
        raise ValueError("Insufficient common bars")
    rows = {}
    for mode, (data, _, _) in captures.items():
        index = {r["time"]: i for i, r in enumerate(data)}
        lo, hi = index[times[0]], index[times[-1]] + 1
        rows[mode] = data[lo:hi]
        if [r["time"] for r in rows[mode]] != times:
            raise ValueError("Internal gap in mode capture")
    base = rows[BASE]
    streams, categories = {}, {}
    for mode, data in rows.items():
        align(base, data)
        if any(any(a[k] != b[k] for k in ("code", "entry", "stop", "exit", "event_time"))
               for a, b in zip(base, data)):
            raise ValueError("Confirmed trades differ across modes")
        events = captures[mode][1]
        stream = []
        for row in data:
            code = events[row["time"]]
            buy, sell = bool(code & 21), bool(code & 42)
            if buy and sell:
                raise ValueError("Conflicting advisory directions")
            stream.append(dict(row, code=1 if buy else 2 if sell else 0))
        streams[mode] = stream
        categories[mode] = {name: sum(bool(events[t] & bit) for t in times)
                            for name, bit in (("early_buy", 1), ("early_sell", 2),
                            ("continuation_buy", 4), ("continuation_sell", 8),
                            ("reentry_buy", 16), ("reentry_sell", 32))}
    folds = []
    ranges = list(windows(len(base)))
    if not ranges:
        raise ValueError("Insufficient bars for chronological folds")
    for train, validation, oos in ranges:
        def scores(bounds):
            return {m: strong_move_metrics(r, *bounds, 10) for m, r in streams.items()}
        t, v = scores(train), scores(validation)
        chosen, fallback = select(t, v)
        folds.append(dict(train=train, validation=validation, oos=oos, selected=chosen,
                          fallback=fallback, train_metrics=t, validation_metrics=v,
                          oos_selected=strong_move_metrics(streams[chosen], *oos, 10),
                          oos_balanced=strong_move_metrics(streams[BASE], *oos, 10),
                          confirmed_trades=trade_metrics(base, *oos, cost)))
    return dict(scope="research_only_attested_native_advisory", symbol=base[0]["symbol"],
                timeframe=base[0]["tf"], bars=len(base), first_time=times[0], last_time=times[-1],
                last_capture_time=max(d[0][-1]["time"] for d in captures.values()), cutoff_ms=after_ms,
                source_sha256=sha(SOURCES["for"]), receipts={m: d[2] for m, d in captures.items()},
                capture_bars={m: len(d[0]) for m, d in captures.items()},
                category_counts=categories, folds=folds, cost_bps_assumed_round_trip=cost,
                selection_rule=dict(min_signals=3, max_precision_recall_drop=.05,
                                    objective="validation recall, precision, lower latency"),
                promotion=False, limitations=["Advisories do not change confirmed trades",
                    "Historical windows may already have been inspected",
                    "No alert delivery or broker execution verification"])


def status():
    """Inventory registered mode evidence without treating old sources as current."""
    root = Path(__file__).resolve().parents[2]
    shared = root / "nghien-cuu-chung"
    index = json.loads((shared / "index.json").read_text())
    matrix = json.loads((shared / "ma-tran-nghien-cuu.json").read_text())
    source = sha(SOURCES["for"])
    current, historical = [], []
    for entry in index["reports"]:
        name = entry["file"]
        if not (name.startswith("tv-walk-forward-modes-") or
                (name.startswith("tv-pine-") and "-modes-" in name) or
                name.startswith("forphan-mode-verified-")):
            continue
        path = shared / "doi-chieu" / name
        if sha(path) != entry["sha256"]:
            raise ValueError("Mode report hash mismatch: " + name)
        data = json.loads(path.read_text())
        record = dict(report=name, source_sha256=data.get("source_sha256"),
                      symbol=data.get("symbol"), timeframe=data.get("timeframe"))
        if (data.get("scope") == "research_only_attested_native_advisory"
                and data.get("source_sha256") == source and set(data.get("receipts", {})) == set(MODES)):
            current.append(record)
        else:
            historical.append(record)
    return dict(scope="mode_evidence_inventory", source_sha256=source,
                expected_contexts=matrix["coverage"]["expected"],
                current_attested_contexts=len({(r["symbol"], r["timeframe"]) for r in current}),
                current=current, historical_or_unattested=historical, promotion=False)


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="command", required=True)
    gen = sub.add_parser("probe")
    gen.add_argument("mode", choices=MODES)
    gen.add_argument("--out", type=Path, required=True)
    sub.add_parser("status").add_argument("--out", type=Path, required=True)
    run = sub.add_parser("evaluate")
    for mode in MODES:
        run.add_argument("--" + mode, type=Path, required=True)
    run.add_argument("--cost-bps", type=float, required=True)
    run.add_argument("--after-ms", type=int, help="Score only bars opened after this UTC cutoff")
    run.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    if args.command == "probe":
        if args.out.resolve() in {p.resolve() for p in SOURCES.values()}:
            p.error("Refusing to overwrite production Pine")
        with args.out.open("x") as f:
            f.write(generate(args.mode)[0])
    else:
        result = status() if args.command == "status" else evaluate({m: getattr(args, m) for m in MODES}, args.cost_bps, args.after_ms)
        with args.out.open("x") as f:
            f.write(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

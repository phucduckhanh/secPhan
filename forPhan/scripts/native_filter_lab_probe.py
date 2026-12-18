#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Generate a temporary TradingView probe and compare its native values with research."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import tempfile

from build_filter_lab import OUTPUT, SOURCE, replace_once
from native_entry_filter_research import features, accepts, filtered_rows
from tv_audit_capture import align, read_capture, sha, trade_metrics, strong_move_metrics

LAB_HASH = sha(OUTPUT)
PROBE_SUFFIX = '''
// Temporary native research capture. Do not publish or use for trading.
f_labNum(float x) => na(x) ? "na" : str.tostring(x, "#.##########")
if barstate.isconfirmed and bar_index >= last_bar_index - 499
    int labCode = (buyEvent ? 1 : 0) + (sellEvent ? 2 : 0) + (exitEvent ? 4 : 0)
    log.info("FPLAB1|LABHASH|MODE|" + syminfo.tickerid + "|" + timeframe.period + "|" + str.tostring(time) + "|" + str.tostring(time_close) + "|" + f_labNum(open) + "|" + f_labNum(high) + "|" + f_labNum(low) + "|" + f_labNum(close) + "|" + str.tostring(labCode) + "|" + f_labNum(buyEvent or sellEvent ? entry : na) + "|" + f_labNum(buyEvent or sellEvent ? initialSL : na) + "|" + f_labNum(exitEvent ? exitPrice : na) + "|" + str.tostring(exitEvent ? exitTime : time_close) + "|" + f_labNum(fpAdx) + "|" + f_labNum(fpPlus) + "|" + f_labNum(fpMinus) + "|" + f_labNum(fpEfficiency) + "|" + str.tostring(trend) + "|" + (f_fpLabGate(trend) ? "1" : "0") + "|END")
'''
MODES = {"off": "Tắt", "adx14": "ADX14 + DI", "efficiency10": "Hiệu quả 10 nến", "both": "Cả hai"}


def probe(mode):
    source = OUTPUT.read_text()
    source = replace_once(source, 'fpLabFilter = input.string("Tắt"',
                          'fpLabFilter = input.string("' + MODES[mode] + '"')
    source = replace_once(source, 'indicator("forPhan Lab", shorttitle = "FP Lab"',
                          'indicator("forPhan Probe", shorttitle = "FP Probe"')
    # The guide is display-only. Omit it to keep native logging within runtime limits.
    start = source.find("// Bảng hướng dẫn độc lập")
    end = source.find("// 7. BẢN QUYỀN", start)
    if start < 0 or end <= start:
        raise ValueError("Missing guide anchors")
    source = source[:start] + source[end:]
    return source + PROBE_SUFFIX.replace("LABHASH", LAB_HASH).replace("MODE", mode)



def feature_probe():
    return '''// © 2026 @phucduckhanh · Bảo lưu mọi quyền.
//@version=6
indicator("forPhan Feature Probe", shorttitle = "FP Features", overlay = false, calc_bars_count = 2500)
[fpPlus, fpMinus, fpAdx] = ta.dmi(14, 14)
float fpPath = math.sum(math.abs(ta.change(close)), 10)
float fpEfficiency = fpPath > 0 ? (close - close[10]) / fpPath : na
f_num(float x) => na(x) ? "na" : str.tostring(x, "#.##########")
if barstate.isconfirmed and bar_index >= last_bar_index - 499
    log.info("FPFEAT1|LABHASH|" + syminfo.tickerid + "|" + timeframe.period + "|" + str.tostring(time) + "|" + str.tostring(time_close) + "|" + f_num(open) + "|" + f_num(high) + "|" + f_num(low) + "|" + f_num(close) + "|" + f_num(fpAdx) + "|" + f_num(fpPlus) + "|" + f_num(fpMinus) + "|" + f_num(fpEfficiency) + "|END")
'''.replace("LABHASH", LAB_HASH)


def analyze_features(path):
    matches = re.findall(r"FPFEAT1\|[^\s]+", path.read_text(errors="replace"))
    rows, values, identity = {}, {}, None
    for match in matches:
        f = match.split("|")
        if len(f) != 15 or f[1] != LAB_HASH or f[-1] != "END":
            raise ValueError("Invalid feature probe schema or lab hash")
        if identity is None:
            identity = (f[2], f[3])
        if identity != (f[2], f[3]):
            raise ValueError("Mixed chart identities")
        t, tc = int(f[4]), int(f[5])
        o, h, l, c = map(float, f[6:10])
        if t in rows or tc <= t or not l <= min(o, c) <= max(o, c) <= h:
            raise ValueError("Duplicate bar or invalid OHLC")
        rows[t] = dict(o=o, h=h, l=l, c=c)
        nums = [None if x == "na" else float(x) for x in f[10:14]]
        if any(x is not None and not math.isfinite(x) for x in nums):
            raise ValueError("Nonfinite feature")
        values[t] = nums
    if len(rows) < 300:
        raise ValueError("At least 300 native feature bars required")
    times = sorted(rows)
    computed = features([rows[t] for t in times])

    def compare(warmup):
        errors, availability = [[] for _ in range(4)], [0]*4
        gate_errors = dict(adx14=0, efficiency10=0, both=0)
        gate_passes = {k: 0 for k in gate_errors}
        for i, t in enumerate(times):
            if i < warmup:
                continue
            native = values[t]
            for j, v in enumerate(native):
                expected = computed[j][i]
                if v is None or expected is None:
                    availability[j] += v is not expected
                else:
                    errors[j].append(abs(v - expected))
            for side in (-1, 1):
                adx, plus, minus, eff = native
                dmi = adx is not None and plus is not None and minus is not None and adx >= 20 and (plus-minus)*side > 0
                efficiency = eff is not None and eff*side >= .30
                expected = dict(adx14=dmi, efficiency10=efficiency, both=dmi and efficiency)
                for variant, native_gate in expected.items():
                    gate_errors[variant] += native_gate != accepts(variant, side, i, computed)
                    gate_passes[variant] += native_gate
        maxima = [max(e) if e else None for e in errors]
        return dict(checked_bars=len(times)-warmup, warmup_bars=warmup,
                    max_absolute_error=dict(zip(("adx14", "plus_di", "minus_di", "efficiency10"), maxima)),
                    availability_mismatches=availability, gate_mismatches=gate_errors,
                    native_gate_passes_both_directions=gate_passes,
                    feature_parity=all(x is not None and x <= 1e-6 for x in maxima)
                    and not any(availability) and not any(gate_errors.values()))

    checks = {str(w): compare(w) for w in (100, 200, 250)}
    return dict(scope="native_feature_parity_research_only", symbol=identity[0],
                timeframe=identity[1], bars=len(times), first_time=times[0],
                last_time=times[-1], lab_sha256=LAB_HASH,
                probe_sha256=hashlib.sha256(feature_probe().encode()).hexdigest(),
                capture_sha256=sha(path), tolerance=1e-6,
                selected_warmup_bars=250, checks=checks,
                feature_parity=checks["250"]["feature_parity"], release_eligible=False,
                limits=["Warmup 250 selected after inspecting this sample",
                        "Standalone Pine feature probe, not full Lab event replay",
                        "No independent holdout or profitability validation"])


def read_probe(path, mode):
    matches = re.findall(r"FPLAB1\|[^\s]+", path.read_text(errors="replace"))
    if not matches:
        raise ValueError("No FPLAB1 records")
    converted, values = [], {}
    for match in matches:
        f = match.split("|")
        if len(f) != 23 or f[1] != LAB_HASH or f[2] != mode or f[-1] != "END":
            raise ValueError("Invalid probe schema, mode or source hash")
        t = int(f[5])
        if t in values:
            raise ValueError("Duplicate probe bar")
        nums = [None if v == "na" else float(v) for v in f[16:20]]
        if any(v is not None and not math.isfinite(v) for v in nums):
            raise ValueError("Nonfinite feature")
        if f[21] not in ("0", "1") or f[20] not in ("-1", "0", "1"):
            raise ValueError("Invalid gate or trend")
        values[t] = (nums, int(f[20]), f[21] == "1")
        converted.append("|".join(["FPAUDIT1", "for", sha(SOURCE), *f[3:16], "END"]))
    # Reuse the strict OHLC and event schema validation. The conversion is internal only.
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "converted.txt"
        p.write_text("\n".join(converted))
        rows = read_capture(p, "for")
    return rows, values


def analyze(path, mode, baseline=None):
    rows, native = read_probe(path, mode)
    f = features(rows)
    errors = [[], [], [], []]
    gate_mismatch = 0
    checked = 0
    for i, row in enumerate(rows):
        nums, trend, gate = native[row["time"]]
        if i < 250:
            continue
        checked += 1
        for j in range(4):
            if nums[j] is not None and f[j][i] is not None:
                errors[j].append(abs(nums[j] - f[j][i]))
            elif nums[j] is not None or f[j][i] is not None:
                raise ValueError("Feature availability differs after warmup")
        expected = accepts("native" if mode == "off" else mode, trend, i, f)
        gate_mismatch += gate != expected
    result = dict(scope="native_lab_replay_research_only", mode=mode,
                  symbol=rows[0]["symbol"], timeframe=rows[0]["tf"], bars=len(rows),
                  first_time=rows[0]["time"], last_time=rows[-1]["time"],
                  lab_sha256=LAB_HASH, probe_sha256=hashlib.sha256(probe(mode).encode()).hexdigest(),
                  capture_sha256=sha(path), checked_after_warmup=checked, warmup_bars=250,
                  max_absolute_error=dict(zip(("adx14", "plus_di", "minus_di", "efficiency10"),
                                               (max(e) if e else None for e in errors))),
                  gate_mismatches=gate_mismatch, tolerance=1e-6,
                  feature_parity=all(e and max(e) <= 1e-6 for e in errors) and gate_mismatch == 0,
                  native_trades=trade_metrics(rows, 250, len(rows), 10),
                  limits=["Chart-bar mode only", "10 bps round-trip cost assumed",
                          "Warmup 250 chosen after standalone feature sample inspection",
                          "Feature parity does not establish profitability or release readiness"])
    if baseline:
        base = read_capture(baseline, "for")
        a, b = {r["time"]: r for r in base}, {r["time"]: r for r in rows}
        times = sorted(a.keys() & b.keys())
        if len(times) < 250:
            raise ValueError("Insufficient common baseline bars")
        keys = ("symbol", "tf", "time", "close_time", "o", "h", "l", "c")
        if any(any(a[t][k] != b[t][k] for k in keys) for t in times):
            raise ValueError("Baseline identity or OHLC differs")
        common_base = [a[t] for t in times]
        common_lab = [b[t] for t in times]
        model = filtered_rows(common_base, "native" if mode == "off" else mode, features(common_base))
        diffs = [i for i in range(250, len(times)) if model[i]["code"] != common_lab[i]["code"]]
        price_diffs = []
        for i in range(250, len(times)):
            if model[i]["code"] != common_lab[i]["code"]:
                continue
            relevant = (("entry", "stop") if model[i]["code"] & 3 else ()) + (("exit", "event_time") if model[i]["code"] & 4 else ())
            if any(model[i][k] is None or common_lab[i][k] is None
                   or abs(model[i][k] - common_lab[i][k]) > 1e-6 for k in relevant):
                price_diffs.append(i)
        result["counterfactual_comparison"] = dict(common_bars=len(times),
            checked_bars=len(times)-250,
            event_value_mismatches=len(price_diffs),
            baseline_signals=strong_move_metrics(common_base, 250, len(times), 10),
            lab_signals=strong_move_metrics(common_lab, 250, len(times), 10),
            baseline_trades=trade_metrics(common_base, 250, len(times), 10),
            lab_trades=trade_metrics(common_lab, 250, len(times), 10),
            baseline_sha256=sha(baseline), event_code_mismatches=len(diffs),
            first_mismatch_times=[times[i] for i in diffs[:10]],
            note="Counterfactual retains original exits. Pine may enter after skipped trades.")
    return result


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="command", required=True)
    g = sub.add_parser("probe")
    g.add_argument("mode", choices=MODES)
    g.add_argument("out", type=Path)
    a = sub.add_parser("analyze")
    a.add_argument("mode", choices=MODES)
    a.add_argument("capture", type=Path)
    a.add_argument("--baseline", type=Path)
    a.add_argument("--out", type=Path, required=True)
    fg = sub.add_parser("feature-probe")
    fg.add_argument("out", type=Path)
    fa = sub.add_parser("feature-analyze")
    fa.add_argument("capture", type=Path)
    fa.add_argument("--out", type=Path, required=True)
    suite = sub.add_parser("suite")
    for mode in ("adx14", "efficiency10", "both"):
        suite.add_argument("--" + mode, type=Path, required=True)
    suite.add_argument("--features", type=Path, required=True)
    suite.add_argument("--baseline", type=Path, required=True)
    suite.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    if args.command == "suite":
        modes = ("adx14", "efficiency10", "both")
        captures = {m: getattr(args, m) for m in modes}
        rows = [read_probe(captures[m], m)[0] for m in modes]
        for other in rows[1:]:
            align(rows[0], other)
        report = dict(scope="native_filter_lab_suite_research_only",
                      identical_chart_bars_across_modes=True,
                      standalone_features=analyze_features(args.features),
                      modes={m: analyze(captures[m], m, args.baseline) for m in modes},
                      promotion=False, release_eligible=False,
                      limits=["Same historical chart sample, not an independent holdout",
                              "Few closed trades, boundary-crossing positions excluded",
                              "No walk-forward selection or full release evidence"])
        args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    elif args.command == "feature-probe":
        if args.out.resolve() in (SOURCE.resolve(), OUTPUT.resolve()):
            p.error("Refusing to overwrite Pine source")
        args.out.write_text(feature_probe())
    elif args.command == "feature-analyze":
        args.out.write_text(json.dumps(analyze_features(args.capture), ensure_ascii=False,
                                       indent=2, allow_nan=False) + "\n")
    elif args.command == "probe":
        if args.out.resolve() in (SOURCE.resolve(), OUTPUT.resolve()):
            p.error("Refusing to overwrite Pine source")
        args.out.write_text(probe(args.mode))
    else:
        args.out.write_text(json.dumps(analyze(args.capture, args.mode, args.baseline),
                                       ensure_ascii=False, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

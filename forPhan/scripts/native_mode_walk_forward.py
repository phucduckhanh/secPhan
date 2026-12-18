#!/usr/bin/env python3
"""Rolling advisory-mode evaluation from aligned TradingView Pine captures.

Research only. Advisory modes do not change confirmed trades in current Pine.
"""
import argparse
import hashlib
import json
from pathlib import Path

from tv_audit_capture import MODES, SOURCES, align, read_advisory, read_capture, sha, strong_move_metrics, trade_metrics

BASE = "balanced"
MIN_SIGNALS = 3
MAX_DROP = 0.05


def windows(n):
    """Expanding training, trailing validation, disjoint next-period OOS."""
    for cut in (60, 70, 80, 90):
        train_end, test_start, test_end = (n*(cut-10)//100, n*cut//100, n*(cut+10)//100)
        if train_end > 200 and train_end < test_start < test_end <= n:
            yield (200, train_end), (train_end, test_start), (test_start, test_end)


def select(train, validation):
    baseline = validation[BASE]
    eligible = []
    for mode in MODES:
        v = validation[mode]
        if (train[mode]["signals"] >= MIN_SIGNALS and v["signals"] >= MIN_SIGNALS
                and v["precision"] is not None and v["recall"] is not None
                and baseline["precision"] is not None and baseline["recall"] is not None
                and v["precision"] >= baseline["precision"] - MAX_DROP
                and v["recall"] >= baseline["recall"] - MAX_DROP):
            eligible.append(mode)
    if not eligible:
        return BASE, True
    def score(mode):
        v = validation[mode]
        latency = v["mean_latency_bars"]
        return (v["recall"], v["precision"], -(latency if latency is not None else float("inf")),
                mode == BASE)
    return max(eligible, key=score), False


def evaluate(paths, cost_bps):
    if set(paths) != set(MODES):
        raise ValueError("All three modes required")
    base = read_capture(paths[BASE], "for")
    streams = {}
    for mode, path in paths.items():
        rows = read_capture(path, "for")
        align(base, rows)
        if any(any(x[k] != y[k] for k in ("code", "entry", "stop", "exit", "event_time"))
               for x, y in zip(base, rows)):
            raise ValueError("Confirmed trade streams differ")
        advisory = read_advisory(path, mode, rows)
        stream = []
        for row in rows:
            code = advisory[row["time"]]
            buy, sell = bool(code & 21), bool(code & 42)
            if buy and sell:
                raise ValueError("Conflicting advisory directions")
            stream.append(dict(row, code=1 if buy else 2 if sell else 0))
        streams[mode] = stream
    folds = []
    for train, validation, oos in windows(len(base)):
        def scores(bounds):
            return {m: strong_move_metrics(r, *bounds, 10) for m, r in streams.items()}
        t, v = scores(train), scores(validation)
        chosen, fallback = select(t, v)
        # OOS is evaluated only after choosing using past data.
        folds.append(dict(train=train, validation=validation, oos=oos, selected=chosen,
                          fallback=fallback, train_metrics=t, validation_metrics=v,
                          oos_selected=strong_move_metrics(streams[chosen], *oos, 10),
                          oos_balanced=strong_move_metrics(streams[BASE], *oos, 10),
                          confirmed_trades=trade_metrics(base, *oos, cost_bps)))
    return dict(scope="research_only_native_advisory_walk_forward",
                symbol=base[0]["symbol"], timeframe=base[0]["tf"], bars=len(base),
                first_time=base[0]["time"], last_time=base[-1]["time"],
                source_sha256=sha(SOURCES["for"]),
                log_sha256={m: hashlib.sha256(p.read_bytes()).hexdigest() for m, p in paths.items()},
                cost_bps_assumed_round_trip=cost_bps,
                selection_rule=dict(min_signals=MIN_SIGNALS, max_precision_recall_drop=MAX_DROP,
                                    objective="validation recall, precision, lower latency; prefer balanced on tie"),
                folds=folds, promotion=False,
                limitations=["Advisories do not alter confirmed entries or exits",
                             "Fixed settings within each captured mode; selection occurs across modes only",
                             "Independent 10-bar ATR blocks, ambiguous hits excluded",
                             "Boundary-crossing trades excluded; OOS starts flat",
                             "No live execution, alert delivery or broker cost verification",
                             "Single chart sample cannot establish a default for other feeds or symbols"])


def main():
    p = argparse.ArgumentParser()
    for mode in MODES:
        p.add_argument("--" + mode, type=Path, required=True)
    p.add_argument("--cost-bps", type=float, required=True)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    import math
    if not math.isfinite(args.cost_bps) or args.cost_bps < 0:
        p.error("cost must be finite and nonnegative")
    result = evaluate({m: getattr(args, m) for m in MODES}, args.cost_bps)
    args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

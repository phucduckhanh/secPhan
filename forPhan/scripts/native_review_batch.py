#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Review submitted post-cutoff native pairs and advisory modes across registered contexts."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
import re
from pathlib import Path

import native_holdout_gate as gate
import native_mode_verified as modes
import native_review_all as all_review
from tv_audit_capture import MODES, align, sha

ROOT = Path(__file__).resolve().parents[2]
PLAN = ROOT / "forPhan/kiem-thu/native-all-plan-20261218.json"
REPORT = ROOT / "forPhan/kiem-thu/native-batch-review.json"
APPROVAL = ROOT / "forPhan/kiem-thu/native-batch-approval.json"
SCRIPTS = ("native_review_batch.py", "native_mode_verified.py", "native_review_all.py")


def script_hashes():
    return {n: sha(Path(__file__).with_name(n)) for n in SCRIPTS}


def minimum_mode_bars():
    return next(n for n in range(250, 1000) if len(list(modes.windows(n))) >= 3)


def aligned_mode_times(pairs, paths, market, cutoff):
    """Require the mode probes and paired candidate to share the same confirmed stream."""
    _, candidate = gate.merge_pairs(pairs, market, cutoff)
    probes = {m: modes.capture(paths[m], m)[0] for m in MODES}
    probes = {m: [r for r in rows if r["time"] > cutoff] for m, rows in probes.items()}
    streams = {"candidate": candidate, **probes}
    common = sorted(set.intersection(*({r["time"] for r in rows} for rows in streams.values())))
    if len(common) < minimum_mode_bars():
        raise ValueError("insufficient_common_post_cutoff_bars")
    windows = {}
    for tag, rows in streams.items():
        index = {r["time"]: i for i, r in enumerate(rows)}
        window = rows[index[common[0]]:index[common[-1]]+1]
        if [r["time"] for r in window] != common:
            raise ValueError("internal_gap_in_common_window")
        windows[tag] = window
    base = windows["candidate"]
    for tag in MODES:
        rows = windows[tag]
        align(base, rows)
        if any(any(a[k] != b[k] for k in ("code", "entry", "stop", "exit", "event_time"))
               for a, b in zip(base, rows)):
            raise ValueError("mode_confirmed_stream_mismatch")
    return common


def evaluate_context(plan, market, item):
    pairs = [(Path(p["sec"]), Path(p["for"])) for p in item["pairs"]]
    if not pairs:
        raise ValueError("paired_captures_required")
    result = all_review.evaluate(plan, pairs, market["symbol"], market["timeframe"])
    result["capture_sha256"] = [dict(sec=sha(s), **{"for": sha(f)}) for s, f in pairs]
    reasons = list(result.get("blocked_by", []))
    if result.get("eligible_for_review"):
        trade = result["for"]["trade"]
        if trade["expectancy_r"] is None or trade["expectancy_r"] <= 0 or trade["pf"] is None or trade["pf"] <= 1:
            reasons.append("candidate_profit_factor_or_expectancy")
        scores = [result[tag] for tag in ("sec", "for")]
        scores.extend(fold[tag] for fold in result["folds"] for tag in ("sec", "for"))
        if any(s["trade"]["invalid_entries"] != 0 for s in scores):
            reasons.append("invalid_entry_risk")
        if not all(score_valid(s) for s in scores):
            reasons.append("incomplete_or_invalid_scores")
    mode_result = None
    if set(item.get("modes", {})) != set(MODES):
        reasons.append("three_mode_captures_required")
    else:
        paths = {m: Path(item["modes"][m]) for m in MODES}
        common = aligned_mode_times(pairs, paths, market, plan["cutoff_ms"])
        mode_result = modes.evaluate(paths, gate.COST_BPS, plan["cutoff_ms"], common)
        folds = mode_result["folds"]
        if len(folds) < 3 or any(f["fallback"] or f["oos_selected"]["precision"] is None
                                 or f["oos_selected"]["recall"] is None for f in folds):
            reasons.append("insufficient_mode_oos_evidence")
    if not result["eligible_for_review"] and not reasons:
        reasons.append("paired_review_not_eligible")
    return dict(symbol=market["symbol"], timeframe=market["timeframe"],
                eligible_for_manual_review=not reasons and result["eligible_for_review"],
                blocked_by=reasons, paired=result, modes=mode_result)


def build(plan, submissions):
    if plan != all_review.registration(plan["cutoff_ms"]):
        raise ValueError("Registration changed")
    markets = {(m["symbol"], m["timeframe"]): m for m in plan["markets"]}
    supplied = {}
    if not isinstance(submissions, list):
        raise ValueError("Manifest must be a list")
    for item in submissions:
        key = item["symbol"], item["timeframe"]
        if key not in markets or key in supplied:
            raise ValueError("Unknown or duplicate chart context")
        supplied[key] = item
    results = []
    for key, market in markets.items():
        if key not in supplied:
            results.append(dict(symbol=key[0], timeframe=key[1],
                                eligible_for_manual_review=False, blocked_by=["no_submission"]))
            continue
        try:
            results.append(evaluate_context(plan, market, supplied[key]))
        except (ValueError, KeyError, OSError, TypeError) as exc:
            known = {"insufficient_common_post_cutoff_bars", "internal_gap_in_common_window",
                     "mode_confirmed_stream_mismatch", "paired_captures_required"}
            reason = str(exc) if isinstance(exc, ValueError) and str(exc) in known else "invalid_submission"
            results.append(dict(symbol=key[0], timeframe=key[1], eligible_for_manual_review=False,
                                blocked_by=[reason], error_type=type(exc).__name__))
    ready = sum(r["eligible_for_manual_review"] for r in results)
    return dict(scope="post_cutoff_native_batch_manual_review_only", cutoff_ms=plan["cutoff_ms"],
                pine_sha256=plan["pine_sha256"], scripts_sha256=script_hashes(),
                minimum_common_mode_bars=minimum_mode_bars(),
                expected=len(markets), submitted=len(supplied), eligible_for_manual_review=ready,
                ready_for_manual_review=ready == len(markets), release_eligible=False, results=results)




def digest_valid(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None


def score_valid(score):
    trade, signals = score["trade"], score["signals"]
    numbers = (trade["expectancy_r"], trade["pf"], trade["drawdown_r"],
               trade["mfe_r"], trade["mae_r"], signals["precision"], signals["recall"],
               signals["mean_latency_bars"])
    return (type(trade["trades"]) is int and trade["trades"] > 0
            and type(trade["invalid_entries"]) is int and trade["invalid_entries"] == 0
            and type(trade["orphan_exits"]) is int and trade["orphan_exits"] >= 0
            and type(trade["open_at_end"]) is bool
            and all(type(v) in (int, float) and math.isfinite(v) for v in numbers)
            and trade["pf"] >= 0 and trade["drawdown_r"] >= 0
            and all(0 <= signals[k] <= 1 for k in ("precision", "recall")))


def paired_folds_valid(paired):
    previous = paired["first_time"] - 1
    for fold in paired["folds"]:
        start, end = fold["start"], fold["end"]
        if not previous < start <= end <= paired["last_time"]:
            return False
        previous = end
    return len(paired["folds"]) == gate.FOLDS


def mode_folds_valid(advisory):
    folds = advisory["folds"]
    previous_end = -1
    for fold in folds:
        train, validation, oos = (fold[k] for k in ("train", "validation", "oos"))
        if (any(not isinstance(x, list) or len(x) != 2 or any(type(v) is not int for v in x)
                for x in (train, validation, oos))
                or not 0 <= train[0] < train[1] == validation[0] < validation[1] == oos[0] < oos[1] <= advisory["bars"]
                or oos[0] < previous_end or fold.get("selected") not in MODES
                or fold.get("fallback") is not False):
            return False
        for metrics in (fold["oos_selected"], fold["oos_balanced"]):
            if any(type(metrics.get(k)) not in (int, float) or not math.isfinite(metrics[k])
                   or not 0 <= metrics[k] <= 1 for k in ("precision", "recall")):
                return False
        previous_end = oos[1]
    return len(folds) >= 3

def review_status(plan_path=PLAN, report_path=REPORT, approval_path=APPROVAL):
    """Validate a separately reviewed batch artifact. Absence always blocks release."""
    def blocked(reason):
        return dict(passed=False, reason=reason)

    if not report_path.is_file() or not approval_path.is_file():
        return blocked("missing_reviewed_native_batch")
    try:
        plan = json.loads(plan_path.read_text())
        if plan != all_review.registration(plan["cutoff_ms"]):
            return blocked("stale_plan")
        report = json.loads(report_path.read_text())
        approval = json.loads(approval_path.read_text())
        reviewed_at = datetime.fromisoformat(approval["reviewed_at"])
        if (reviewed_at.tzinfo is None or not approval.get("reviewer", "").strip()
                or not plan["cutoff_ms"] < reviewed_at.timestamp()*1000
                <= datetime.now(timezone.utc).timestamp()*1000):
            return blocked("invalid_review_identity_or_time")
        if (approval.get("reviewed") is not True or approval.get("report_sha256") != sha(report_path)
                or approval.get("plan_sha256") != sha(plan_path)):
            return blocked("missing_or_mismatched_approval")
        if (report.get("scope") != "post_cutoff_native_batch_manual_review_only"
                or report.get("plan_sha256") != sha(plan_path)
                or report.get("pine_sha256") != plan["pine_sha256"]
                or report.get("scripts_sha256") != script_hashes()
                or report.get("cutoff_ms") != plan["cutoff_ms"]
                or report.get("ready_for_manual_review") is not True
                or report.get("release_eligible") is not False
                or report.get("expected") != len(plan["markets"])
                or report.get("submitted") != len(plan["markets"])
                or report.get("eligible_for_manual_review") != len(plan["markets"])
                or not digest_valid(report.get("manifest_sha256"))):
            return blocked("invalid_batch_scope_or_provenance")
        rows = report["results"]
        expected = {(m["symbol"], m["timeframe"]) for m in plan["markets"]}
        if len(rows) != len(expected) or {(r["symbol"], r["timeframe"]) for r in rows} != expected:
            return blocked("incomplete_batch_coverage")
        mode_digests = {m: modes.generate(m)[1] for m in MODES}
        for row in rows:
            paired, advisory = row["paired"], row["modes"]
            if (row.get("eligible_for_manual_review") is not True or row.get("blocked_by")
                    or paired.get("eligible_for_review") is not True or paired.get("blocked_by")
                    or (paired.get("symbol"), paired.get("timeframe")) != (row["symbol"], row["timeframe"])
                    or paired.get("first_time", 0) <= plan["cutoff_ms"]
                    or paired.get("last_time", 0) < paired.get("first_time", 0)
                    or paired.get("last_time", 0) > reviewed_at.timestamp()*1000
                    or not paired.get("capture_sha256")
                    or any(set(pair) != {"sec", "for"} or not all(digest_valid(v) for v in pair.values())
                           for pair in paired["capture_sha256"])
                    or not paired_folds_valid(paired)
                    or not all(score_valid(paired[k]) for k in ("sec", "for"))
                    or not all(score_valid(f[k]) for f in paired["folds"] for k in ("sec", "for"))
                    or paired["for"]["trade"]["expectancy_r"] <= 0 or paired["for"]["trade"]["pf"] <= 1
                    or gate.decision(paired["sec"], paired["for"], paired["folds"])
                    or not advisory or advisory.get("cutoff_ms") != plan["cutoff_ms"]
                    or advisory.get("source_sha256") != plan["pine_sha256"]["for"]
                    or advisory.get("first_time", 0) <= plan["cutoff_ms"]
                    or advisory.get("last_time", 0) < advisory.get("first_time", 0)
                    or advisory.get("last_time", 0) > reviewed_at.timestamp()*1000
                    or (advisory.get("symbol"), advisory.get("timeframe")) != (row["symbol"], row["timeframe"])
                    or set(advisory.get("receipts", {})) != set(MODES)
                    or not mode_folds_valid(advisory)
                    or any(not digest_valid(r.get("capture_sha256"))
                           or r.get("probe_prefix_sha256") != mode_digests[m]
                           for m, r in advisory["receipts"].items())):
                return blocked("invalid_context_evidence")
        return dict(passed=True, reason="reviewed_native_batch", contexts=len(rows))
    except (ValueError, KeyError, OSError, TypeError, OverflowError):
        return blocked("invalid_review_artifact")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--plan", type=Path, default=PLAN)
    p.add_argument("--manifest", type=Path, help="JSON list of chart contexts and local log paths")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--require-complete", action="store_true")
    args = p.parse_args()
    plan = json.loads(args.plan.read_text())
    items = json.loads(args.manifest.read_text()) if args.manifest else []
    result = build(plan, items)
    result["plan_sha256"] = sha(args.plan)
    if args.manifest:
        result["manifest_sha256"] = hashlib.sha256(args.manifest.read_bytes()).hexdigest()
    with args.out.open("x") as f:
        f.write(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print(f"Manual review eligible {result['eligible_for_manual_review']}/{result['expected']}; release disabled")
    if args.require_complete and not result["ready_for_manual_review"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

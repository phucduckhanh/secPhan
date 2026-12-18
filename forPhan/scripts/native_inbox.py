#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Discover locally exported TradingView logs for the registered native batch."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

import native_mode_verified as modes
import native_review_batch as batch
from native_settings_fast_probe import verify
from tv_audit_capture import MODES, read_capture, sha

ROLES = ("sec", "for", *MODES)


def role_of(text):
    receipts = re.findall(r"FPAMSET1\|([^|\s]+)\|", text)
    if receipts:
        if len(receipts) != 1 or receipts[0] not in MODES:
            raise ValueError("invalid_mode_receipt")
        return receipts[0]
    tags = re.findall(r"FPSET[12]\|([^|\s]+)\|", text)
    if len(tags) != 1 or tags[0] not in ("sec", "for"):
        raise ValueError("missing_or_ambiguous_settings_receipt")
    return tags[0]


def latest(candidates):
    """Select the most recent capture only when its content is unambiguous."""
    if not candidates:
        return None, "missing"
    last = max(c["last_time"] for c in candidates)
    newest = {c["sha256"]: c for c in candidates if c["last_time"] == last}
    if len(newest) != 1:
        return None, "ambiguous_latest"
    return next(iter(newest.values())), None


def inspect_file(path):
    text = path.read_text(errors="replace")
    role = role_of(text)
    if role in MODES:
        rows = modes.capture(path, role)[0]
    else:
        verify(path, role)
        rows = read_capture(path, role)
    return role, (rows[0]["symbol"], rows[0]["tf"]), rows[-1]["time"], sha(path)


def discover(directory, plan):
    markets = {(m["symbol"], m["timeframe"]): m for m in plan["markets"]}
    candidates = {key: {role: [] for role in ROLES} for key in markets}
    rejected = Counter()
    for path in sorted(directory.iterdir()):
        if not path.is_file() or path.suffix.lower() not in (".csv", ".log", ".txt"):
            continue
        try:
            role, key, last, digest = inspect_file(path)
            if key not in markets:
                rejected["unregistered_context"] += 1
                continue
            if last <= plan["cutoff_ms"]:
                rejected["no_post_cutoff_bars"] += 1
                continue
            candidates[key][role].append(dict(path=str(path.resolve()), last_time=last, sha256=digest))
        except (ValueError, KeyError, OSError, TypeError):
            rejected["invalid_or_stale_capture"] += 1
    results, manifest = [], []
    for key, market in markets.items():
        selected, reasons = {}, []
        for role in ROLES:
            entry, error = latest(candidates[key][role])
            if error:
                reasons.append(role + "_" + error)
            else:
                selected[role] = entry["path"]
        if not reasons:
            try:
                batch.aligned_mode_times([(Path(selected["sec"]), Path(selected["for"]))],
                                         {m: Path(selected[m]) for m in MODES}, market, plan["cutoff_ms"])
            except (ValueError, KeyError, OSError, TypeError) as exc:
                reasons.append(str(exc) if str(exc) in {
                    "insufficient_common_post_cutoff_bars", "internal_gap_in_common_window",
                    "mode_confirmed_stream_mismatch"
                } else "captures_do_not_align")
        results.append(dict(symbol=key[0], timeframe=key[1], blocked_by=reasons))
        if not reasons:
            manifest.append(dict(symbol=key[0], timeframe=key[1],
                pairs=[{tag: selected[tag] for tag in ("sec", "for")}],
                modes={m: selected[m] for m in MODES}))
    return dict(scope="local_native_log_inventory", expected=len(markets),
                manifest_contexts=len(manifest), rejected_files=sum(rejected.values()),
                rejection_reasons=dict(rejected), results=results), manifest


def write_new(path, value):
    with path.open("x") as f:
        f.write(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--inbox", type=Path, required=True)
    p.add_argument("--plan", type=Path, default=batch.PLAN)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--manifest-out", type=Path, required=True)
    args = p.parse_args()
    plan = json.loads(args.plan.read_text())
    if plan != batch.all_review.registration(plan["cutoff_ms"]):
        p.error("Registration changed")
    if args.out.exists() or args.manifest_out.exists() or args.out.resolve() == args.manifest_out.resolve():
        p.error("Output paths must be distinct and new")
    report, manifest = discover(args.inbox, plan)
    write_new(args.out, report)
    write_new(args.manifest_out, manifest)
    print(f"Aligned contexts {len(manifest)}/{report['expected']}; scoring still required")


if __name__ == "__main__":
    main()

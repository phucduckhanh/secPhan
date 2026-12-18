#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Build research-only paired reports from downloaded TradingView Pine logs."""
import argparse
import hashlib
import json
import math
from pathlib import Path

from tv_audit_capture import analyze, read_capture, sha
from native_settings_probe import verify


def archive(path, tag, directory, digest):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError("Capture changed during analysis")
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / f"{tag}-{digest}.csv"
    try:
        with target.open("xb") as f:
            f.write(data)
    except FileExistsError:
        if sha(target) != digest:
            raise ValueError("Archive hash mismatch")
    return target


def build_pair(item, cost):
    paths = {tag: Path(item[tag]) for tag in ("sec", "for")}
    digests = {tag: sha(path) for tag, path in paths.items()}
    rows = {tag: read_capture(path, tag) for tag, path in paths.items()}
    for data in rows.values():
        if any(r["symbol"] != item["symbol"] or r["tf"] != item["timeframe"] for r in data):
            raise ValueError("Unexpected feed, symbol or timeframe")
    # Require the full captures to align. Never silently discard mismatched bars.
    report = analyze(rows["sec"], rows["for"], cost)
    if any(sha(paths[tag]) != digests[tag] for tag in paths):
        raise ValueError("Capture changed during analysis")
    has_receipt = {tag: "FPSET1|" in path.read_text(errors="replace") for tag, path in paths.items()}
    if any(has_receipt.values()) and not all(has_receipt.values()):
        raise ValueError("Both settings receipts are required")
    receipts = {tag: verify(path, tag) for tag, path in paths.items()} if all(has_receipt.values()) else None
    report.update(capture_sha256=digests, settings_receipt_verified=bool(receipts),
                  settings_receipts=receipts, promotion=False)
    if not receipts:
        report["limitations"].append("Temporary probe used without changing inputs; no machine-checked settings receipt")
    return report, paths


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--manifest", type=Path, required=True,
                   help="JSON list of symbol, timeframe, sec and for file paths")
    p.add_argument("--out-dir", type=Path, required=True)
    p.add_argument("--archive-dir", type=Path, required=True)
    p.add_argument("--date", required=True, help="YYYYMMDD report label")
    p.add_argument("--cost-bps", type=float, default=10)
    args = p.parse_args()
    import re
    if not re.fullmatch(r"\d{8}", args.date) or not math.isfinite(args.cost_bps) or args.cost_bps < 0:
        p.error("Invalid date or cost")
    items = json.loads(args.manifest.read_text())
    if not isinstance(items, list) or not items:
        p.error("Nonempty manifest required")
    seen, pending = set(), []
    for item in items:
        symbol, tf = item["symbol"], item["timeframe"]
        if not re.fullmatch(r"[A-Z0-9_]+:[A-Z0-9]+", symbol) or tf not in ("45", "60", "240", "1D"):
            p.error("Invalid chart identity")
        if (symbol, tf) in seen:
            p.error("Duplicate chart identity")
        seen.add((symbol, tf))
        name = f"tv-pine-expanded-{symbol.replace(':', '-').lower()}-{tf.lower()}-{args.date}.json"
        out = args.out_dir / name
        if out.exists():
            p.error("Refusing to overwrite " + name)
        report, paths = build_pair(item, args.cost_bps)
        pending.append((out, report, paths))
    args.out_dir.mkdir(parents=True, exist_ok=True)
    for out, report, paths in pending:
        for tag, path in paths.items():
            archive(path, tag, args.archive_dir, report["capture_sha256"][tag])
        out.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print(f"Created {len(pending)} research reports")


if __name__ == "__main__":
    main()

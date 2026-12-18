#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Verify settings receipts against the overlapping bars of archived research pairs."""
import argparse
import json
from pathlib import Path

from native_settings_fast_probe import verify
from tv_audit_capture import SOURCES, align, read_capture, sha

ROOT = Path(__file__).resolve().parents[2]
SHARED = ROOT / "nghien-cuu-chung"


def review(report_path, paths, archive_dir):
    report = json.loads(report_path.read_text())
    if report.get("source_sha256") != {tag: sha(path) for tag, path in SOURCES.items()}:
        raise ValueError("Stale reference source")
    receipts = {tag: verify(paths[tag], tag) for tag in ("sec", "for")}
    current = {tag: read_capture(paths[tag], tag) for tag in ("sec", "for")}
    align(current["sec"], current["for"])
    identity = report["symbol"], report["timeframe"]
    if (current["sec"][0]["symbol"], current["sec"][0]["tf"]) != identity:
        raise ValueError("Wrong chart identity")
    counts = []
    for tag in ("sec", "for"):
        digest = report["capture_sha256"][tag]
        old_path = archive_dir / f"{tag}-{digest}.csv"
        if sha(old_path) != digest:
            raise ValueError("Archived capture hash mismatch")
        old = {r["time"]: r for r in read_capture(old_path, tag)}
        shared = [r for r in current[tag] if r["time"] in old]
        if len(shared) < 250:
            raise ValueError("Insufficient overlap with reference")
        for row in shared:
            if row != old[row["time"]]:
                raise ValueError(f"Historical OHLC or event mismatch: {identity} {tag} {row['time']}")
        counts.append(dict(bars=len(shared), first_time=shared[0]["time"], last_time=shared[-1]["time"]))
    if counts[0] != counts[1]:
        raise ValueError("Different overlap windows")
    return dict(symbol=identity[0], timeframe=identity[1], reference_report=report_path.name,
                reference_sha256=sha(report_path), overlap=counts[0], receipts=receipts,
                capture_window=dict(bars=len(current["sec"]), first_time=current["sec"][0]["time"],
                                    last_time=current["sec"][-1]["time"]),
                capture_sha256={tag: sha(paths[tag]) for tag in paths})


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--manifest", type=Path, required=True)
    p.add_argument("--archive-dir", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    results = []
    seen = set()
    index = json.loads((SHARED / "index.json").read_text())
    registered = {r["file"]: r["sha256"] for r in index["reports"]}
    for item in json.loads(args.manifest.read_text()):
        name = item["reference"]
        if Path(name).name != name:
            raise ValueError("Reference must be a report filename")
        path = SHARED / "doi-chieu" / name
        if registered.get(name) != sha(path):
            raise ValueError("Unregistered reference")
        result = review(path, {tag: Path(item[tag]) for tag in ("sec", "for")}, args.archive_dir)
        key = result["symbol"], result["timeframe"]
        if key in seen:
            raise ValueError("Duplicate chart")
        seen.add(key)
        results.append(result)
    if not results:
        raise ValueError("Empty manifest")
    output = dict(scope="historical_settings_receipt_overlap_only", results=results,
                  source_sha256={tag: sha(path) for tag, path in SOURCES.items()},
                  promotion=False,
                  limitations=["Receipts apply only to overlapping bars, not the entire reference window",
                               "Historical data was inspected; no fresh OOS evidence",
                               "Raw logs remain local and are identified by SHA-256"])
    with args.out.open("x") as f:
        f.write(json.dumps(output, ensure_ascii=False, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()

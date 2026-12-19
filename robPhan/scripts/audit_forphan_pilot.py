#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Compare the offline Supertrend mirror to a verified forPhan pilot capture."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "robPhan/nghien-cuu"), str(ROOT / "forPhan/scripts")]
from reference import directions
from tv_audit_capture import read_capture, sha, SOURCES
from native_settings_fast_probe import verify


def audit(path):
    receipt = verify(path, "for")
    rows = read_capture(path, "for")
    if any((r["symbol"], r["tf"]) != ("BINANCE:BTCUSDT", "45") for r in rows):
        raise ValueError("This pilot only covers BINANCE:BTCUSDT 45m")
    bars = [(r["time"], r["o"], r["h"], r["l"], r["c"]) for r in rows]
    states = directions(bars, 10, 2.5)
    flips, entries, matches = set(), set(), set()
    for i in range(200, len(rows)):
        if states[i] and states[i-1] and states[i][0] != states[i-1][0]:
            flips.add((rows[i]["time"], states[i][0]))
        code = rows[i]["code"]
        if code & 3:
            entries.add((rows[i]["time"], 1 if code & 1 else -1))
    matches = flips & entries
    return dict(scope="offline_mirror_historical_pilot", symbol="BINANCE:BTCUSDT", timeframe="45",
                source_sha256=sha(SOURCES["for"]), ea_sha256=sha(ROOT/"robPhan/mt5/robPhan.mq5"),
                reference_sha256=sha(ROOT/"robPhan/nghien-cuu/reference.py"),
                script_sha256=sha(Path(__file__)), capture_receipt=receipt,
                warmup=200, bars_scored=len(rows)-200, profile=[10, 2.5],
                raw_flips=len(flips), pine_entries=len(entries), matched=len(matches),
                raw_only=len(flips-entries), pine_only=len(entries-flips),
                limits=["Raw flips differ from position-aware Pine entries",
                        "Python mirror only; no MQL execution or Exness feed verification",
                        "Historical capture is not untouched out-of-sample evidence"])


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("capture", type=Path)
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()
    result = audit(a.capture)
    with a.out.open("x") as f:
        f.write(json.dumps(result, ensure_ascii=False, indent=2) + "\n")

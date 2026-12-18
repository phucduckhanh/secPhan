#!/usr/bin/env python3
"""Compare independent Binance archives and 15m/45m files with the EA reference."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "robPhan/nghien-cuu"), str(ROOT / "forPhan/scripts")]
from reference import bars45, directions
from priority_coverage import MANIFEST, ARCHIVES, read_symbol, aggregate

PRICE_KEYS = ("open", "high", "low", "close")
OFFSETS = (0, 120, 180, -300)
PROFILES = {"BTCUSDT": (10, 2.5), "ETHUSDT": (14, 2.0)}
TOLERANCE = 1e-8


def sha(path):
    data = path.read_bytes()
    # CSV files are tracked with Git's text eol=lf attribute.
    if path.suffix.lower() == ".csv":
        data = data.replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def read_prices(path):
    result = {}
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            t = int(row["time"])
            values = tuple(float(row[k]) for k in PRICE_KEYS)
            o, h, l, c = values
            if (t in result or not all(math.isfinite(v) for v in values)
                    or not 0 < l <= min(o, c) <= max(o, c) <= h):
                raise ValueError("Invalid OHLC in " + path.name)
            result[t] = values
    return result


def equal(a, b):
    return all(abs(x-y) <= TOLERANCE for x, y in zip(a, b))


def compare_prices(a, b):
    common = sorted(a.keys() & b.keys())
    mismatches = sum(not equal(a[t], b[t]) for t in common)
    return dict(overlap=len(common), mismatches=mismatches,
                first_ms=common[0] if common else None, last_ms=common[-1] if common else None)


def audit(symbol, manifest):
    folder = ROOT / "du-lieu/binance"
    path15 = folder / f"{symbol}_45m_source_15m.csv"
    path45 = folder / f"{symbol}_45m.csv"
    metadata = folder / f"{symbol}_45m.json"
    meta = json.loads(metadata.read_text())
    if (meta.get("feed") != "BINANCE_SPOT" or meta.get("symbol") != symbol
            or meta.get("source_interval") != "15m" or meta.get("lookahead") is not False):
        raise ValueError("Unexpected source metadata")
    raw = read_symbol(symbol, manifest, ARCHIVES)
    native15, native45 = read_prices(path15), read_prices(path45)
    from1m = {b[0]: tuple(b[1:5]) for b in aggregate(raw, 15)}
    from1m45 = {b[0]: tuple(b[1:5]) for b in aggregate(raw, 45)}
    comparison15 = compare_prices(from1m, native15)
    comparison45 = compare_prices(from1m45, native45)
    common15 = sorted(from1m.keys() & native15.keys())
    profile = PROFILES[symbol]
    offsets = []
    for offset in OFFSETS:
        # Represent the same source timestamps in a fixed server time zone.
        source = [(t // 1000 + offset*60, *native15[t]) for t in common15]
        grouped = bars45(source, offset)
        derived = {(b[0]-offset*60)*1000: tuple(b[1:]) for b in grouped}
        overlap = sorted(derived.keys() & native45.keys())
        comparison = compare_prices(derived, native45)
        a = [(t, *derived[t]) for t in overlap]
        b = [(t, *native45[t]) for t in overlap]
        da, db = directions(a, *profile), directions(b, *profile)
        checked = [(x, y) for x, y in zip(da[200:], db[200:]) if x and y]
        direction_diff = sum(x[0] != y[0] for x, y in checked)
        line_diff = sum(abs(x[1]-y[1]) > TOLERANCE for x, y in checked)
        offsets.append(dict(server_offset_minutes=offset, bars=comparison,
                            supertrend_checked=len(checked), direction_mismatches=direction_diff,
                            line_mismatches=line_diff))
    return dict(symbol=symbol, source_sha256={p.name: sha(p) for p in (path15, path45, metadata)},
                archive_sha256=[r["sha256"] for r in manifest["archives"] if r["symbol"] == symbol],
                one_minute_vs_fifteen=comparison15, one_minute_vs_forty_five=comparison45,
                profile=list(profile), server_offsets=offsets)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    manifest = json.loads(MANIFEST.read_text())
    report = dict(scope="offline_reference_aggregation_only", tolerance=TOLERANCE,
                  csv_hash_encoding="Git LF normalized",
                  manifest_sha256=sha(MANIFEST),
                  reference_sha256=sha(ROOT / "robPhan/nghien-cuu/reference.py"),
                  mql_sha256=sha(ROOT / "robPhan/mt5/robPhan.mq5"),
                  limitations=["Independent Binance Spot downloads cover the same provider only",
                               "Server offsets are fixed timestamp translations",
                               "Python reference is exercised; MQL runtime and broker sessions remain unverified",
                               "OHLC and Supertrend are compared; volume and execution costs are excluded"],
                  results=[audit(s, manifest) for s in PROFILES])
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print("Saved aggregation comparison for", len(report["results"]), "symbols")


if __name__ == "__main__":
    main()

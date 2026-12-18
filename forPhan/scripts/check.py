"""Check source and dataset provenance. Never publish from this command."""
import argparse
import csv
from datetime import datetime
import hashlib
import json
import math
import re
from pathlib import Path
import sys

from download_binance_ohlc import aggregate_45m, validate

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "nghien-cuu"))
from forphan_release_gate import release_status
from forphan_promotion import promotion_status
from native_review_batch import review_status

PINE = ROOT / "tradingview/forPhan.pine"
BASE = ROOT.parent / "secPhan/tradingview/secPhan.pine"
DATA = ROOT.parent / "du-lieu/binance"
PROOF = ROOT / "kiem-thu"
VERSION = "1.0.1"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    with path.open(newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        row["time"] = int(row["time"])
        if not math.isfinite(float(row["volume"])) or float(row["volume"]) < 0:
            raise ValueError("invalid volume")
    return rows


def audit(symbol):
    stem = DATA / (symbol + "_45m")
    meta = json.loads(stem.with_suffix(".json").read_text())
    raw = read(DATA / (stem.name + "_source_15m.csv"))
    bars = read(stem.with_suffix(".csv"))
    validate(raw, 900000)
    validate(bars, 2700000)
    cutoff = datetime.fromisoformat(meta["downloaded_at"]).timestamp() * 1000
    closed = [r for r in raw if r["time"] + 900000 <= cutoff]
    if (meta["feed"] != "BINANCE_SPOT" or meta["symbol"] != symbol
            or meta["lookahead"] is not False or meta["source_interval"] != "15m"
            or meta["timeframe"] != "45m" or len(bars) < 300
            or len(raw) != meta["raw_rows"] or len(bars) != meta["bars"]
            or raw[0]["time"] != meta["start"] or raw[-1]["time"] != meta["end"]
            or bars != aggregate_45m(closed)):
        raise ValueError(f"{symbol}: inconsistent source or incomplete bars")
    return dict(symbol=symbol, closed_15m=len(closed), derived_45m=len(bars),
                start=bars[0]["time"], end=bars[-1]["time"], sha256=sha(stem.with_suffix(".csv")))


def report():
    data = [audit(s) for s in ("BTCUSDT", "ETHUSDT")]
    native = json.loads((PROOF / f"native-{VERSION}.json").read_text())
    identity = f"forPhan v{VERSION}"
    if f'indicator("{identity}"' not in PINE.read_text():
        raise ValueError("indicator version mismatch")
    matched = (native.get("indicator") == identity and native.get("status") == "passed"
               and native.get("pine_sha256") == sha(PINE))
    # Coverage is restricted to these two feeds. Require independently reviewed
    # receipts tied to both sources and the exact input bars.
    scope = dict(candidate=sha(PINE), baseline=sha(BASE), datasets=data)
    receipts = dict(native_compile=matched, raw_ohlc=bool(data))
    promotion = None
    for kind in ("comparison", "walk_forward"):
        path = PROOF / (kind + ".json")
        proof = json.loads(path.read_text()) if path.exists() else {}
        receipts[kind] = (proof.get("scope") == scope and proof.get("kind") == kind
                          and proof.get("source") == "PINE" and proof.get("passed") is True
                          and proof.get("reviewed") is True and proof.get("proxy") is False
                          and all(valid_result(proof, d["symbol"], kind) for d in data))
        if kind == "walk_forward":
            match = re.search(r'forphanMode\s*=\s*input\.string\("([^"]+)"', PINE.read_text())
            default_mode = match.group(1) if match else None
            promotion = promotion_status(proof, [d["symbol"] for d in data], default_mode)
            receipts[kind] = receipts[kind] and promotion["eligible"]
    # The older two-symbol receipts cannot establish the agreed 96-context scope.
    batch = review_status()
    for kind in ("comparison", "walk_forward"):
        receipts[kind] = receipts[kind] and batch["passed"]
    return dict(scope=scope, promotion=promotion, native_batch_review=batch, **release_status(receipts))


def valid_result(proof, symbol, kind):
    results = proof.get("results", {}).get(symbol, {})
    for mode in ("Bắt nhịp mạnh", "Cân bằng", "Bảo toàn"):
        row = results.get(mode, {})
        if kind == "walk_forward":
            if not row.get("folds") or row.get("untouched_oos") is not True:
                return False
        for engine in ("secPhan", "forPhan"):
            metrics = row.get(engine, {})
            for key in ("trades", "expectancy_r", "pf", "drawdown_r", "precision",
                        "recall", "missed", "latency_bars", "mfe_r", "mae_r"):
                v = metrics.get(key)
                if type(v) not in (int, float) or not math.isfinite(v):
                    return False
            if metrics["trades"] <= 0 or not all(0 <= metrics[k] <= 1 for k in ("precision", "recall")):
                return False
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--require-release", action="store_true")
    args = parser.parse_args()
    result = report()
    print(json.dumps(result, indent=2))
    if args.require_release and not result["ready"]:
        raise SystemExit(1)

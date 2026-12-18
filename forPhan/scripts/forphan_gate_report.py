#!/usr/bin/env python3
"""Fail-closed release-gate report for forPhan v1.0.0."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ("native_compile", "raw_ohlc", "comparison", "walk_forward")


def native_receipt() -> bool:
    path = ROOT / "kiem-thu/chi-bao/native-forphan-1.0.0.json"
    if not path.exists():
        return False
    data = json.loads(path.read_text())
    return data.get("indicator") == "forPhan v1.0.0" and data.get("status") == "rendered_on_chart"


def raw_ohlc_receipt() -> bool:
    data_dir = ROOT.parent / "du-lieu" / "binance"
    files = list(data_dir.rglob("*_45m.csv")) if data_dir.exists() else []
    for csv_path in files:
        meta_path = csv_path.with_suffix(".json")
        if not meta_path.exists():
            continue
        meta = json.loads(meta_path.read_text())
        if meta.get("lookahead") is False and meta.get("raw_rows", 0) >= 250 and meta.get("bars", 0) >= 50:
            return True
    return False


def artifact_receipt(kind: str) -> bool:
    """A receipt counts only when measured and its verdict is not a failure (fail-closed)."""
    markers = {"comparison": "comparison", "walk_forward": "walk-forward"}
    for path in (ROOT / "kiem-thu").rglob(f"*{markers[kind]}*.json"):
        data = json.loads(path.read_text())
        verdict = str(data.get("verdict", {}).get("ket_luan", ""))
        if data.get("status") == "MEASURED" and verdict and not verdict.startswith("KHÔNG ĐẠT"):
            return True
    return False


def verdicts() -> dict[str, object]:
    found = {}
    for path in sorted((ROOT / "kiem-thu").rglob("*.json")):
        if "comparison" in path.name or "walk-forward" in path.name:
            data = json.loads(path.read_text())
            found[path.name] = data.get("verdict", {}).get("ket_luan", "chưa có kết luận")
    return found


def report() -> dict[str, object]:
    status = {
        "native_compile": native_receipt(),
        "raw_ohlc": raw_ohlc_receipt(),
        "comparison": artifact_receipt("comparison"),
        "walk_forward": artifact_receipt("walk_forward"),
    }
    return {**status, "ready": all(status.values()),
            "blocked_by": [key for key in REQUIRED if not status[key]],
            "ket_luan_bien_nhan": verdicts(),
            "ghi_chu": "biên nhận có kết luận KHÔNG ĐẠT không được tính; ready chỉ nghĩa là đủ biên nhận đạt"}


if __name__ == "__main__":
    print(json.dumps(report(), indent=2, ensure_ascii=False))

#!/usr/bin/env python3
"""Verify the integrity of shared comparison reports."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPORTS = ROOT / "doi-chieu"


def main():
    index = json.loads((ROOT / "index.json").read_text())
    entries = index["reports"]
    names = [e["file"] for e in entries]
    if len(names) != len(set(names)) or set(names) != {p.name for p in REPORTS.glob("*.json")}:
        raise ValueError("Danh mục thiếu hoặc trùng báo cáo")
    for e in entries:
        name = e["file"]
        if Path(name).name != name:
            raise ValueError("Đường dẫn báo cáo không hợp lệ")
        path = REPORTS / name
        if hashlib.sha256(path.read_bytes()).hexdigest() != e["sha256"]:
            raise ValueError(f"Mã băm không khớp {name}")
        json.loads(path.read_text())
        if not e["feed"] or not e["timeframe"] or not e["scope"]:
            raise ValueError(f"Thiếu phạm vi {name}")
    print(f"Đã kiểm tra {len(entries)} báo cáo chung")


if __name__ == "__main__":
    main()

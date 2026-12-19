#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Package the compiled demo EA only when it matches its native receipt."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[2]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--ex5", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    receipt = json.loads((ROOT/"robPhan/kiem-thu/native-1.0.3.json").read_text())
    source = (ROOT/"robPhan/mt5/robPhan.mq5").read_bytes()
    binary = args.ex5.read_bytes()
    if (sha(source) != receipt["source_sha256"] or sha(binary) != receipt["ex5_sha256"]
            or receipt["errors"] or receipt["warnings"]):
        raise ValueError("Source or compiled binary does not match the native receipt")
    files = {
        "MQL5/Experts/robPhan/robPhan-1.0.3.mq5": source,
        "MQL5/Experts/robPhan/robPhan-1.0.3.ex5": binary,
        "MQL5/Presets/robPhan-1000-demo.set": (ROOT/"robPhan/mt5/presets/robPhan-1000-demo.set").read_bytes(),
        "MQL5/Presets/robPhan-four-demo.set": (ROOT/"robPhan/mt5/presets/robPhan-four-demo.set").read_bytes(),
        "HUONG-DAN-MT5.md": (ROOT/"robPhan/HUONG-DAN-MT5.md").read_bytes(),
        "DOI-CHIEU-TV-20261219.md": (ROOT/"robPhan/DOI-CHIEU-TV-20261219.md").read_bytes(),
        "reports/robphan-tv-frames-20261219.json": (ROOT/"nghien-cuu-chung/doi-chieu/robphan-tv-frames-20261219.json").read_bytes(),
        "NGHIEN-CUU-M15.md": (ROOT/"robPhan/NGHIEN-CUU-M15.md").read_bytes(),
        "reports/robphan-m15-delay-20261219.json": (ROOT/"nghien-cuu-chung/doi-chieu/robphan-m15-delay-20261219.json").read_bytes(),
        "reports/robphan-m15-12-proxy-20261219.json": (ROOT/"nghien-cuu-chung/doi-chieu/robphan-m15-12-proxy-20261219.json").read_bytes(),
        "native-1.0.3.json": (ROOT/"robPhan/kiem-thu/native-1.0.3.json").read_bytes(),
    }
    files["SHA256SUMS.txt"] = "".join(f"{sha(data)}  {name}\n" for name, data in files.items()).encode()
    with zipfile.ZipFile(args.out, "x", zipfile.ZIP_DEFLATED) as z:
        for name, data in files.items():
            z.writestr(name, data)
    print(sha(args.out.read_bytes()), args.out.name)


if __name__ == "__main__":
    main()

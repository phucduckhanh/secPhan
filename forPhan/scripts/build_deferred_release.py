#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Package the specifically authorized release with research gates still open."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

from check import report

ROOT = Path(__file__).resolve().parents[1]
WAIVER = ROOT / "kiem-thu/release-waiver-1.0.1.json"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    waiver = json.loads(WAIVER.read_text())
    source = ROOT / "tradingview/forPhan.pine"
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    gate = report()
    if (waiver["version"] != "1.0.1" or waiver["decision"] != "user_requested_deferral"
            or waiver["pine_sha256"] != digest
            or set(waiver["deferred_gates"]) != {"comparison", "walk_forward"}
            or set(gate["blocked_by"]) != set(waiver["deferred_gates"])
            or not gate["native_compile"] or not gate["raw_ohlc"]):
        raise SystemExit("Release deferral does not match the current source or gates")
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, str(ROOT / "scripts/build.py"), "--output", tmp], check=True)
        folder = Path(tmp)
        manifest = json.loads((folder / "forPhan-1.0.1-manifest.json").read_text())
        manifest["distribution_status"] = "released_with_deferred_research"
        manifest["release_waiver"] = waiver
        manifest["sha256"][str(WAIVER.relative_to(ROOT))] = hashlib.sha256(WAIVER.read_bytes()).hexdigest()
        args.output.mkdir(parents=True, exist_ok=True)
        manifest_text = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
        (args.output / "forPhan-1.0.1-manifest.json").write_text(manifest_text)
        (args.output / "forPhan-1.0.1-TradingView.txt").write_bytes(source.read_bytes())
        with zipfile.ZipFile(folder / "forPhan-1.0.1-TradingView.zip") as original:
            with zipfile.ZipFile(args.output / "forPhan-1.0.1-TradingView.zip", "w", zipfile.ZIP_DEFLATED) as bundle:
                for name in original.namelist():
                    bundle.writestr(name, original.read(name))
                bundle.writestr("forPhan-1.0.1/kiem-thu/" + WAIVER.name, WAIVER.read_bytes())
                bundle.writestr("forPhan-1.0.1/manifest.json", manifest_text)


if __name__ == "__main__":
    main()

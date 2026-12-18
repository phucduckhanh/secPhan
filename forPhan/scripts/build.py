#!/usr/bin/env python3
"""Validate forPhan and package its Pine source; this is NOT a Pine compiler."""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from forphan_gate_report import report  # noqa: E402


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", type=Path, default=ROOT / "out")
    args = ap.parse_args()
    source = ROOT / "tradingview/forPhan.pine"
    pine = source.read_text()
    version = re.search(r'indicator\("forPhan v([0-9]+\.[0-9]+\.[0-9]+)"', pine).group(1)
    checks = [
        ("tradingview/forPhan.pine", "forPhan ver " + version),
        ("README.md", "forPhan v" + version),
        ("docs/LICH-SU.md", "## " + version + " —"),
        ("docs/LOGIC.md", "Phiên bản: v" + version),
    ]
    for file, needle in checks:
        if needle not in (ROOT / file).read_text():
            raise SystemExit("Version mismatch: " + file)
    if "Học từ:" not in (ROOT / "docs/LICH-SU.md").read_text().split("## " + version + " —", 1)[1].split("\n## ", 1)[0]:
        raise SystemExit("Thiếu dòng «Học từ» cho bản " + version + " trong docs/LICH-SU.md")
    subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "kiem-thu/chi-bao", "-v"], cwd=ROOT, check=True)
    gate = report()
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=True)
    stem = "forPhan-" + version
    files = [source, ROOT / "README.md", ROOT / "docs/LOGIC.md", ROOT / "docs/LICH-SU.md"]
    files += sorted((ROOT / "kiem-thu/chi-bao").glob("native-forphan-*.json"))
    manifest = {
        "version": version,
        "kind": "Pine v6 source bundle; compile in TradingView",
        "python_tests": "passed",
        "release_gate": gate,
        "sha256": {str(p.relative_to(ROOT)): sha(p) for p in files},
    }
    (out / (stem + "-manifest.json")).write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    (out / (stem + "-TradingView.txt")).write_text(pine)
    with zipfile.ZipFile(out / (stem + "-TradingView.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        for p in files:
            z.write(p, stem + "/" + str(p.relative_to(ROOT)))
    print(json.dumps({"version": version, "release_gate_ready": gate["ready"], "blocked_by": gate["blocked_by"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()

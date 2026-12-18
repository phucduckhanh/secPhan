#!/usr/bin/env python3
"""Publish the 12-symbol research matrix with evidence coverage, never live settings."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "forPhan/nghien-cuu"))
from forphan_research_catalog import matrix, FRAMES

SHARED = ROOT / "nghien-cuu-chung"
SOURCES = {"sec": ROOT / "secPhan/tradingview/secPhan.pine",
           "for": ROOT / "forPhan/tradingview/forPhan.pine"}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build():
    hashes = {key: digest(path) for key, path in SOURCES.items()}
    evidence = {}
    for p in sorted((SHARED / "doi-chieu").glob("tv-pine-*.json")):
        r = json.loads(p.read_text())
        if "comparison" not in r or r.get("source_sha256") != hashes:
            continue
        key = (r["symbol"], r["timeframe"])
        evidence[key] = p.name
    for p in sorted((SHARED / "doi-chieu").glob("forphan-native-*.json")):
        r = json.loads(p.read_text())
        if r.get("source_sha256") != hashes or not r.get("comparison", {}).get("full_after_warmup"):
            continue
        pair = r["comparison"]
        evidence[(pair["symbol"], pair["timeframe"])] = p.name
    proxy = {}
    proxy_file = SHARED / "doi-chieu/binance-chart-walk-forward-20261218.json"
    manifest = ROOT / "forPhan/nghien-cuu/ket-qua/priority-binance-manifest.json"
    if proxy_file.exists():
        data = json.loads(proxy_file.read_text())
        current = (data.get("manifest_sha256") == digest(manifest)
                   and all((ROOT / path).is_file() and digest(ROOT / path) == value
                           for path, value in data.get("source_sha256", {}).items()))
        if current:
            proxy = {(r["symbol"], r["frame"]): r["status"] for r in data["results"]}
    filter_wf = {}
    wf_file = SHARED / "doi-chieu/forphan-multimarket-filter-wf-20261218.json"
    wf_script = ROOT / "forPhan/scripts/multimarket_filter_walk_forward.py"
    if wf_file.exists():
        data = json.loads(wf_file.read_text())
        dependencies = data.get("dependency_sha256", {})
        current = (data.get("source_sha256") == hashes and wf_script.exists()
                   and data.get("script_sha256") == digest(wf_script)
                   and bool(dependencies) and all(
                       (wf_script.parent / name).is_file() and digest(wf_script.parent / name) == value
                       for name, value in dependencies.items()))
        if current:
            filter_wf = {(r["symbol"], r["timeframe"]): wf_file.name for r in data["results"]}
    native_lab = {}
    lab_file = SHARED / "doi-chieu/forphan-lab-native-btcusdt-45m-20261218.json"
    lab_source = ROOT / "forPhan/tradingview/thu-nghiem/forPhan-filter-lab.pine"
    if lab_file.exists() and lab_source.exists():
        data = json.loads(lab_file.read_text())
        modes = list(data.get("modes", {}).values())
        if (modes and all(m.get("lab_sha256") == digest(lab_source)
                          and m.get("feature_parity") and m.get("gate_mismatches") == 0
                          and m.get("counterfactual_comparison", {}).get("event_code_mismatches") == 0
                          and m.get("counterfactual_comparison", {}).get("event_value_mismatches") == 0
                          for m in modes)
                and data.get("identical_chart_bars_across_modes")):
            native_lab = {(m["symbol"], m["timeframe"]): lab_file.name for m in modes}
    rows = []
    for item in matrix():
        feed = item["feed"] + ":" + item["ticker"]
        tf = {"D": "1D", "W": "1W"}.get(item["frame"], item["frame"])
        report = evidence.get((feed, tf))
        proxy_status = proxy.get((item["ticker"], item["name"])) if item["feed"] == "BINANCE" else None
        rows.append(dict(feed=feed, timeframe=item["name"], frame=item["frame"],
                         atr_length=item["atr_length"], factor=item["factor"],
                         catalog_status=item["status"], direction=item["direction"],
                         native_pair_report=report, proxy_walk_forward_status=proxy_status,
                         filter_walk_forward_report=filter_wf.get((feed, tf)),
                         filter_native_report=native_lab.get((feed, tf)), oos_promoted=False))
    return dict(scope="research_candidates_not_trading_recommendations",
                catalog_sha256=digest(ROOT / "forPhan/nghien-cuu/forphan_research_catalog.py"),
                pine_sha256=hashes,
                limitations=["Candidate parameters come from the research catalog, not proven optimal",
                             "A native pair report confirms only the captured default signal stream",
                             "No complete symbol/timeframe walk-forward has been approved",
                             "Group hypotheses never transfer automatically to another feed"],
                rows=rows)


def markdown(report):
    lookup = {(r["feed"], r["frame"]): r for r in report["rows"]}
    feeds = list(dict.fromkeys(r["feed"] for r in report["rows"]))
    header = ["Nguồn"] + [v["name"] for v in FRAMES.values()]
    lines = ["# Ma trận tham số nghiên cứu", "",
             "Mỗi ô là ATR length / hệ số Supertrend khởi đầu. Dấu † chỉ có đối chiếu tín hiệu Pine trong mẫu. Dấu ‡ chỉ có walk-forward Supertrend mô phỏng trên Binance. Dấu § là walk-forward bộ lọc mô phỏng từ cặp Pine. Dấu ◇ là bộ lọc Lab chạy native. Các tham số khởi đầu chưa được phê duyệt ngoài mẫu.", "",
             "| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    for feed in feeds:
        cells = []
        for frame in FRAMES:
            row = lookup[(feed, frame)]
            value = f'{row["atr_length"]}/{row["factor"]:g}'
            if row["native_pair_report"]:
                value += " [†](doi-chieu/" + row["native_pair_report"] + ")"
            if row["proxy_walk_forward_status"]:
                value += " [‡](doi-chieu/binance-chart-walk-forward-20261218.json)"
            if row["filter_walk_forward_report"]:
                value += " [§](doi-chieu/" + row["filter_walk_forward_report"] + ")"
            if row["filter_native_report"]:
                value += " [◇](doi-chieu/" + row["filter_native_report"] + ")"
            cells.append(value)
        lines.append("| " + " | ".join([feed] + cells) + " |")
    lines += ["", "Nguồn tham số là [danh mục nghiên cứu](../forPhan/nghien-cuu/forphan_research_catalog.py). "
              "Kiểm tra từng nguồn, chi phí, validation và OOS trước khi chọn mặc định. "
              "[Dữ liệu máy đọc](ma-tran-nghien-cuu.json) giữ trạng thái khảo sát và mã băm.", ""]
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--write", action="store_true")
    args = p.parse_args()
    report = build()
    outputs = {SHARED / "ma-tran-nghien-cuu.json": json.dumps(report, ensure_ascii=False, indent=2) + "\n",
               SHARED / "MA-TRAN.md": markdown(report)}
    for path, contents in outputs.items():
        if args.write:
            path.write_text(contents)
        elif not path.exists() or path.read_text() != contents:
            raise SystemExit("Ma trận cần cập nhật " + str(path))
    print(f"Đã kiểm tra {len(report['rows'])} tổ hợp")


if __name__ == "__main__":
    main()

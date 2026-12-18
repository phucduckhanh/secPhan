#!/usr/bin/env python3
"""Render the shared Binance research report for review."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SHARED = ROOT / "nghien-cuu-chung"
REPORT = "binance-chart-walk-forward-20261218.json"


def render(report):
    lines = ["# Walk-forward Supertrend trên Binance", "",
             "Mô phỏng trên nến Spot, phí khứ hồi giả định 10 điểm cơ bản. "
             "Tham số chọn theo validation của từng cửa sổ. Kết quả OOS gộp chỉ tính lệnh đóng nằm trong cửa sổ. "
             "Dữ liệu này chưa xác nhận khớp Pine hoặc MT5.", "",
             "| Mã | Khung | Tham số từng cửa sổ | Lệnh OOS | E ứng viên (R) | E đối chứng (R) | Sụt vốn ứng viên (R) |",
             "|---|---|---|---:|---:|---:|---:|"]
    def fmt(value):
        return "—" if value is None else f"{value:.3f}"
    for row in report["results"]:
        if row["summary"] is None:
            lines.append(f'| {row["symbol"]} | {row["frame"]} | Thiếu nến | — | — | — | — |')
            continue
        c, b = row["summary"]["candidate"], row["summary"]["baseline"]
        choices = ", ".join(f"{f['selected'][0]}/{f['selected'][1]:g}" for f in row["folds"])
        lines.append(f'| {row["symbol"]} | {row["frame"]} | {choices} | {c["trades"]} | '
                     f'{fmt(c["expectancy_r"])} | {fmt(b["expectancy_r"])} | {fmt(c["drawdown_r"])} |')
    lines += ["", f"[Báo cáo chi tiết](doi-chieu/{REPORT}) chứa PF, MFE, MAE, precision, recall, "
              "độ trễ và các cửa sổ. Đối chứng dùng tham số Supertrend của hồ sơ secPhan, "
              "chưa mô phỏng toàn bộ secPhan. Chưa tính spread, swap, trượt giá hoặc giới hạn bán khống. "
              "Các tham số từng cửa sổ chỉ phục vụ nghiên cứu.", ""]
    return "\n".join(lines)


if __name__ == "__main__":
    report = json.loads((SHARED / "doi-chieu" / REPORT).read_text())
    (SHARED / "WALK-FORWARD-BINANCE.md").write_text(render(report))

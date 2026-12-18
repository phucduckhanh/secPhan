#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Build a separate, experimental chart-bar Pine from the production source."""
import argparse
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "forPhan/tradingview/forPhan.pine"
OUTPUT = ROOT / "forPhan/tradingview/thu-nghiem/forPhan-filter-lab.pine"


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError("Source anchor changed: " + old[:70])
    return text.replace(old, new, 1)


def build(source):
    digest = hashlib.sha256(source.encode()).hexdigest()
    text = replace_once(source, 'indicator("forPhan v1.0.1", shorttitle = "forPhan v1.0.1"',
                        'indicator("forPhan Lab", shorttitle = "FP Lab"')
    text = replace_once(text, 'useMinute = m1Buy and m1Sell and m1Exit',
        '''useMinute = m1Buy and m1Sell and m1Exit
// Experimental chart-bar filter. Production defaults remain unchanged.
fpLabFilter = input.string("Tắt", "Bộ lọc thử nghiệm", options = ["Tắt", "ADX14 + DI", "Hiệu quả 10 nến", "Cả hai"], group = "Nghiên cứu forPhan Lab", tooltip = "Chỉ lọc điểm vào xác nhận trên khung chart. Có thể bỏ lỡ nhịp mạnh. Chưa được xác nhận ngoài mẫu.", display = display.none)
if fpLabFilter != "Tắt" and (m1Buy or m1Sell or m1Exit)
    runtime.error("forPhan Lab: tắt các lựa chọn 1m khi dùng bộ lọc thử nghiệm.")''')
    text = replace_once(text, 'atr = ta.atr(14)',
        '''atr = ta.atr(14)
[fpPlus, fpMinus, fpAdx] = ta.dmi(14, 14)
float fpPath = math.sum(math.abs(ta.change(close)), 10)
float fpEfficiency = fpPath > 0 ? (close - close[10]) / fpPath : na
f_fpLabGate(int direction) =>
    bool dmiOk = not na(fpAdx) and fpAdx >= 20 and (fpPlus - fpMinus) * direction > 0
    bool efficiencyOk = not na(fpEfficiency) and fpEfficiency * direction >= 0.30
    fpLabFilter == "Tắt" or (fpLabFilter == "ADX14 + DI" and dmiOk) or (fpLabFilter == "Hiệu quả 10 nến" and efficiencyOk) or (fpLabFilter == "Cả hai" and dmiOk and efficiencyOk)''')
    text = replace_once(text,
        'if not minuteMode and barstate.isconfirmed and flip and sideOk and chartSideOn and f_agree(trend) and pos == 0 and not na(atr) and not na(bbMid)',
        'if not minuteMode and barstate.isconfirmed and flip and sideOk and chartSideOn and f_agree(trend) and pos == 0 and not na(atr) and not na(bbMid) and f_fpLabGate(trend)')
    text = replace_once(text, 'panel.cell(0, 0, "forPhan v1.0.1"', 'panel.cell(0, 0, "forPhan Lab · " + fpLabFilter')
    text = replace_once(text, 'string prefix = "forPhan 1.0.1', 'string prefix = "forPhan Lab')
    text = replace_once(text, '"forPhan:" + kind', '"forPhanLab:" + kind')
    for name in ("BUY", "SELL", "THOÁT", "CHẠM TP"):
        text = replace_once(text, '"forPhan ' + name + '",', '"forPhan Lab ' + name + '",')
    return '// Bản thử nghiệm tạo từ forPhan v1.0.1 · SHA-256 ' + digest + '\n' + text


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    result = build(SOURCE.read_text())
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text() != result:
            raise SystemExit("Bản Lab cần tạo lại")
    else:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(result)
    print("Đã kiểm tra bản Lab" if args.check else "Đã tạo bản Lab")


if __name__ == "__main__":
    main()

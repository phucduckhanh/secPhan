#!/usr/bin/env python3
# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Build an isolated breakout-entry experiment from the production indicator."""
import argparse
import hashlib
from pathlib import Path

from build_filter_lab import ROOT, SOURCE, replace_once

OUTPUT = ROOT / "forPhan/tradingview/thu-nghiem/forPhan-breakout-lab.pine"


def build(source):
    digest = hashlib.sha256(source.encode()).hexdigest()
    text = replace_once(source, 'indicator("forPhan v1.0.1", shorttitle = "forPhan v1.0.1"',
                        'indicator("forPhan Breakout Lab", shorttitle = "FP Break Lab"')
    text = replace_once(text, 'useMinute = m1Buy and m1Sell and m1Exit',
        '''useMinute = m1Buy and m1Sell and m1Exit
fpBreakEntryOn = input.bool(false, "Vào khi phá biên cùng xu hướng", group = "Nghiên cứu forPhan", tooltip = "Thử nghiệm: khi không có vị thế, cho phép vào ở nến đóng phá biên cùng xu hướng và động lượng. Dùng cùng SL/TP và luồng thoát xác nhận. Chưa kiểm chứng ngoài mẫu.", display = display.none)
if fpBreakEntryOn and (m1Buy or m1Sell or m1Exit)
    runtime.error("FP Break Lab: tắt các lựa chọn 1m khi thử vào theo phá biên.")''')
    old = 'if not minuteMode and barstate.isconfirmed and flip and sideOk and chartSideOn and f_agree(trend) and pos == 0 and not na(atr) and not na(bbMid)'
    text = replace_once(text, old,
        '''// Breakout re-entry uses the confirmed chart trend and the same trade state as a flip.
bool fpBreakEntry = fpBreakEntryOn and not minuteMode and barstate.isconfirmed and pos == 0 and sideOk and chartSideOn and f_agree(trend) and not na(atr) and not na(bbMid) and not exitEvent and not flip and ((trend == 1 and breakUp and forphanLongMomentum) or (trend == -1 and breakDown and forphanShortMomentum)) and not na(stLine) and (close - stLine) * trend > 0
earlyBuyEvent := earlyBuyEvent and not fpBreakEntry
earlySellEvent := earlySellEvent and not fpBreakEntry
if not minuteMode and barstate.isconfirmed and (flip or fpBreakEntry) and sideOk and chartSideOn and f_agree(trend) and pos == 0 and not na(atr) and not na(bbMid)''')
    text = replace_once(text, 'prefix + (buyEvent ? "BUY " : "SELL ") + f_fmt(entry) + " · SL "', 'prefix + (buyEvent ? "BUY " : "SELL ") + f_fmt(entry) + (fpBreakEntry ? " · phá biên" : "") + " · SL "')
    text = replace_once(text, 'panel.cell(0, 0, "forPhan v1.0.1"',
                        'panel.cell(0, 0, "FP Break Lab"')
    text = replace_once(text, 'string prefix = "forPhan 1.0.1', 'string prefix = "FP Break Lab')
    text = replace_once(text, '"forPhan:" + kind', '"forPhanBreakLab:" + kind')
    for name in ("BUY", "SELL", "THOÁT", "CHẠM TP"):
        text = replace_once(text, '"forPhan ' + name + '",', '"FP Break Lab ' + name + '",')
    return '// Bản thử nghiệm từ forPhan v1.0.1 · SHA-256 ' + digest + '\n' + text


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = build(SOURCE.read_text())
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text() != result:
            raise SystemExit("Bản Breakout Lab cần tạo lại")
    else:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(result)
    print("Đã kiểm tra Breakout Lab" if args.check else "Đã tạo Breakout Lab")


if __name__ == "__main__":
    main()

"""Sinh script nghiên cứu đợt 6 từ tradingview/secPhan.pine (1.10.0).
Một script đo duy nhất; các lựa chọn đổi bằng ô cài đặt (setInputValues) khi chạy trên TV.
Mỗi lần thoát ghi: giờ vào (phút), % thay đổi giá theo chiều lệnh, loại thoát. Không vốn/phí.
Chỉ chạy tạm (Untitled, không Save/Publish)."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, 'tradingview', 'secPhan.pine'), encoding='utf-8').read()

def rep(s, a, b):
    assert s.count(a) == 1, a
    return s.replace(a, b)

def build():
    s = src
    s = rep(s, 'indicator("secPhan v1.10.0", shorttitle = "secPhan v1.10.0"', 'indicator("secPhan đợt 6", shorttitle = "dot6"')
    s = rep(s, 'heavyBars = showHistory ? 5000 : 2000', 'heavyBars = 20000')
    s = rep(s, 'frameBars = earlyOn ? (showHistory ? 5000 : 2000) : 600', 'frameBars = earlyOn ? 10000 : 600')
    hook = '    histPct.push(pct), histPart.push(maxPart), histText.push(detail)\n    if histPct.size() > keepN\n        histPct.shift(), histPart.shift(), histText.shift()\n    if showHistory\n        float y = pos == 1 ? high + atr * 0.6 : low - atr * 0.6'
    s = rep(s, hook, '    f_rec(pct, entryTime, exitWhy, pos)\n' + hook)
    decl = '''// ==== NGHIÊN CỨU ĐỢT 6 (chỉ đo) ====
var array<string> rLog = array.new<string>()
var int covStart = na
var int rFirst = time
f_rec(float pct, int et, string why, int p) =>
    int kind = str.contains(why, "Supertrend khung xem") ? 0 : str.contains(why, "xác nhận 2 nến") ? 1 : str.contains(why, "Khung nhỏ cùng đảo") ? 2 : 3
    rLog.push(str.tostring(math.round(et / 60000)) + ":" + str.tostring(pct, "0.0000") + ":" + str.tostring(kind) + ":" + str.tostring(p))
if lowerTime.size() > 0 and na(covStart)
    covStart := lowerTime.first()

'''
    s = rep(s, '// Cùng một luồng sự kiện cho nhãn, lịch sử và alert.', decl + '// Cùng một luồng sự kiện cho nhãn, lịch sử và alert.')
    out = '''
// ==== xuất kết quả đợt 6 ====
if barstate.islast
    string cfg = ltfIn + "/" + earlyIn + "/" + (m1Buy ? "b" : "-") + (m1Sell ? "s" : "-") + (m1Exit ? "x" : "-") + "/" + (filterRef ? "F" : "-") + (holdOn ? "H" : "-") + (personalOn ? "P" : "-") + "/" + sideIn
    log.info("DOT6|" + syminfo.prefix + ":" + syminfo.ticker + "|" + timeframe.period + "|" + cfg + "|bars=" + str.tostring(bar_index + 1) + "|from=" + str.tostring(math.round(rFirst / 60000)) + "|cov=" + (na(covStart) ? "na" : str.tostring(math.round(covStart / 60000))) + "|n=" + str.tostring(rLog.size()) + "|" + rLog.join(","))
'''
    return s + out

if __name__ == '__main__':
    p = os.path.join(ROOT, 'nghien-cuu', 'dot6', 'tradingview_dot6.pine')
    open(p, 'w', encoding='utf-8').write(build())
    print('ok', len(open(p, encoding='utf-8').read()))

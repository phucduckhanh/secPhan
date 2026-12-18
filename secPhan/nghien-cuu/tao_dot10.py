"""Sinh script nghiên cứu đợt 10 (18/12/2026) từ tradingview/secPhan.pine (2.1.1).
Câu hỏi: 2 ô Supertrend theo loại (Mỹ + Chỉ số 4h 20/5, Crypto 45m 10/2,5) nên thoát theo khung xem (2.1.1)
hay theo quy tắc thoát mã → loại của đợt 7?
Biến thể đổi bằng ô cài đặt: K = «Tắt — theo khung xem» (hồ sơ theo loại giữ nguyên, đúng 2.1.1);
L = «Tự động: nhỏ hơn 1 bậc» (script đo cho phép hồ sơ theo loại vẫn bật); O = tắt Cá nhân hoá, «Theo mã → loại» (2.0.0: 10/3 + đợt 7).
Mỗi lần thoát ghi: giờ vào (phút), % thay đổi giá theo chiều lệnh, loại thoát, chiều. Không vốn/phí.
Chỉ chạy tạm (Untitled, không Save/Publish)."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, 'tradingview', 'secPhan.pine'), encoding='utf-8').read()

def rep(s, a, b):
    assert s.count(a) == 1, a
    return s.replace(a, b)

def build():
    s = src
    s = rep(s, 'indicator("secPhan v2.1.1", shorttitle = "secPhan v2.1.1"', 'indicator("secPhan đợt 10", shorttitle = "dot10"')
    s = rep(s, 'max_bars_back = 500, calc_bars_count = 2500)', 'max_bars_back = 500, calc_bars_count = 5000)')
    s = rep(s, 'heavyBars = showHistory ? 5000 : 2000', 'heavyBars = 20000')
    s = rep(s, '(ltfIn == "Tắt — theo khung xem" or ltfIn == "Theo mã → loại (khuyến nghị)")', '(ltfIn == "Tắt — theo khung xem" or ltfIn == "Theo mã → loại (khuyến nghị)" or ltfIn == "Tự động: nhỏ hơn 1 bậc")')
    hook = '    histPct.push(pct), histPart.push(maxPart), histText.push(detail)\n    if histPct.size() > keepN'
    s = rep(s, hook, '    f_rec10(pct, entryTime, exitWhy, pos)\n' + hook)
    decl = '''// ==== NGHIÊN CỨU ĐỢT 10 (chỉ đo) ====
var array<string> rLog = array.new<string>()
var int covStart = na
var int rFirst = time
f_rec10(float pct, int et, string why, int p) =>
    int kind = str.contains(why, "Supertrend khung xem") ? 0 : str.contains(why, "xác nhận 2 nến") ? 1 : str.contains(why, "Khung nhỏ cùng đảo") ? 2 : 3
    rLog.push(str.tostring(math.round(et / 60000)) + ":" + str.tostring(pct, "0.0000") + ":" + str.tostring(kind) + ":" + str.tostring(p))
if lowerTime.size() > 0 and na(covStart)
    covStart := lowerTime.first()

'''
    s = rep(s, '// Cùng một luồng sự kiện cho nhãn, lịch sử và alert.', decl + '// Cùng một luồng sự kiện cho nhãn, lịch sử và alert.')
    out = '''
// ==== xuất kết quả đợt 10 ====
if barstate.islast
    string cfg = ltfIn + "/" + (personalOn ? "P" : "-") + "/st" + str.tostring(activeStN) + "-" + str.tostring(activeStF) + "/ltf" + (useLtf ? ltf : "-")
    log.info("DOT10|" + syminfo.prefix + ":" + syminfo.ticker + "|" + timeframe.period + "|" + cfg + "|bars=" + str.tostring(bar_index + 1) + "|from=" + str.tostring(math.round(rFirst / 60000)) + "|cov=" + (na(covStart) ? "na" : str.tostring(math.round(covStart / 60000))) + "|n=" + str.tostring(rLog.size()) + "|" + rLog.join(","))
'''
    return s + out

if __name__ == '__main__':
    p = os.path.join(ROOT, 'nghien-cuu', 'dot10', 'tradingview_dot10.pine')
    open(p, 'w', encoding='utf-8').write(build())
    print('ok', len(open(p, encoding='utf-8').read()))

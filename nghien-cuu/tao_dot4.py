"""Sinh script nghiên cứu đợt 4 từ tradingview/secPhan.pine (1.7.0).
Đo 4 cấu hình trên TV: A gốc, B 1m vào (BUY+SELL), C thoát nhỏ hơn 1 bậc, D thoát sớm khung nhỏ.
Chỉ chạy tạm (Untitled, không Save/Publish). Thước đo: % thay đổi giá mỗi lệnh, tỉ lệ lệnh dương,
và với mỗi lần thoát: 10 nến sau giá có đi tiếp ngược lệnh không (thoát đúng). Không vốn/phí."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, 'tradingview', 'secPhan.pine'), encoding='utf-8').read()
CFG = {
    'A': ('A gốc', {}),
    'B': ('B 1m vào', {'m1Buy = input.bool(false': 'm1Buy = input.bool(true', 'm1Sell = input.bool(false': 'm1Sell = input.bool(true'}),
    'C': ('C thoát nhỏ hơn 1 bậc', {'"Tắt — theo khung xem", "Thoát theo khung nhỏ (thử nghiệm)"': '"Tự động: nhỏ hơn 1 bậc", "Thoát theo khung nhỏ (thử nghiệm)"'}),
    'D': ('D thoát sớm khung nhỏ', {'earlyIn = input.string("Tắt"': 'earlyIn = input.string("Thoát sớm (cả khi lỗ)"'}),
}

def rep(s, a, b):
    assert s.count(a) == 1, a
    return s.replace(a, b)

def build(key):
    name, subs = CFG[key]
    s = src
    s = rep(s, 'indicator("secPhan v1.7.0", shorttitle = "secPhan v1.7.0"', 'indicator("secPhan đợt 4 ' + key + '", shorttitle = "dot4 ' + key + '"')
    s = rep(s, 'calc_bars_count = 2500)', 'calc_bars_count = 5000)')
    s = rep(s, 'showHistory = input.bool(false', 'showHistory = input.bool(true')
    s = rep(s, 'heavyBars = showHistory ? 5000 : 2000', 'heavyBars = 20000')
    s = rep(s, 'frameBars = earlyOn ? (showHistory ? 5000 : 2000) : 600', 'frameBars = earlyOn ? 20000 : 600')
    for a, b in subs.items():
        s = rep(s, a, b)
    # ghi thống kê ở mỗi lần thoát (trước f_clearTrade)
    hook = '    histPct.push(pct), histPart.push(maxPart), histText.push(detail)\n    if histPct.size() > keepN\n        histPct.shift(), histPart.shift(), histText.shift()\n    if showHistory\n        float y = pos == 1 ? high + atr * 0.6 : low - atr * 0.6'
    s = rep(s, hook, '    f_rec(pct, entryTime, exitWhy, exitPrice, pos, bar_index - entryBar, maxPart)\n' + hook)
    # khai báo bộ đếm ngay trước «// Cùng một luồng sự kiện»
    decl = '''// ==== NGHIÊN CỨU ĐỢT 4 (chỉ đo) ====
var array<float> rPct = array.new<float>()
var array<int> rTime = array.new<int>()
var array<int> rKind = array.new<int>()     // 0 ST khung xem, 1 khung nhỏ hơn, 2 khung nhỏ cùng đảo, 3 khác
var array<int> rHold = array.new<int>()
var array<int> rPart = array.new<int>()
var array<int> rRight = array.new<int>()    // 1 thoát đúng (10 nến sau giá đi tiếp ngược lệnh), 0 sai, -1 chưa đủ nến
var array<int> qIdx = array.new<int>()
var array<int> qBar = array.new<int>()
var array<float> qPx = array.new<float>()
var array<int> qPos = array.new<int>()
f_rec(float pct, int et, string why, float px, int p, int hold, int part) =>
    int kind = str.contains(why, "Supertrend khung xem") ? 0 : str.contains(why, "xác nhận 2 nến") ? 1 : str.contains(why, "Khung nhỏ cùng đảo") ? 2 : 3
    rPct.push(pct), rTime.push(et), rKind.push(kind), rHold.push(hold), rPart.push(part), rRight.push(-1)
    qIdx.push(rPct.size() - 1), qBar.push(bar_index), qPx.push(px), qPos.push(p)
if barstate.isconfirmed and qIdx.size() > 0
    while qIdx.size() > 0 and bar_index - qBar.first() >= 10
        rRight.set(qIdx.first(), (close - qPx.first()) * qPos.first() < 0 ? 1 : 0)
        qIdx.shift(), qBar.shift(), qPx.shift(), qPos.shift()
var int covStart = na
var int rFirst = time
if lowerTime.size() > 0 and na(covStart)
    covStart := lowerTime.first()

'''
    s = rep(s, '// Cùng một luồng sự kiện cho nhãn, lịch sử và alert.', decl + '// Cùng một luồng sự kiện cho nhãn, lịch sử và alert.')
    out = '''
// ==== xuất kết quả đợt 4 ====
f_sum(int fromT) =>
    int n = 0, int win = 0, float sp = 0.0, int sh = 0, int spart = 0
    for i = 0 to rPct.size() - 1
        if rTime.get(i) >= fromT
            n += 1
            win += rPct.get(i) > 0 ? 1 : 0
            sp += rPct.get(i)
            sh += rHold.get(i)
            spart += rPart.get(i)
    n == 0 ? "0" : str.tostring(n) + " lệnh · dương " + str.tostring(100.0 * win / n, "#") + "% · TB " + str.tostring(sp / n, "0.000") + "% · giữ " + str.tostring(1.0 * sh / n, "0.0") + " nến · TP " + str.tostring(1.0 * spart / n, "0.0") + "/5"
f_kind(int k) =>
    int n = 0, int ok = 0, int dn = 0, float sp = 0.0
    for i = 0 to rPct.size() - 1
        if rKind.get(i) == k
            n += 1
            sp += rPct.get(i)
            if rRight.get(i) >= 0
                dn += 1
                ok += rRight.get(i)
    n == 0 ? "0" : str.tostring(n) + " · TB " + str.tostring(sp / n, "0.000") + "% · thoát đúng " + (dn > 0 ? str.tostring(100.0 * ok / dn, "#") + "%/" + str.tostring(dn) : "-")
if barstate.islast and rPct.size() > 0
    int day = 86400000
    string t = "DOT4|''' + key + '''|" + syminfo.prefix + ":" + syminfo.ticker + "|" + timeframe.period + "|nến " + str.tostring(bar_index + 1) + "|từ " + str.format_time(rFirst, "yyyy-MM-dd", "Asia/Ho_Chi_Minh") + "|LTF từ " + (na(covStart) ? "-" : str.format_time(covStart, "yyyy-MM-dd HH:mm", "Asia/Ho_Chi_Minh"))
    t += "\\nTất cả: " + f_sum(0)
    t += "\\n30 ngày: " + f_sum(time - 30 * day)
    t += "\\n14 ngày: " + f_sum(time - 14 * day)
    t += "\\n7 ngày: " + f_sum(time - 7 * day)
    t += "\\nThoát ST: " + f_kind(0) + "\\nThoát nhỏ: " + f_kind(1) + "\\nThoát sớm: " + f_kind(2)
    var table rt = table.new(position.top_left, 1, 1, bgcolor = color.white)
    rt.cell(0, 0, t, text_size = size.small, text_halign = text.align_left)
    log.info(t)
'''
    return s + out

if __name__ == '__main__':
    d = os.path.join(ROOT, 'nghien-cuu', 'dot4')
    os.makedirs(d, exist_ok=True)
    for k in CFG:
        open(os.path.join(d, 'tradingview_dot4_' + k + '.pine'), 'w', encoding='utf-8').write(build(k))
    print('ok')

"""Sinh nghien-cuu/dot9/tradingview_dot9.pine: lưới tham số Supertrend (đợt 9, 18/12/2026)."""
from pathlib import Path

NS = [7, 10, 14, 20]
MS = [1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0]
GRID = [(n, m) for n in NS for m in MS]

head = f'''// secPhan nghiên cứu đợt 9 (18/12/2026): lưới tham số Supertrend (chu kỳ ATR × hệ số), chọn ngoài mẫu.
// Sinh bởi nghien-cuu/dot9/tao_dot9.py. Chạy tạm trên TradingView (Untitled indicator, không Save/Publish). Chỉ dữ liệu TV.
// Mỗi mã: vào ở đóng nến Supertrend đảo, thoát ở đóng nến đảo ngược (như cơ sở đợt 8). Cổ phiếu chỉ BUY.
// Mỗi biến thể, mỗi nửa thời gian (theo giờ vào): n, tổng % dương, tổng % âm. Ghi bằng runtime.error: DOT9|tf|mã=v:n1,gp1,gl1,n2,gp2,gl2;...
// Biến thể: {", ".join(f"{i}={n}/{m}" for i, (n, m) in enumerate(GRID))}
//@version=6
indicator("dot9", overlay = true, calc_bars_count = 5000)
tf = input.timeframe("D", "Khung")
'''
head += "".join(f's{i} = input.symbol("{"OANDA:EURUSD" if i == 1 else ""}", "M{i}")\n' for i in range(1, 9))
NV = len(GRID)
body = f"NV = {NV}\nf_stats() =>\n"
body += '    bool longOnly = syminfo.type == "stock" or syminfo.type == "fund" or syminfo.type == "dr"\n'
for i, (n, m) in enumerate(GRID):
    body += f"    [st{i}, d{i}] = ta.supertrend({m}, {n})\n"
body += '''    var int t0 = time
    int split = int((t0 + timenow) / 2)
    var array<int> pos = array.new<int>(NV, 0)
    var array<float> ent = array.new<float>(NV, na)
    var array<int> entT = array.new<int>(NV, 0)
    var array<float> R = array.new<float>(NV * 6, 0.0)
    var array<float> D = array.new<float>(NV, na)
    var array<float> P = array.new<float>(NV, na)
    bool ok = bar_index > 200 and barstate.isconfirmed
'''
for i in range(NV):
    body += f"    D.set({i}, d{i})\n"
body += '''    for v = 0 to NV - 1
        float d = D.get(v)
        float dp = P.get(v)
        if ok and not na(dp) and d != dp
            int s = d < 0 ? 1 : -1
            int p = pos.get(v)
            if p != 0
                float pct = (close - ent.get(v)) / ent.get(v) * 100 * p
                int k = v * 6 + (entT.get(v) < split ? 0 : 3)
                R.set(k, R.get(k) + 1)
                R.set(k + 1, R.get(k + 1) + math.max(pct, 0))
                R.set(k + 2, R.get(k + 2) + math.max(-pct, 0))
                pos.set(v, 0)
            if not (longOnly and s == -1)
                pos.set(v, s)
                ent.set(v, close)
                entT.set(v, time)
        if barstate.isconfirmed
            P.set(v, d)
    R
f_txt(array<float> R) =>
    string out = ""
    if not na(R)
        for v = 0 to NV - 1
            int k = v * 6
            out += str.tostring(v) + ":" + str.tostring(R.get(k)) + "," + str.tostring(R.get(k + 1), "#.##") + "," + str.tostring(R.get(k + 2), "#.##") + "," + str.tostring(R.get(k + 3)) + "," + str.tostring(R.get(k + 4), "#.##") + "," + str.tostring(R.get(k + 5), "#.##") + ";"
    out
f_get(simple string sym) =>
    array<float> R = sym == "" ? na : request.security(sym, tf, f_stats(), lookahead = barmerge.lookahead_off)
    barstate.islast ? f_txt(R) : ""
'''
body += "".join(f"r{i} = f_get(s{i})\n" for i in range(1, 9))
body += 'if barstate.islast\n    string txt = "DOT9|" + tf' + "".join(f' + "|" + s{i} + "=" + r{i}' for i in range(1, 9)) + "\n    runtime.error(txt)\nplot(close, display = display.none)\n"
Path(__file__).with_name("tradingview_dot9.pine").write_text(head + body, encoding="utf-8")

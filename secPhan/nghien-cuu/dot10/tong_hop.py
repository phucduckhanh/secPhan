"""Đợt 10 (18/12/2026): tổng hợp số đo TV, 2 ô Supertrend theo loại của 2.1.x.
Đầu vào: nghien-cuu/ket-qua/dot10/tom_tat.json (tổng hợp từ dòng DOT10| của Pine logs).
K = thoát theo khung xem (2.1.1), L = nhỏ hơn 1 bậc, R = quy tắc mã → loại đợt 7 (chọn K/L theo symRules/typeRules),
O = 2.0.0 (tắt Cá nhân hoá: Supertrend 10/3 + quy tắc đợt 7). Chỉ % thay đổi giá theo chiều lệnh, không vốn/phí.

Luật khoá TRƯỚC khi xem số (18/12/2026 12:35 VN):
1. Loại × khung (như đợt 7, trên các mã không có hồ sơ riêng): L tốt hơn K (tổng %) ở ≥ 2/3 số mã → nhỏ hơn 1 bậc;
   K ở ≥ 2/3 → khung xem; còn lại giữ khung xem (2.1.1).
2. Đổi ô sang quy tắc đợt 7 (R) chỉ khi R hơn K cả tổng % gộp ở HAI nửa thời gian và hệ số lời/lỗ gộp.
3. Báo thêm O: nếu O hơn cách được chọn ở cả hai nửa (tổng % gộp) thì ghi cảnh báo, chưa tự bỏ hồ sơ 2.1.0.
"""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__))
KQ = os.path.join(os.path.dirname(HERE), 'ket-qua', 'dot10')
# Quy tắc đợt 7 trong 2.1.1 (symRules/typeRules) cho 2 ô: 1 = nhỏ hơn 1 bậc (L), 0 = khung xem (K)
R7 = {'45': {'BINANCE:SOLUSDT': 1, 'BINANCE:BNBUSDT': 0, 'BINANCE:DOGEUSDT': 1, 'BINANCE:ADAUSDT': 1, 'BINANCE:LINKUSDT': 1, '_type': 1},
      '240': {'BATS:QQQ': 0, 'BATS:NVDA': 0, 'BATS:AMZN': 1, '_type': 0}}
OWN = {'BINANCE:ETHUSDT|45'}  # hồ sơ riêng 14/2, không thuộc ô theo loại

def st(a):
    n, w, gp, gl = a
    return {'n': n, 'win': round(100 * w / n) if n else 0, 'sum': round(gp - gl, 2), 'gp': gp, 'gl': gl, 'pf': round(gp / gl, 2) if gl else None}

def main():
    # tom_tat.json: [mã|khung, trung vị giờ vào, rồi mỗi biến thể: tên, [n, số lệnh dương, tổng % dương, tổng % âm] cả kỳ / nửa 1 / nửa 2, số lần thoát ở khung nhỏ]
    # (tổng hợp trong trình duyệt từ dòng DOT10| của Pine logs; nửa 1/2 chia theo trung vị giờ vào của mọi biến thể).
    rows, out = [], {}
    for a in json.load(open(os.path.join(KQ, 'tom_tat.json'), encoding='utf-8')):
        sym, tf = a[0].split('|')
        d = {}
        for i in range(2, len(a), 5):
            d[a[i]] = dict(st(a[i + 1]), h1=st(a[i + 2])['sum'], h2=st(a[i + 3])['sum'], ltf=a[i + 4])
        r = R7[tf].get(sym, R7[tf]['_type'])
        d['R'] = d['L'] if r == 1 else d['K']
        rows.append(dict(sym=sym, tf=tf, own=f'{sym}|{tf}' in OWN, rule7=r, **d))
    md = []
    for tf, name in (('45', 'Crypto 45m (10/2,5)'), ('240', 'Mỹ + Chỉ số 4h (20/5)')):
        sub = [r for r in rows if r['tf'] == tf and not r['own']]
        if not sub: continue
        lb = sum(r['L']['sum'] > r['K']['sum'] for r in sub); n = len(sub)
        trule = 'nhỏ hơn 1 bậc' if lb * 3 >= 2 * n else 'khung xem' if (n - lb) * 3 >= 2 * n else 'chưa rõ → giữ khung xem'
        agg = {}
        for v in 'KLRO':
            gp = sum(r[v]['gp'] for r in sub); gl = sum(r[v]['gl'] for r in sub)
            agg[v] = {'sum': round(gp - gl, 2), 'pf': round(gp / gl, 2) if gl else None, 'n': sum(r[v]['n'] for r in sub),
                      'h1': round(sum(r[v]['h1'] for r in sub), 2), 'h2': round(sum(r[v]['h2'] for r in sub), 2)}
        useR = agg['R']['h1'] > agg['K']['h1'] and agg['R']['h2'] > agg['K']['h2'] and (agg['R']['pf'] or 0) > (agg['K']['pf'] or 0)
        pick = 'R' if useR else 'K'
        warnO = agg['O']['h1'] > agg[pick]['h1'] and agg['O']['h2'] > agg[pick]['h2']
        out[tf] = {'L_better': lb, 'n': n, 'type_rule': trule, 'agg': agg, 'pick': pick, 'warn_O': warnO}
        md += [f'### {name}', '', f'- L tốt hơn K ở {lb}/{n} mã → loại × khung: **{trule}**.',
               '', '| Cách | lệnh | tổng % | lời/lỗ | nửa 1 | nửa 2 |', '|---|---|---|---|---|---|']
        for v, lab in (('K', 'K: khung xem (2.1.1)'), ('L', 'L: nhỏ hơn 1 bậc'), ('R', 'R: mã → loại đợt 7'), ('O', 'O: 2.0.0 (10/3 + đợt 7)')):
            a = agg[v]; md.append(f"| {lab} | {a['n']} | {a['sum']} | {a['pf']} | {a['h1']} | {a['h2']} |")
        md += ['', f"- Kết luận theo luật khoá: **{'đổi sang quy tắc đợt 7 (R)' if useR else 'giữ thoát theo khung xem (K)'}**" + ('; cảnh báo: O (2.0.0) hơn ở cả hai nửa.' if warnO else '.'), '']
    md += ['### Từng mã', '', '| Mã | Khung | đợt 7 | K tổng % (n) | L tổng % (n) | O tổng % (n) | K nửa 1/2 | L nửa 1/2 |', '|---|---|---|---|---|---|---|---|']
    for r in rows:
        md.append(f"| {r['sym']}{' (hồ sơ riêng)' if r['own'] else ''} | {r['tf']} | {'L' if r['rule7'] else 'K'} | {r['K']['sum']} ({r['K']['n']}) | {r['L']['sum']} ({r['L']['n']}) | {r['O']['sum']} ({r['O']['n']}) | {r['K']['h1']} / {r['K']['h2']} | {r['L']['h1']} / {r['L']['h2']} |")
    json.dump({'rows': rows, 'cells': out}, open(os.path.join(KQ, 'tong_hop.json'), 'w'), ensure_ascii=False, indent=1)
    open(os.path.join(KQ, 'tong_hop.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    print('\n'.join(md))

if __name__ == '__main__':
    main()

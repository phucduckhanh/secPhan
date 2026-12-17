"""Tổng hợp đợt 6 từ nghien-cuu/ket-qua/dot6/tom_tat.txt (tóm tắt mỗi lượt đo trên TV).
Mỗi lượt: MÃ|KHUNG|LỰA CHỌN|n,dương,tổng%,tổng dương,tổng âm,số thoát khung nhỏ,số thoát sớm
B, X kèm |w|lựa chọn trong vùng có nến 1m|A cùng vùng.
So mỗi lựa chọn với A (mặc định 1.10.0) trên cùng mã×khung. Không vốn/phí."""
import os, collections, statistics, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = os.path.join(ROOT, 'nghien-cuu', 'ket-qua', 'dot6')
GRP = {'EURUSD': 'Ngoại tệ', 'GBPUSD': 'Ngoại tệ', 'USDJPY': 'Ngoại tệ', 'XAUUSD': 'Vàng/bạc', 'XAGUSD': 'Vàng/bạc',
       'BTCUSDT': 'Crypto', 'ETHUSDT': 'Crypto', 'SOLUSDT': 'Crypto', 'SPY': 'Mỹ', 'NVDA': 'Mỹ', 'AAPL': 'Mỹ', 'MSFT': 'Mỹ',
       'FPT': 'VN', 'VCB': 'VN', 'HPG': 'VN', 'VNM': 'VN'}
NAME = {'C': 'Thoát theo khung xem (mọi nhóm)', 'D': 'Thoát nhỏ hơn 1 bậc (mọi nhóm)', 'E': 'Thoát sớm khi khung nhỏ cùng đảo',
        'F': 'Lọc vào theo khung tham chiếu', 'G': 'Tắt hoãn thoát khi còn khoẻ', 'B': '1m cho BUY + SELL', 'X': '1m cho thoát',
        'P': 'Tắt Cá nhân hoá', 'S': 'Cả hai chiều (cổ phiếu)'}
TFN = {'15': '15m', '45': '45m', '240': '4h', '1D': '1D'}
G_ORDER = ['Ngoại tệ', 'Vàng/bạc', 'Crypto', 'Mỹ', 'VN']

def st(s):
    n, w, t, p, ng, k1, k2 = s.split(',')
    return dict(n=int(n), w=int(w), tot=float(t), pos=float(p), neg=float(ng))

R = {}
for item in open(os.path.join(D, 'tom_tat.txt'), encoding='utf-8').read().split(' ; '):
    p = item.strip().split('|')
    key = (p[0], p[1], p[2])
    R[key] = dict(all=st(p[3]))
    if len(p) > 4:
        R[key]['wv'] = st(p[5]); R[key]['wa'] = st(p[6])

rows = []
for (sym, tf, k), v in R.items():
    if k == 'A':
        continue
    a = R[(sym, tf, 'A')]['all']; b = v['all']
    if k in ('B', 'X'):
        a, b = v['wa'], v['wv']
    rows.append(dict(sym=sym, tf=TFN[tf], g=GRP[sym], k=k, a=a, b=b))

def agg(rs):
    better = sum(1 for r in rs if r['b']['tot'] > r['a']['tot'] + 1e-9)
    worse = sum(1 for r in rs if r['b']['tot'] < r['a']['tot'] - 1e-9)
    na = sum(r['a']['n'] for r in rs); nb = sum(r['b']['n'] for r in rs)
    wa = 100 * sum(r['a']['w'] for r in rs) / na if na else 0
    wb = 100 * sum(r['b']['w'] for r in rs) / nb if nb else 0
    # hệ số lời/lỗ gộp (tổng dương / tổng âm); trung vị chênh tổng % theo mã×khung
    pfa = sum(r['a']['pos'] for r in rs) / max(1e-9, sum(r['a']['neg'] for r in rs))
    pfb = sum(r['b']['pos'] for r in rs) / max(1e-9, sum(r['b']['neg'] for r in rs))
    med = statistics.median([r['b']['tot'] - r['a']['tot'] for r in rs])
    return dict(m=len(rs), better=better, worse=worse, na=na, nb=nb, wa=wa, wb=wb, pfa=pfa, pfb=pfb, med=med)

out = ['# Đợt 6 — tổng hợp (sinh bởi nghien-cuu/dot6/tong_hop.py)', '',
       'So mỗi lựa chọn với A = mặc định 1.10.0 trên cùng mã×khung (TV, 2.500 nến). «Tốt/kém» = số mã×khung có tổng % thay đổi giá theo chiều lệnh cao/thấp hơn A. «Lời/lỗ» = tổng % lệnh dương / tổng % lệnh âm (gộp). «Trung vị chênh» = trung vị (tổng % lựa chọn − tổng % A) theo mã×khung. B, X chỉ so trong vùng có nến 1m (khoảng 3–4 tuần gần nhất).', '']
S = {}
for title, kf, order in [('Theo nhóm', 'g', G_ORDER), ('Theo khung', 'tf', ['15m', '45m', '4h', '1D'])]:
    out += ['## ' + title, '', '| Lựa chọn | ' + ('Nhóm' if kf == 'g' else 'Khung') + ' | Mã×khung | Tốt | Kém | Lệnh A→LC | % dương A→LC | Lời/lỗ A→LC | Trung vị chênh (điểm %) |', '|---|---|---:|---:|---:|---|---|---|---:|']
    for k in ['C', 'D', 'E', 'F', 'G', 'B', 'X', 'P', 'S']:
        for g in order:
            rs = [r for r in rows if r['k'] == k and r[kf] == g]
            if not rs:
                continue
            x = agg(rs); S.setdefault(title, {}).setdefault(k, {})[g] = x
            out.append(f"| {NAME[k]} | {g} | {x['m']} | {x['better']} | {x['worse']} | {x['na']}→{x['nb']} | {x['wa']:.0f}%→{x['wb']:.0f}% | {x['pfa']:.2f}→{x['pfb']:.2f} | {x['med']:+.2f} |")
    out.append('')
out += ['## A — mặc định 1.10.0 theo nhóm × khung', '', '| Nhóm | Khung | Lệnh | % dương | Lời/lỗ | Mã có tổng % dương |', '|---|---|---:|---:|---:|---:|']
for g in G_ORDER:
    for tf in ['15', '45', '240', '1D']:
        L = [v['all'] for (s, t, k), v in R.items() if k == 'A' and t == tf and GRP[s] == g]
        if not L:
            continue
        n = sum(x['n'] for x in L); w = sum(x['w'] for x in L)
        pf = sum(x['pos'] for x in L) / max(1e-9, sum(x['neg'] for x in L))
        out.append(f"| {g} | {TFN[tf]} | {n} | {100 * w / n:.0f}% | {pf:.2f} | {sum(1 for x in L if x['tot'] > 0)}/{len(L)} |")
open(os.path.join(D, 'tong_hop.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
json.dump(S, open(os.path.join(D, 'tong_hop.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('\n'.join(out))

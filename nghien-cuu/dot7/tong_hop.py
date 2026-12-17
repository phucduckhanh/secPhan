"""Đợt 7 (17/12/2026): tổng hợp số đo TV để đặt mặc định thoát theo MÃ → LOẠI cho secPhan 2.0.0.
Đầu vào: nghien-cuu/ket-qua/dot7/tom_tat.jsonl (chỉ số tổng hợp mỗi mã × khung; số liệu từng lệnh không lưu kho).
K = thoát theo Supertrend khung xem; L = nhỏ hơn 1 bậc; X = 1m cho thoát; E = khung nhỏ cùng đảo → thoát sớm.
Chỉ % thay đổi giá theo chiều lệnh, không vốn/phí."""
import os, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IN = os.environ.get('DOT7_IN', os.path.join(ROOT, 'nghien-cuu', 'ket-qua', 'dot7', 'tom_tat.jsonl'))  # chỉ số tổng hợp, không lưu từng lệnh
OUT = os.path.join(ROOT, 'nghien-cuu', 'ket-qua', 'dot7')
TYPE = {'OANDA:XAUUSD': 0, 'OANDA:XAGUSD': 0, 'TVC:GOLD': 0, 'TVC:SILVER': 0}
def typ(sym):
    if sym in TYPE: return 0
    if sym.startswith('BINANCE:'): return 1
    if sym.startswith('BATS:'): return 2
    if sym.startswith('HOSE:'): return 3
    return 4
TNAME = {0: 'Vàng/bạc', 1: 'Crypto', 2: 'Mỹ + Chỉ số', 3: 'Cổ phiếu VN', 4: 'Ngoại tệ/CFD'}
MIN_N = 30

def st(a):
    return {'n': a[0], 'win': a[1], 'sum': a[2], 'pf': a[3]}

def main():
    # Mỗi dòng tom_tat.jsonl: [mã|khung, [n,%dương,tổng%,lời/lỗ] của K, 'L', [..], L−K nửa 1, L−K nửa 2, ('X'|'E', [..], nửa 1, nửa 2)]
    # (tổng hợp trong trình duyệt từ Pine logs; nửa 1/2 chia theo trung vị thời điểm vào của mọi biến thể).
    rows = []
    for ln in open(IN, encoding='utf-8'):
        a = json.loads(ln)
        s, tf = a[0].split('|')
        row = {'sym': s, 'tf': tf, 'type': typ(s), 'K': st(a[1])}
        i = 2
        while i < len(a):
            row[a[i]] = st(a[i + 1]); row[a[i]]['d1'] = a[i + 2]; row[a[i]]['d2'] = a[i + 3]; i += 4
        if 'L' in row:
            enough = row['K']['n'] >= MIN_N and row['L']['n'] >= MIN_N
            if enough and row['L']['d1'] > 0 and row['L']['d2'] > 0: row['pick'] = 1
            elif enough and row['L']['d1'] < 0 and row['L']['d2'] < 0: row['pick'] = 0
            else: row['pick'] = None
        rows.append(row)
    # quy tắc theo loại × khung: L tốt hơn (tổng %) ở ≥ 2/3 số mã → 1; K tốt hơn ở ≥ 2/3 → 0; còn lại giữ quy tắc trước (None)
    types = {}
    for r in rows:
        if 'L' not in r: continue
        key = (r['type'], r['tf'])
        better = r['L']['sum'] > r['K']['sum']
        types.setdefault(key, []).append(better)
    trule = {}
    for key, v in types.items():
        w = sum(v); n = len(v)
        trule[key] = {'L_better': w, 'n': n, 'rule': 1 if w * 3 >= 2 * n else 0 if (n - w) * 3 >= 2 * n else None}
    json.dump({'rows': rows, 'types': {f'{k[0]}@{k[1]}': v for k, v in trule.items()}}, open(os.path.join(OUT, 'tong_hop.json'), 'w'), ensure_ascii=False, indent=1)
    md = ['| Mã | Khung | n K | %dương K | tổng % K | lời/lỗ K | n L | %dương L | tổng % L | lời/lỗ L | L−K nửa 1 | L−K nửa 2 | Chọn |', '|' + '---|' * 13]
    for r in rows:
        if 'L' not in r: continue
        K, L = r['K'], r['L']
        md.append(f"| {r['sym']} | {r['tf']} | {K['n']} | {K['win']} | {K['sum']} | {K['pf']} | {L['n']} | {L['win']} | {L['sum']} | {L['pf']} | {L['d1']} | {L['d2']} | {'nhỏ hơn 1 bậc' if r['pick'] == 1 else 'khung xem' if r['pick'] == 0 else '—'} |")
    md += ['', '| Loại | Khung | Số mã L tốt hơn | Quy tắc |', '|---|---|---|---|']
    for (t, tf), v in sorted(trule.items()):
        md.append(f"| {TNAME[t]} | {tf} | {v['L_better']}/{v['n']} | {'nhỏ hơn 1 bậc' if v['rule'] == 1 else 'khung xem' if v['rule'] == 0 else 'chưa rõ'} |")
    for v, name in (('X', '1m cho thoát'), ('E', 'Thoát sớm khi khung nhỏ cùng đảo')):
        sub = [r for r in rows if v in r]
        if not sub: continue
        md += ['', f'**{name} so với khung xem (K):**', '', '| Mã | Khung | n | %dương | tổng % | tổng % K | nửa 1 | nửa 2 |', '|---|---|---|---|---|---|---|---|']
        for r in sub:
            md.append(f"| {r['sym']} | {r['tf']} | {r[v]['n']} | {r[v]['win']} | {r[v]['sum']} | {r['K']['sum']} | {r[v]['d1']} | {r[v]['d2']} |")
    open(os.path.join(OUT, 'tong_hop.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    print('\n'.join(md))

if __name__ == '__main__':
    main()

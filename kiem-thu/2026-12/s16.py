# s16: mô phỏng tài khoản ký quỹ (margin): vốn lãi kép, rủi ro f%/lệnh, đòn bẩy tối đa theo loại mã, đường vốn theo ngày
from eng import *
import pickle
res = pickle.load(open('s15.pkl', 'rb'))
LEV = {'xau': 200, 'btc': 10, 'stk': 20}   # Pepperstone SCB khách lẻ
def asset_of(tag): return 'xau' if tag.startswith('vàng') else ('btc' if tag.startswith('BTC') else 'stk')
def sim(trades, f, start='2020-01-01', end='2026-11-12', eq0=1000.0, maxmargin=0.5, stopout=0.5, maxpos=999, w=None, lot=False, tol=2.0):
    def nv(x):
        x = pd.Timestamp(x); return (x.tz_convert(None) if x.tz is not None else x)
    for t in trades:
        if 'd0' not in t:
            t['d0'] = nv(t['t']).normalize(); t['d1'] = nv(t['tx']).normalize()
            t['p'] = {pd.Timestamp(k).normalize(): v for k, v in t['path'].items()}
    T = sorted([t for t in trades if t['d0'] >= pd.Timestamp(start)], key=lambda t: t['d0'])
    days = pd.date_range(start, end, freq='D')
    byday = {}
    for t in T: byday.setdefault(t['d0'], []).append(t)
    cash = eq0; openp = []; curve = []; skipped = 0; dead = False; minml = 9e9
    for D in days:
        # mở lệnh mới (đầu ngày, theo vốn hiện có)
        eq = cash + sum(o['last'] * o['usd'] for o in openp)
        for t in byday.get(D, []):
            if dead: break
            if len(openp) >= maxpos: skipped += 1; continue
            usd = f * eq * ((w or {}).get(asset_of(t['tag']), 1.0))   # $ cho 1R của đơn vị đầu
            if lot:
                ml = {'xau':1.0,'btc':0.01,'stk':1.0}[asset_of(t['tag'])] * t['rp'] * t['e']   # $ rủi ro của lot nhỏ nhất
                k_ = int(usd // ml)
                if k_ == 0:
                    if ml <= tol * usd: k_ = 1
                    else: skipped += 1; continue
                usd = k_ * ml
            notional = usd / t['rp']              # giá trị 1 đơn vị
            a = asset_of(t['tag']); lev = LEV[a]
            margin_now = sum(o['notional'] * o['nu_now'] / LEV[o['a']] for o in openp)
            if margin_now + notional * t['nu'] / lev > maxmargin * eq:   # không đủ ký quỹ cho cả các lần nhồi: thu nhỏ
                room = maxmargin * eq - margin_now
                if room <= 0: skipped += 1; continue
                scale = room / (notional * t['nu'] / lev); usd *= scale; notional *= scale
            openp.append(dict(t=t, usd=usd, notional=notional, a=a, last=0.0, nu_now=t['nu']))
        # cập nhật lãi/lỗ mở và đóng lệnh
        still = []
        for o in openp:
            t = o['t']
            if D in t['p']: o['last'] = t['p'][D]
            if D >= t['d1']: cash += t['R'] * o['usd']
            else: still.append(o)
        openp = still
        eq = cash + sum(o['last'] * o['usd'] for o in openp)
        mg = sum(o['notional'] * o['nu_now'] / LEV[o['a']] for o in openp)
        if mg > 0: minml = min(minml, eq / mg)
        if eq <= 0.02 * eq0 or (mg > 0 and eq / mg < stopout): dead = True
        curve.append(eq)
        if dead: break
    c = pd.Series(curve, index=days[:len(curve)])
    yrs = (c.index[-1] - c.index[0]).days / 365.25
    cagr = (c.iloc[-1] / eq0) ** (1 / yrs) - 1 if c.iloc[-1] > 0 else -1
    dd = (1 - c / c.cummax()).max()
    yr = c.resample('YE').last(); yr = (yr / yr.shift(1).fillna(eq0) - 1)
    return dict(end=c.iloc[-1], cagr=cagr, dd=dd, dead=dead, skipped=skipped, worst_year=yr.min(), minml=minml, curve=c)
if __name__ == '__main__':
    P = {'Gốc v2.3.0 (vàng 1h + BTC 1h + 17 CP)': res[('vàng 1h', 'gốc')] + res[('BTC 1h', 'gốc')] + res[('CP', 'gốc')],
         'Nhồi 2 lần @1R dời SL (BTC + CP), vàng gốc': res[('vàng 1h', 'gốc')] + res[('BTC 1h', 'nhồi 2 lần @1R dời SL')] + res[('CP', 'nhồi 2 lần @2R dời SL')],
         'Nhồi 2 lần @1R dời SL cho cả 3': res[('vàng 1h', 'nhồi 2 lần @1R dời SL')] + res[('BTC 1h', 'nhồi 2 lần @1R dời SL')] + res[('CP', 'nhồi 2 lần @1R dời SL')],
         'Chỉ vàng 1h gốc': res[('vàng 1h', 'gốc')], 'Chỉ BTC 1h gốc': res[('BTC 1h', 'gốc')], 'Chỉ 17 CP gốc': res[('CP', 'gốc')],
         'Chỉ BTC 1h nhồi 2@1R': res[('BTC 1h', 'nhồi 2 lần @1R dời SL')]}
    out = {}
    for name, tr in P.items():
        print('=====', name, flush=True)
        for f in [0.0025, 0.005, 0.0075, 0.01, 0.015, 0.02, 0.03]:
            r = sim(tr, f); out[(name, f)] = r
            print(f'  rủi ro {100*f:4.2f}%/lệnh: 1000$→{r["end"]:>12,.0f}$  CAGR={100*r["cagr"]:6.1f}%  sụt vốn lớn nhất={100*r["dd"]:5.1f}%  năm tệ nhất={100*r["worst_year"]:6.1f}%  mức ký quỹ thấp nhất={100*r["minml"]:7.0f}%  bỏ lệnh={r["skipped"]}  {"CHÁY" if r["dead"] else ""}', flush=True)
    pickle.dump({k: {kk: vv for kk, vv in v.items()} for k, v in out.items()}, open('s16.pkl', 'wb'))

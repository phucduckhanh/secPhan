# s15: nhồi lệnh, vào lại khi xu hướng tiếp diễn, phí qua đêm — trên cấu hình v2.3.0
from eng import *
from s1 import supertrend
import pickle, sys
M = {}
xau = load('xau', 'h1'); xd = load('xau', 'd1')
btc = load('btc', 'h1'); btc = btc[btc.index >= '2018-06-01']; bd = load('btc', 'd1')
b4 = load('btc', 'h4'); b4 = b4[b4.index >= '2018-06-01']
cfg = [('vàng 1h', 'xau', xau, xd, 10, 3, 100, 3, True), ('BTC 1h', 'btc', btc, bd, 10, 2, 50, 3, True),
       ('BTC 4h', 'btc', b4, bd, 10, 2.5, 0, 2, True)]
S = stocks()
def cont_sig(df, sig, fl, L, F, ema_n, d1, N=20):
    """thêm tín hiệu 'tiếp diễn': Supertrend cùng chiều + lọc cùng chiều + giá đóng vượt đỉnh/đáy N nến"""
    st = supertrend(df, L, F).values
    f = htf(df, d1, np.sign(d1.close - ema(d1.close, ema_n))).values if ema_n else st
    hh = df.high.rolling(N).max().shift(1).values; ll = df.low.rolling(N).min().shift(1).values
    c = df.close.values
    up = (st == 1) & (f == 1) & (c > hh); dn = (st == -1) & (f == -1) & (c < ll)
    s2 = sig.copy(); s2[(s2 == 0) & up] = 1; s2[(s2 == 0) & dn] = -1
    return s2
V = [('gốc', dict()), ('gốc, không phí qua đêm', dict(fin=False)),
     ('nhồi 1 lần @1R dời SL', dict(adds=1)), ('nhồi 2 lần @1R dời SL', dict(adds=2)), ('nhồi 3 lần @1R dời SL', dict(adds=3)),
     ('nhồi 2 lần @2R dời SL', dict(adds=2, step=2)), ('nhồi 3 lần @2R dời SL', dict(adds=3, step=2)),
     ('nhồi 2 lần @1R giữ SL', dict(adds=2, mv=False))]
res = {}
def show(lab, tr, cut):
    a = summ(tr, b=cut); b = summ(tr, a=cut)
    print(f'  {lab:34s} IS n={a["n"]:4d} E={a.get("E",0):+.2f} R/năm={a.get("Spy",0):+6.1f} DD={a.get("DD",0):5.1f} | OOS n={b["n"]:4d} E={b.get("E",0):+.2f} R/năm={b.get("Spy",0):+6.1f} DD={b.get("DD",0):5.1f} phí/năm={b.get("fin",0):.1f}', flush=True)
for name, a, df, d1, L, F, en, sl, both in cfg:
    print('=====', name)
    sig, fl = signals(df, d1, L, F, en, both)
    s2 = cont_sig(df, sig, fl, L, F, en, d1)
    for lab, kw in V + [('+ vào lại tiếp diễn (đỉnh 20)', dict(_c=1)), ('+ vào lại tiếp diễn + nhồi 2@1R', dict(_c=1, adds=2))]:
        kw = dict(kw); c_ = kw.pop('_c', 0)
        tr = run(df, a, s2 if c_ else sig, fl, stop_atr=sl, tag=name, **kw)
        res[(name, lab)] = tr; show(lab, tr, '2024-01-01')
print('===== CP Mỹ 17 mã nến ngày, chỉ MUA, 10/3.5, SL 2')
for lab, kw in V + [('+ vào lại tiếp diễn (đỉnh 20)', dict(_c=1)), ('+ vào lại tiếp diễn + nhồi 2@1R', dict(_c=1, adds=2))]:
    kw = dict(kw); c_ = kw.pop('_c', 0); allt = []
    for sym, df in S.items():
        sig, fl = signals(df, None, 10, 3.5, 0, both=False)
        if c_:
            s2 = cont_sig(df, sig, fl, 10, 3.5, 0, None); s2 = np.where(s2 == 1, 1, 0); sig = s2
        tr = run(df, 'stk', sig, fl, stop_atr=2, tag=sym, **kw); allt += tr
    res[('CP', lab)] = allt
    a_ = summ(allt, a='2010-01-01', b='2020-01-01'); b_ = summ(allt, a='2020-01-01')
    print(f'  {lab:34s} IS E={a_["E"]:+.2f} R/năm/mã={a_["Spy"]/17:+5.2f} | OOS E={b_["E"]:+.2f} R/năm/mã={b_["Spy"]/17:+5.2f} phí/năm/mã={b_["fin"]/17:.2f}', flush=True)
pickle.dump(res, open('s15.pkl', 'wb'))

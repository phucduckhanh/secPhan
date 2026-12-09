# eng.py: bộ máy kiểm thử có nhồi lệnh (pyramiding), phí qua đêm, đường vốn theo ngày
import numpy as np, pandas as pd
from lib import ema, atr
from lib2 import load, htf
from s1 import supertrend
import glob

COSTF = {'xau': lambda c: 0.30, 'btc': lambda c: c*0.0006, 'stk': lambda c: c*0.001}
# phí qua đêm/năm theo giá trị danh nghĩa (ước, bảo thủ): vàng ~4%, BTC ~18%, CP Mỹ mua ~6.3% (ARR+2.5%)
FIN = {'xau': 0.04, 'btc': 0.18, 'stk': 0.063}

def run(df, asset, sig, ex, stop_atr=3, adds=0, step=1.0, mv=True, fin=True, tag=''):
    """sig[i]: tín hiệu vào lệnh ở cuối nến i -> vào giá mở nến i+1. ex[i]=-d: thoát ở mở nến i+1.
    adds: số lần nhồi thêm 1 đơn vị khi giá đi thêm step*R; mv: dời SL chung lên mức nhồi trước.
    Trả về danh sách lệnh: R (theo rủi ro đơn vị đầu), đường R mở theo ngày."""
    o = df.open.values; h = df.high.values; l = df.low.values; c = df.close.values
    A = atr(df).values; n = len(c); idx = df.index
    day = idx.normalize() if idx.tz is None else idx.tz_convert(None).normalize()
    day = np.asarray(day)
    cf = COSTF[asset]; fr = FIN[asset] if fin else 0.0
    out = []; i = 0
    while i < n - 2:
        d = sig[i]
        if d == 0 or not np.isfinite(A[i]): i += 1; continue
        j0 = i + 1; e = o[j0]; R = stop_atr * A[i]; sl = e - d * R
        units = [e]; k = 1; px = None; j = j0; path = {}
        while j < n:
            if (d == 1 and l[j] <= sl) or (d == -1 and h[j] >= sl):
                px = sl
                if (d == 1 and o[j] < sl) or (d == -1 and o[j] > sl): px = o[j]
                why = 'sl'; break
            # nhồi lệnh
            while k <= adds:
                lvl = e + d * k * step * R
                if (d == 1 and h[j] >= lvl) or (d == -1 and l[j] <= lvl):
                    units.append(max(lvl, o[j]) if d == 1 else min(lvl, o[j]))
                    if mv:
                        ns = e + d * (k - 1) * step * R
                        sl = max(sl, ns) if d == 1 else min(sl, ns)
                    k += 1
                else: break
            path[day[j]] = sum((c[j] - u) * d for u in units) / R
            if j + 1 < n and ex[j] == -d:
                px = o[j + 1]; why = 'x'; j = j + 1; break
            j += 1
        if px is None: break
        days = (idx[j] - idx[j0]).total_seconds() / 86400
        gross = sum((px - u) * d for u in units) / R
        cost = sum(cf(u) for u in units) / R
        finc = sum(fr * u * days / 365 for u in units) / R
        out.append(dict(t=idx[j0], tx=idx[j], d=d, e=e, rp=R / e, nu=len(units), R=gross - cost - finc,
                        Rg=gross - cost, fin=finc, why=why, days=days, path=path, tag=tag))
        i = j if why == 'sl' else j - 1   # thoát do Supertrend lật: nến đó có thể vào lệnh ngược
    return out

def signals(df, d1, L, F, ema_n, both=True, w=None, wema=None):
    fl = np.sign(supertrend(df, L, F).diff().fillna(0)).values
    if ema_n:
        f = htf(df, d1, np.sign(d1.close - ema(d1.close, ema_n))).values
        sig = np.where(f == fl, fl, 0)
    else:
        sig = fl.copy()
    if not both: sig = np.where(sig == 1, 1, 0)
    return sig.astype(int), fl.astype(int)

def stocks():
    S = {}
    for f in glob.glob('/home/user/usst/n*/*/*.csv'):
        x = pd.read_csv(f, parse_dates=['Date']).set_index('Date')[['Open', 'High', 'Low', 'Close', 'Volume']]
        x.columns = ['open', 'high', 'low', 'close', 'volume']; x = x[x.index >= '2009-01-01'].dropna()
        S[f.split('/')[-2]] = x
    return S

def summ(tr, a=None, b=None):
    t = pd.DataFrame(tr)
    if a: t = t[t.t >= a]
    if b: t = t[t.t < b]
    if len(t) == 0: return dict(n=0)
    yrs = max(0.5, (t.t.max() - t.t.min()).days / 365.25)
    eq = t.sort_values('tx').R.cumsum(); dd = (eq.cummax() - eq).max()
    return dict(n=len(t), E=t.R.mean(), Spy=t.R.sum() / yrs, S=t.R.sum(), DD=dd, W=(t.R > 0).mean(), fin=t.fin.sum() / yrs)

# s49: phân bổ theo lợi thế, cộng từng lệnh (không lãi kép), tổng mức rủi ro bình quân giữ 1%/lệnh (tổng trọng số = 3)
exec(open('s41.py').read().split("for a,tr in T.items()")[0])
K=['xau','btc','eth']; t=pd.concat([pd.DataFrame(T[k]).assign(k=k) for k in K]); t=t[(t.t>='2020-01-01')&(t.t<'2026-11-13')].sort_values('tx')
S={'Đều nhau (1/3 mỗi mã)':(1,1,1),'Theo tổng R (21% / 48% / 31%)':(109,251,159),'Theo lời TB mỗi lệnh (44% / 34% / 22%)':(0.22,0.17,0.11),
   'Theo lời / sụt từng mã':None}
# lời/sụt từng mã (cộng R)
def dd(r): c=r.cumsum(); return (c.cummax()-c).max()
rd={k:t[t.k==k].R.sum()/dd(t[t.k==k].R) for k in K}; S['Theo lời / sụt từng mã']=tuple(rd[k] for k in K)
for lab,w in S.items():
    w=np.array(w,float); w=3*w/w.sum(); W=dict(zip(K,w))
    r=t.R*t.k.map(W); y=r.groupby(t.tx.dt.year).sum()
    print(f'{lab:40s} rủi ro vàng {w[0]:.2f}% BTC {w[1]:.2f}% ETH {w[2]:.2f}% | tổng {10*r.sum():6.0f}$ sụt {10*dd(r):4.0f}$ | năm tệ nhất {10*y.min():5.0f}$ | {dict((int(a),int(10*b)) for a,b in y.items())}')

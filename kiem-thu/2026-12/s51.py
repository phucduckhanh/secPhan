# s51: phân bổ ĐỘNG theo GIÁ TRỊ LỆNH (cả vốn mua vào, x đòn bẩy L) thay vì theo rủi ro — từ s50: phân bổ động: tổng ngân sách rủi ro B% vốn chia cho các mã ĐANG CÓ LỆNH theo 50/30/20 (chuẩn hoá lại khi số lệnh mở đổi; lệnh đang chạy được chỉnh khối lượng mỗi ngày)
exec(open('s41.py').read().split("for a,tr in T.items()")[0])
W={'btc':0.5,'eth':0.3,'xau':0.2}
tr=[dict(t,k=k) for k in W for t in T[k]]
for t in tr:
    t['d0']=pd.Timestamp(t['t']).tz_convert(None).normalize(); t['d1']=pd.Timestamp(t['tx']).tz_convert(None).normalize()
    t['p']={pd.Timestamp(a).normalize():v for a,v in t['path'].items()}
days=pd.date_range('2020-01-01','2026-11-12')
def run_sim(mode,B):
    eq=1000.0; peak=eq; dd=0; openp=[]; curve=[]
    byd={}
    for t in tr:
        if t['d0']>=days[0]: byd.setdefault(t['d0'],[]).append(t)
    for D in days:
        for t in byd.get(D,[]): openp.append(dict(t=t,last=0.0))
        ks=[o['t']['k'] for o in openp]; sw=sum(W[k] for k in set(ks))
        pnl=0; still=[]
        for o in openp:
            t=o['t']; w=W[t['k']]
            usd = B*eq*(w/sw if mode=='động' else w)*t['rp']   # B = số lần vốn (đòn bẩy); giá trị lệnh x khoảng SL = $ cho 1R
            new = t['R'] if D>=t['d1'] else t['p'].get(D,o['last'])
            pnl += (new-o['last'])*usd; o['last']=new
            if D<t['d1']: still.append(o)
        openp=still; eq+=pnl; peak=max(peak,eq); dd=max(dd,1-eq/peak); curve.append(eq)
        if eq<=20: break
    c=pd.Series(curve,index=days[:len(curve)]); yrs=(c.index[-1]-c.index[0]).days/365.25
    yr=c.resample('YE').last(); y=((yr/yr.shift(1).fillna(1000)-1)*100).round().astype(int).tolist()
    return c.iloc[-1],(c.iloc[-1]/1000)**(1/yrs)-1,dd,y
rp={k:np.median([t['rp'] for t in T[k]]) for k in W}; print('khoảng SL trung vị % giá:',{k:round(100*v,2) for k,v in rp.items()})
for B in [1,2,3,5]:
    for mode in ['cố định','động']:
        e,cg,dd,y=run_sim(mode,B)
        print(f'giá trị lệnh = {B} lần vốn | {mode:8s}: 1000$→{e:>14,.0f}$ {100*cg:7.1f}%/năm sụt {100*dd:5.1f}% theo năm {y}',flush=True)

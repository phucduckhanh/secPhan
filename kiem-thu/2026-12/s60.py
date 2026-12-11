exec(open('s34.py').read().split("P={'xau'")[0])
exec(open('s60_base.py').read().split("def mk(")[0])
V={'giữ cả lệnh (hiện tại)':([],None),
   'không chốt, SL về giá vào khi chạm TP1':([],1),
   '1/2 ở TP1, SL giữ nguyên':([(1,.5)],None),
   '1/2 ở TP1, SL về giá vào':([(1,.5)],1),
   '1/2 ở TP2, SL về giá vào ở TP1':([(2,.5)],1),
   '1/2 ở TP3, SL về giá vào ở TP1':([(3,.5)],1),
   '1/3 TP1 + 1/3 TP2, còn lại giữ':([(1,1/3),(2,1/3)],1),
   '1/3 TP1 + 1/3 TP2 + 1/3 TP3':([(1,1/3),(2,1/3),(3,1/3)],1),
   'chốt hết ở TP2':([(2,1)],None),
   'chốt hết ở TP3':([(3,1)],None)}
P={'btc':(240,2,2,'2018-06-01',True),'eth':(240,2,2,'2018-06-01',False),'xau':(180,3,3,'2020-01-01',True)}
S={}
for a,(Rm,F,sl,st,useq) in P.items():
    m=pd.read_pickle(f'/home/user/btdata/{a}/m15.pkl') if a not in ('xau','btc') else load(a,'m15'); m=m[m.index>=st]
    hr=rs2(m,Rm,0)
    for off in [0,15,30]:
        df=rs2(m,45,off); fR=htf(df,hr,supertrend(hr,10,3)).fillna(0).values.astype(int)
        s=supertrend(df,10,F).values; fl=np.sign(np.diff(s,prepend=s[0])).astype(int)
        sig=np.where(fR==fl,fl,0) if useq else fl
        S[(a,off)]=(df,sig.astype(int),fl,sl)
for name,(parts,be) in V.items():
    res=[]
    for off in [0,15,30]:
        tr=[]
        for a in P:
            df,sig,fl,sl=S[(a,off)]
            tr+=run_split(df,'xau' if a=='xau' else 'btc',sig,fl,sl,parts,be,tag=a)
        t=pd.DataFrame(tr); t=t[(t.t>='2020-01-01')&(t.t<'2026-11-13')].sort_values('tx')
        c=t.R.cumsum(); dd=(c.cummax().clip(lower=0)-c).max()
        y=t.groupby(t.tx.dt.year).R.sum(); s=m_=0
        for x in t.R: s=s+1 if x<=0 else 0; m_=max(m_,s)
        res.append((t.R.sum(),dd,y.min(),100*(t.R>0).mean(),m_))
    r=np.array(res)
    print(f'{name:34s}: tổng {r[:,0].mean():+5.0f}R (thấp {r[:,0].min():+4.0f}) | sụt {r[:,1].mean():4.0f}R | năm tệ {r[:,2].mean():+4.0f}R | thắng {r[:,3].mean():3.0f}% | thua liền {r[:,4].mean():3.0f} | lời/sụt {r[:,0].mean()/r[:,1].mean():.1f}',flush=True)

# Tín hiệu Supertrend 10/3 + từng bộ lọc xác nhận: lọc có làm tín hiệu đúng hơn không (so với mốc, không lợi nhuận).
import sys,os,numpy as np,pandas as pd,chi_bao as cb
from concurrent.futures import ProcessPoolExecutor
SYMS=sorted(f[:-8] for f in os.listdir(f'{cb.ROOT}/m1') if f.endswith('.parquet'))
def mot(args):
    sym,khung=args
    d=cb.doc_ngay(sym) if khung=='D' else cb.gop(cb.doc_m1(sym),int(khung)); d=d[d.volume>0]
    if len(d)<300: return None
    c=d.close; st=cb.lat(cb.supertrend(d)[0]); s=np.sign(st)
    p,mi,adx=cb.dmi(d); m,ms=cb.macd(c); r=cb.rsi(c); on,mom=cb.squeeze(d); au,ad=cb.aroon(d)
    F={'Không lọc':pd.Series(True,d.index),
       'KL ≥ MA20':d.volume>=d.volume.rolling(20).mean(),
       'ADX > 20':adx>20,'ADX > 25':adx>25,
       'Cùng phía EMA 200':np.sign(c-cb.ema(c,200))==s,
       'EMA 50 cùng hướng EMA 200':np.sign(cb.ema(c,50)-cb.ema(c,200))==s,
       'MACD cùng phía tín hiệu':np.sign(m-ms)==s,
       'RSI cùng phía 50':np.sign(r-50)==s,
       'Aroon cùng hướng':np.sign(au-ad)==s,
       'Squeeze động lượng cùng hướng':np.sign(mom)==s,
       'KL ≥ MA20 + ADX > 20':(d.volume>=d.volume.rolling(20).mean())&(adx>20),
       'KL ≥ MA20 + EMA 200':(d.volume>=d.volume.rolling(20).mean())&(np.sign(c-cb.ema(c,200))==s),
       'ADX > 20 + EMA 200':(adx>20)&(np.sign(c-cb.ema(c,200))==s)}
    out=[]; q1,q2=d.index[len(d)//3],d.index[2*len(d)//3]
    for k,f in F.items():
        x=cb.do(d,st.where(f.fillna(False),0))
        if len(x): x['loc']=k; x['nua']=np.select([d.index[x.i.values]<q1,d.index[x.i.values]<q2],[1,2],3); out.append(x)
    a,b=cb.nen_tang(d)
    for z in (a,b): z['loc']='MỐC'; z['nua']=np.select([d.index[z.i.values]<q1,d.index[z.i.values]<q2],[1,2],3)
    return pd.concat(out+[a,b])
if __name__=='__main__':
    khung=sys.argv[1]
    with ProcessPoolExecutor(4) as ex: R=pd.concat([r for r in ex.map(mot,[(s,khung) for s in SYMS]) if r is not None])
    base=R[R['loc']=='MỐC'].groupby(['dir','nua']).dung10.mean()
    rows=[]
    for k,g in R[R['loc']!='MỐC'].groupby('loc'):
        row={'Lọc':k}
        for dr,nm in ((1,'MUA'),(-1,'BÁN')):
            x=g[g.dir==dr]; row[f'{nm} n']=len(x)
            row[f'{nm} đúng10 lệch']=round(100*(x.dung10.mean()-R[(R['loc']=='MỐC')&(R.dir==dr)].dung10.mean()),1)
            row[f'{nm} 3 giai đoạn']='/'.join(f"{100*(x[x.nua==h].dung10.mean()-base[(dr,h)]):+.1f}" for h in (1,2,3))
            row[f'{nm} thuận/nghịch']=round(x.thuan.mean()/x.nghich.mean(),2)
        rows.append(row)
    T=pd.DataFrame(rows).sort_values('MUA đúng10 lệch',ascending=False); T.to_csv(f'ket-qua/loc_{khung}.csv',index=False)
    pd.set_option('display.width',250); print(T.to_string(index=False))

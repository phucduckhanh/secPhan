# So hệ số Supertrend (10, f) – vào lệnh và giữ lệnh theo đường Supertrend. Chỉ đo bằng giá.
import sys,os,numpy as np,pandas as pd,chi_bao as cb
from concurrent.futures import ProcessPoolExecutor
SYMS=sorted(f[:-8] for f in os.listdir(f'{cb.ROOT}/m1') if f.endswith('.parquet'))
FS=(2.0,2.5,3.0,3.5,4.0)
def mot(args):
    sym,khung=args
    d=cb.doc_ngay(sym) if khung=='D' else cb.gop(cb.doc_m1(sym),int(khung)); d=d[d.volume>0]
    if len(d)<300: return []
    c=d.close.values; h=d.high.values; l=d.low.values; a=cb.atr(d).values; out=[]
    q1,q2=d.index[len(d)//3],d.index[2*len(d)//3]
    for f in FS:
        dr,_=cb.supertrend(d,10,f); dr=dr.values
        ent=np.nonzero(np.diff(dr)!=0)[0]+1
        for i in ent:
            if np.isnan(a[i]): continue
            s=int(dr[i]); jA=next((j for j in range(i+1,len(d)) if dr[j]!=s),None)
            if jA is None: continue
            seg=slice(i+1,jA+1); peak=(h[seg].max()-c[i]) if s>0 else (c[i]-l[seg].min())
            got=(c[jA]-c[i])*s
            k=min(i+10,len(d)-1); dung=float(np.sign(c[k]-c[i])==s)
            nh=float(jA-i<=5)
            gd=1 if d.index[i]<q1 else (2 if d.index[i]<q2 else 3)
            out.append({'he_so':f,'chieu':s,'gd':gd,'ket_qua':got/a[i],'giu_nhip':got/peak if peak>0 else np.nan,'tra_lai':(peak-got)/a[i],'so_nen':jA-i,'dung10':dung,'nhieu':nh})
    return out
if __name__=='__main__':
    khung=sys.argv[1]
    with ProcessPoolExecutor(4) as ex: R=pd.DataFrame([r for o in ex.map(mot,[(s,khung) for s in SYMS]) for r in o])
    R.to_parquet(f'ket-qua/he_so_{khung}.parquet')
    nb={'D':None}
    T=R.groupby('he_so').agg(lenh=('chieu','size'),ket_qua=('ket_qua','mean'),tra_lai=('tra_lai','mean'),dung10=('dung10','mean'),nhieu=('nhieu','mean'),so_nen=('so_nen','mean'))
    M=R[R.chieu>0].groupby('he_so').ket_qua.mean().rename('mua_ket_qua')
    G=R.pivot_table(index='he_so',columns='gd',values='ket_qua',aggfunc='mean').round(2); G.columns=[f'gđ{c}' for c in G.columns]
    print(khung); print(T.join(M).join(G).round(3).to_string())

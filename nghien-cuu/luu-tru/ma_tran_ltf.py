# Ma trận: khung xem × khung chốt sớm (1', 2', 3', 5', 15'), nến khung chốt thứ 2 xác nhận + hoãn khi khoẻ (như secPhan 1.1.0).
# So với chỉ theo Supertrend khung xem. Thước đo giá theo ATR(14) khung xem, không tiền.
import os,sys,numpy as np,pandas as pd,chi_bao as cb
from concurrent.futures import ProcessPoolExecutor
from thoat import kh
SYMS=sorted(f[:-8] for f in os.listdir(f'{cb.ROOT}/m1') if f.endswith('.parquet'))
GOC=[5,15,30,45,60,'D']; LTF=[1,2,3,5,15]
def mot(sym):
    m1=cb.doc_m1(sym); m1=m1[m1.volume>0]; out=[]
    L={}
    for p in LTF:
        D=kh(m1,p) if p>1 else m1.assign(tc=m1.index+pd.Timedelta(minutes=1)); D=D[D.volume>0]
        L[p]=(D.tc.values,D.close.values,cb.supertrend(D,10,3.0)[0].values)
    for goc in GOC:
        if goc=='D':
            B=cb.doc_ngay(sym); B=B[B.volume>0].copy(); B.index=pd.DatetimeIndex(B.index).tz_localize(m1.index.tz); B=B[B.index>=m1.index[0].normalize()-pd.Timedelta(days=60)]; B['tc']=B.index+pd.Timedelta(hours=15)
        else: B=kh(m1,goc); B=B[B.volume>0]
        if len(B)<60: continue
        c=B.close.values; h=B.high.values; l=B.low.values; tcB=B.tc.values; a=cb.atr(B).values; dr=cb.supertrend(B,10,3.0)[0].values
        _,mom=cb.squeeze(B); mom=mom.values; vma=B.volume.rolling(20).mean().values; v=B.volume.values
        khoe=np.zeros(len(B),int)
        for i in range(1,len(B)):
            if v[i]>=vma[i] and not np.isnan(mom[i-1]):
                khoe[i]=1 if (mom[i]>0 and mom[i]>mom[i-1]) else (-1 if (mom[i]<0 and mom[i]<mom[i-1]) else 0)
        for i in np.nonzero(np.diff(dr)!=0)[0]+1:
            if np.isnan(a[i]) or pd.Timestamp(tcB[i]).tz_localize(None)<(m1.index[0]+pd.Timedelta(days=1)).tz_localize(None): continue
            s=int(dr[i]); px=c[i]; A=a[i]
            jA=next((j for j in range(i+1,len(B)) if dr[j]!=s),None)
            if jA is None: continue
            gA=(c[jA]-px)*s/A
            mfeA=((h[i+1:jA+1].max()-px) if s>0 else (px-l[i+1:jA+1].min()))/A
            out.append({'khung':str(goc),'chot':'chỉ khung xem','ket_qua':gA,'dung':float(gA>0),'tra_lai':mfeA-gA,'som':0})
            for p,(tc,cl,dd) in L.items():
                if goc!='D' and p>=goc: continue
                k0=np.searchsorted(tc,tcB[i],side='right'); kA=np.searchsorted(tc,tcB[jA],side='right'); hit=None; q=max(k0,1)
                while q<kA-1:
                    if dd[q]!=s and dd[q-1]==s and (cl[q]-px)*s>0 and dd[q+1]!=s:
                        jb=np.searchsorted(tcB,tc[q+1],side='left')-1
                        if not (jb>=i and khoe[jb]==s): hit=q+1; break
                        q+=1
                    q+=1
                if hit is None: g=gA; jx=jA
                else: g=(cl[hit]-px)*s/A; jx=min(np.searchsorted(tcB,tc[hit],side='left'),jA)
                mfe=((h[i+1:max(jx,i+1)+1].max()-px) if s>0 else (px-l[i+1:max(jx,i+1)+1].min()))/A
                out.append({'khung':str(goc),'chot':f"{p}'",'ket_qua':g,'dung':float(g>0),'tra_lai':mfe-g,'som':float(hit is not None)})
    return out
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: R=pd.DataFrame([r for o in ex.map(mot,SYMS) for r in o])
    R.to_parquet('ket-qua/ma_tran_ltf.parquet')
    T=R.groupby(['khung','chot']).agg(lenh=('dung','size'),dung=('dung','mean'),ket_qua=('ket_qua','mean'),tra_lai=('tra_lai','mean'),som=('som','mean'))
    pd.set_option('display.width',200); print(T.round(3).to_string())

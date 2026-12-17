# So các cách thoát lệnh (chỉ theo giá, không tiền). Vào lệnh: Supertrend 10/3 khung gốc đổi chiều.
# Thước đo: % nhịp giữ được, trả lại (ATR), tỉ lệ chốt non (sau khi thoát giá đi tiếp +1 ATR trước khi về -1 ATR), số nến giữ.
import sys,os,numpy as np,pandas as pd,chi_bao as cb
from concurrent.futures import ProcessPoolExecutor
SYMS=sorted(f[:-8] for f in os.listdir(f'{cb.ROOT}/m1') if f.endswith('.parquet'))
def kh(m1,p):
    d=cb.gop(m1,p) if p>1 else m1.copy()
    # thời điểm đóng nến = thời điểm nến 1' cuối của nó + 1 phút
    t=m1.index; pos=np.searchsorted(t, d.index, side='left'); nxt=np.r_[pos[1:],len(t)]
    d['tc']=t[nxt-1]+pd.Timedelta(minutes=1); return d
def mot(args):
    sym,goc,duoi_ds=args
    if goc=='D':
        B=cb.doc_ngay(sym); B=B[B.volume>0].copy(); B['tc']=B.index; m1=None
    else:
        m1=cb.doc_m1(sym); m1=m1[m1.volume>0]; B=kh(m1,goc); B=B[B.volume>0]
    if len(B)<200: return []
    a=cb.atr(B).values; dr,line=cb.supertrend(B); dr=dr.values; c=B.close.values; h=B.high.values; l=B.low.values
    # các đường thoát khung gốc
    hh22=B.high.rolling(22).max().values; ll22=B.low.rolling(22).min().values; a22=cb.atr(B,22).values
    sdr,_=cb.psar(B); sdr=sdr.values; e20=cb.ema(B.close,20).values
    sw_lo=B.low.rolling(5).min().shift().values; sw_hi=B.high.rolling(5).max().shift().values
    L={}
    for p in duoi_ds:
        D=kh(m1,p); D=D[D.volume>0]; L[p]=(D.tc.values,D.close.values,cb.supertrend(D)[0].values)
    tcB=B.tc.values; out=[]
    ent=np.nonzero(np.diff(dr)!=0)[0]+1
    for i in ent:
        if np.isnan(a[i]) or i+3>=len(B): continue
        s=int(dr[i]); px=c[i]; A=a[i]
        # A: Supertrend khung gốc đổi chiều (mốc / SL dời)
        jA=next((j for j in range(i+1,len(B)) if dr[j]!=s),None)
        if jA is None: continue
        ex={}
        ex['Supertrend 10/3 (khung gốc)']=(jA,c[jA],tcB[jA])
        # Chandelier 22/3
        best=h[i] if s>0 else l[i]; j2=None
        for j in range(i+1,len(B)):
            best=max(best,h[j]) if s>0 else min(best,l[j]); st=best-3*a22[j] if s>0 else best+3*a22[j]
            if (s>0 and c[j]<st) or (s<0 and c[j]>st) or j==jA: j2=j; break
        ex['Chandelier 22/3']=(j2,c[j2],tcB[j2])
        j3=next((j for j in range(i+1,len(B)) if sdr[j]!=s or j>=jA),jA); ex['SAR 0.02/0.2']=(j3,c[j3],tcB[j3])
        j4=next((j for j in range(i+1,len(B)) if (s>0 and c[j]<e20[j]) or (s<0 and c[j]>e20[j]) or j>=jA),jA); ex['Đóng qua EMA 20']=(j4,c[j4],tcB[j4])
        j5=next((j for j in range(i+1,len(B)) if (s>0 and c[j]<sw_lo[j]) or (s<0 and c[j]>sw_hi[j]) or j>=jA),jA); ex['Đáy/đỉnh 5 nến']=(j5,c[j5],tcB[j5])
        # khung dưới: khi đang có lời, Supertrend khung dưới đổi chiều, chờ k nến xác nhận; không thì SL = A
        t0=tcB[i]; tA=tcB[jA]
        for p,(tc,cl,dd) in L.items():
            k0=np.searchsorted(tc,t0,side='right'); kA=np.searchsorted(tc,tA,side='right')
            for k in (0,1,2):
                hit=None; q=k0
                while q<kA:
                    if dd[q]!=s and dd[q-1]==s and (cl[q]-px)*s>0:
                        qq=q+k
                        if qq<kA and all(dd[q:qq+1]!=s): hit=qq; break
                    q+=1
                if hit is None: ex[f"Khung {p}' chờ {k} nến"]=(jA,c[jA],tcB[jA])
                else:
                    jb=np.searchsorted(tcB,tc[hit],side='left'); ex[f"Khung {p}' chờ {k} nến"]=(min(jb,jA),cl[hit],tc[hit])
        jmax=max(v[0] for v in ex.values())
        for nm,(j,xp,tx) in ex.items():
            seg_h=h[i+1:max(jA,j)+1]; seg_l=l[i+1:max(jA,j)+1]
            peak=(seg_h.max()-px) if s>0 else (px-seg_l.min())
            pk_ex=(h[i+1:j+1].max()-px if s>0 else px-l[i+1:j+1].min()) if j>i else 0
            got=(xp-px)*s
            # chốt non: sau khi thoát, giá đi tiếp +1 ATR trước khi về -1 ATR (xét tối đa 30 nến gốc)
            non=0.0; fut_h=h[j+1:j+31]; fut_l=l[j+1:j+31]
            for fh,fl in zip(fut_h,fut_l):
                up=(fh-xp)*s>=A if s>0 else (xp-fl)>=A; dn=(xp-fl)>=A if s>0 else (fh-xp)>=A
                if up and not dn: non=1.0; break
                if dn: break
            out.append({'nam':pd.Timestamp(tcB[i]).year,'ma':sym,'chieu':s,'cach':nm,'giu_nhip':got/peak if peak>0 else np.nan,'tra_lai':(pk_ex-got)/A,'ket_qua_atr':got/A,'chot_non':non,'so_nen':j-i})
    return out
if __name__=='__main__':
    goc=sys.argv[1]; goc=goc if goc=='D' else int(goc); duoi=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else []
    with ProcessPoolExecutor(4) as ex: R=pd.DataFrame([r for o in ex.map(mot,[(s,goc,duoi) for s in SYMS]) for r in o])
    os.makedirs('ket-qua',exist_ok=True); R.to_parquet(f'ket-qua/thoat_{goc}.parquet')
    T=R.groupby('cach').agg(lenh=('ma','size'),giu_nhip=('giu_nhip','median'),giu_tb=('giu_nhip','mean'),tra_lai=('tra_lai','mean'),ket_qua=('ket_qua_atr','mean'),chot_non=('chot_non','mean'),so_nen=('so_nen','mean'))
    T2=R[R.chieu>0].groupby('cach').agg(mua_ket_qua=('ket_qua_atr','mean'),mua_chot_non=('chot_non','mean'))
    pd.set_option('display.width',250); print(T.join(T2).sort_values('ket_qua',ascending=False).round(3).to_string())

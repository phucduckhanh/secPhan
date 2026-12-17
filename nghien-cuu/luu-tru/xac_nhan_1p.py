# Kiểm chứng chốt lãi sớm theo khung 1' (nến 1' thứ 2 xác nhận) so với chỉ theo Supertrend(10,3) của chính khung đang xem.
# Vào lệnh: Supertrend(10,3) khung xem đổi chiều. Chỉ thước đo giá (ATR(14) khung xem), không tiền.
# Cách thoát:
#   A  Chỉ Supertrend khung xem (đóng nến qua đường)
#   B  1' nến 1: đang lời, Supertrend(10,3) khung 1' đổi chiều → thoát ngay ở giá đóng nến 1' đó
#   C  1' nến 2: như B nhưng nến 1' thứ 2 vẫn ngược mới thoát (quay lại thì huỷ)
#   D  1' nến 2 + hoãn khi nến khung xem trước đó khoẻ (động lượng Squeeze cùng hướng, mạnh lên, KL ≥ MA20)  = secPhan 1.1.0
# Với các lệnh mà B/C/D thoát sớm: so giá thoát sớm với giá thoát của A (lợi hơn bao nhiêu ATR, % lần lợi hơn),
# và "báo đúng" = sau khi thoát giá đi ngược ≥ 1 ATR trước khi đi tiếp thuận ≥ 1 ATR (trong 30 nến khung xem).
import os,numpy as np,pandas as pd,chi_bao as cb
from concurrent.futures import ProcessPoolExecutor
from thoat import kh
SYMS=sorted(f[:-8] for f in os.listdir(f'{cb.ROOT}/m1') if f.endswith('.parquet'))

def mot(args):
    sym,goc=args
    m1=cb.doc_m1(sym); m1=m1[m1.volume>0]
    if goc=='D':
        B=cb.doc_ngay(sym); B=B[B.volume>0].copy(); B.index=pd.DatetimeIndex(B.index).tz_localize(m1.index.tz)
        B['tc']=B.index+pd.Timedelta(hours=15)
    else:
        B=kh(m1,goc); B=B[B.volume>0]
    if len(B)<60: return []
    c=B.close.values; h=B.high.values; l=B.low.values; tcB=B.tc.values; a=cb.atr(B).values
    dr=cb.supertrend(B,10,3.0)[0].values
    _,mom=cb.squeeze(B); mom=mom.values; vma=B.volume.rolling(20).mean().values; v=B.volume.values
    khoe=np.zeros(len(B),int)
    for i in range(1,len(B)):
        if v[i]>=vma[i] and not np.isnan(mom[i-1]):
            khoe[i]=1 if (mom[i]>0 and mom[i]>mom[i-1]) else (-1 if (mom[i]<0 and mom[i]<mom[i-1]) else 0)
    D1=m1.copy(); tc1=(D1.index+pd.Timedelta(minutes=1)).values; c1=D1.close.values; d1=cb.supertrend(D1,10,3.0)[0].values
    out=[]
    def kq(i,s,j,xp):
        A=a[i]; px=c[i]; jj=max(j,i+1)
        mfe=(h[i+1:jj+1].max()-px) if s>0 else (px-l[i+1:jj+1].min())
        sau=0.0  # 1 = sau khi thoát giá đi tiếp thuận ≥1 ATR trước (thoát non); 0 = đi ngược ≥1 ATR trước hoặc không rõ
        dung=np.nan
        for fh,fl in zip(h[j+1:j+31],l[j+1:j+31]):
            up=(fh-xp)>=A if s>0 else (xp-fl)>=A; dn=(xp-fl)>=A if s>0 else (fh-xp)>=A
            if up and not dn: dung=0.0; break
            if dn: dung=1.0; break
        return (xp-px)*s/A, mfe/A, dung
    for i in np.nonzero(np.diff(dr)!=0)[0]+1:
        if np.isnan(a[i]): continue
        s=int(dr[i]); px=c[i]
        jA=next((j for j in range(i+1,len(B)) if dr[j]!=s),None)
        if jA is None: continue
        resA=kq(i,s,jA,c[jA])
        k0=np.searchsorted(tc1,tcB[i],side='right'); kA=np.searchsorted(tc1,tcB[jA],side='right')
        for ten,cho,hoan in (('B 1\' nến 1',0,False),('C 1\' nến 2',1,False),('D 1\' nến 2 + hoãn (1.1.0)',1,True)):
            hit=None; q=max(k0,1)
            while q<kA-cho:
                if d1[q]!=s and d1[q-1]==s and (c1[q]-px)*s>0 and all(d1[q:q+cho+1]!=s):
                    qq=q+cho; jb=np.searchsorted(tcB,tc1[qq],side='left')-1
                    if not (hoan and jb>=i and khoe[jb]==s): hit=qq; break
                    q=qq   # bị hoãn: chờ lần đảo chiều 1' sau
                q+=1
            if hit is None:
                r=resA; som=False; jx=jA
            else:
                jx=min(np.searchsorted(tcB,tc1[hit],side='left'),jA); r=kq(i,s,jx,c1[hit]); som=True
            out.append({'khung':str(goc),'cach':ten,'som':som,'ket_qua':r[0],'dung_huong':float(r[0]>0),'tra_lai':r[1]-r[0],
                        'bao_dung':r[2],'loi_hon_A':r[0]-resA[0],'so_nen':jx-i})
        out.append({'khung':str(goc),'cach':'A chỉ Supertrend khung xem','som':False,'ket_qua':resA[0],'dung_huong':float(resA[0]>0),
                    'tra_lai':resA[1]-resA[0],'bao_dung':resA[2],'loi_hon_A':0.0,'so_nen':jA-i})
    return out

if __name__=='__main__':
    res=[]
    for goc in (5,15,45,'D'):
        with ProcessPoolExecutor(4) as ex: res+= [r for o in ex.map(mot,[(s,goc) for s in SYMS]) for r in o]
    R=pd.DataFrame(res); R.to_parquet('ket-qua/xac_nhan_1p.parquet')
    pd.set_option('display.width',250)
    T=R.groupby(['khung','cach']).agg(lenh=('cach','size'),dung_huong=('dung_huong','mean'),ket_qua=('ket_qua','mean'),
        tra_lai=('tra_lai','mean'),so_nen=('so_nen','mean'),ty_le_som=('som','mean'))
    print('== Toàn bộ lệnh =='); print(T.round(3).to_string())
    S=R[R.som].groupby(['khung','cach']).agg(lan_thoat_som=('cach','size'),bao_dung=('bao_dung','mean'),
        loi_hon_TB=('loi_hon_A','mean'),loi_hon_TV=('loi_hon_A','median'),pct_loi_hon=('loi_hon_A',lambda x:(x>0).mean()))
    print('\n== Chỉ các lần thoát sớm theo 1\' (so với giữ tới khi Supertrend khung xem đổi chiều) =='); print(S.round(3).to_string())

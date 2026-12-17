# So sánh secPhan 3.5.0 (mặc định, không lọc khung trên) với secPhan 1.1.0 trên dữ liệu VN – chỉ thước đo giá, không tiền/phí/vốn.
# 3.5.0: Supertrend(10, hệ số 4 nếu khung < 30', còn lại 3) khung đang xem; vào khi đổi chiều; thoát khi đổi chiều HOẶC chạm SL cứng giá vào ∓ 2×ATR(14).
# 1.1.0: Supertrend(10,3); thoát khi đổi chiều; khi đang lời: Supertrend(10,3) khung 1' đổi chiều, nến 1' thứ 2 vẫn ngược → thoát ở giá đóng nến đó,
#        trừ khi nến khung gốc trước đó "khoẻ" (động lượng Squeeze cùng hướng và mạnh lên, khối lượng ≥ MA20) thì hoãn.
# Thước đo: số lệnh, % lệnh đúng hướng, kết quả (ATR), giữ được bao nhiêu % nhịp, trả lại (ATR), chốt non, số nến giữ.
import sys,os,numpy as np,pandas as pd,chi_bao as cb
from concurrent.futures import ProcessPoolExecutor
from thoat import kh
SYMS=sorted(f[:-8] for f in os.listdir(f'{cb.ROOT}/m1') if f.endswith('.parquet'))

def mot(args):
    sym,goc=args
    m1=cb.doc_m1(sym); m1=m1[m1.volume>0]
    if goc=='D':
        B=cb.doc_ngay(sym); B=B[(B.volume>0)&(B.index>=pd.Timestamp('2025-06-01',tz=B.index.tz))].copy()
        B['tc']=B.index+pd.Timedelta(hours=15)  # đóng phiên
    else:
        B=kh(m1,goc); B=B[B.volume>0]
    if len(B)<80: return []
    c=B.close.values; h=B.high.values; l=B.low.values; tcB=B.tc.values
    a14=cb.atr(B).values
    f35=4.0 if (goc!='D' and goc<30) else 3.0
    d35=cb.supertrend(B,10,f35)[0].values
    d11=cb.supertrend(B,10,3.0)[0].values
    _,mom=cb.squeeze(B); mom=mom.values; vma=B.volume.rolling(20).mean().values; v=B.volume.values
    khoe=np.zeros(len(B),int)
    for i in range(1,len(B)):
        if v[i]>=vma[i] and not np.isnan(mom[i-1]):
            if mom[i]>0 and mom[i]>mom[i-1]: khoe[i]=1
            elif mom[i]<0 and mom[i]<mom[i-1]: khoe[i]=-1
    D1=m1.copy(); D1['tc']=D1.index+pd.Timedelta(minutes=1)
    tc1=D1.tc.values; c1=D1.close.values; d1=cb.supertrend(D1,10,3.0)[0].values
    out=[]
    def ghi(ban,i,s,j,xp,ly):
        A=a14[i]; px=c[i]
        jj=max(j,i+1); seg_h=h[i+1:jj+1]; seg_l=l[i+1:jj+1]
        mfe=(seg_h.max()-px if s>0 else px-seg_l.min()) if len(seg_h) else 0
        mae=(px-seg_l.min() if s>0 else seg_h.max()-px) if len(seg_h) else 0
        got=(xp-px)*s
        non=0.0
        for fh,fl in zip(h[j+1:j+31],l[j+1:j+31]):
            up=(fh-xp)>=A if s>0 else (xp-fl)>=A; dn=(xp-fl)>=A if s>0 else (fh-xp)>=A
            if up and not dn: non=1.0; break
            if dn: break
        out.append({'ban':ban,'ma':sym,'chieu':s,'ket_qua':got/A,'dung':float(got>0),'giu_nhip':got/mfe if mfe>0 else np.nan,
                    'tra_lai':(mfe-got)/A,'mae':mae/A,'chot_non':non,'so_nen':j-i,'ly_do':ly})
    # ---- 3.5.0
    for i in np.nonzero(np.diff(d35)!=0)[0]+1:
        if np.isnan(a14[i]): continue
        s=int(d35[i]); px=c[i]; sl=px-s*2*a14[i]; r=None
        for j in range(i+1,len(B)):
            if (s>0 and l[j]<=sl) or (s<0 and h[j]>=sl): r=(j,sl,'SL 2 ATR'); break
            if d35[j]!=s: r=(j,c[j],'Supertrend đổi chiều'); break
        if r: ghi('3.5.0',i,s,*r)
    # ---- 1.1.0 (có và không có luật hoãn khi khoẻ)
    for hoan in (True,False):
        ban='1.1.0' if hoan else '1.1.0 không hoãn'
        for i in np.nonzero(np.diff(d11)!=0)[0]+1:
            if np.isnan(a14[i]): continue
            s=int(d11[i]); px=c[i]
            jA=next((j for j in range(i+1,len(B)) if d11[j]!=s),None)
            if jA is None: continue
            k0=np.searchsorted(tc1,tcB[i],side='right'); kA=np.searchsorted(tc1,tcB[jA],side='right'); hit=None
            q=max(k0,1)
            while q<kA-1:
                if d1[q]!=s and d1[q-1]==s and (c1[q]-px)*s>0 and d1[q+1]!=s:
                    jb=np.searchsorted(tcB,tc1[q+1],side='left')-1   # nến gốc đã đóng gần nhất
                    if not (hoan and jb>=i and khoe[jb]==s):
                        hit=q+1; break
                q+=1
            if hit is None: ghi(ban,i,s,jA,c[jA],'Supertrend đổi chiều')
            else:
                jb=min(np.searchsorted(tcB,tc1[hit],side='left'),jA); ghi(ban,i,s,jb,c1[hit],"khung 1' nến 2")
    return out

if __name__=='__main__':
    res=[]
    for goc in (5,15,45,'D'):
        with ProcessPoolExecutor(4) as ex: R=pd.DataFrame([r for o in ex.map(mot,[(s,goc) for s in SYMS]) for r in o])
        R['khung']=str(goc); res.append(R)
    R=pd.concat(res); os.makedirs('ket-qua',exist_ok=True); R.to_parquet('ket-qua/so_sanh_350_110.parquet')
    T=R.groupby(['khung','ban']).agg(lenh=('ma','size'),dung=('dung','mean'),ket_qua=('ket_qua','mean'),ket_qua_tv=('ket_qua','median'),
        giu_nhip=('giu_nhip','median'),tra_lai=('tra_lai','mean'),mae=('mae','mean'),chot_non=('chot_non','mean'),so_nen=('so_nen','mean'))
    pd.set_option('display.width',250); print(T.round(3).to_string())
    print(R.groupby(['khung','ban']).ly_do.value_counts(normalize=True).round(2).to_string())

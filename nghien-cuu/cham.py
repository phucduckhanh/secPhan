# Chấm từng tín hiệu trên nhiều mã, gộp lại; so với mốc "vào bất kỳ nến nào". Không dùng lợi nhuận.
import sys,os,numpy as np,pandas as pd,chi_bao as cb
from concurrent.futures import ProcessPoolExecutor
SYMS=sorted(f[:-8] for f in os.listdir(f'{cb.ROOT}/m1') if f.endswith('.parquet'))
def mot_ma(args):
    sym,khung=args
    d=cb.doc_ngay(sym) if khung=='D' else cb.gop(cb.doc_m1(sym),int(khung))
    d=d[d.volume>0]
    if len(d)<300: return None
    S=cb.tin_hieu(d); out=[]
    q1,q2=d.index[len(d)//3],d.index[2*len(d)//3]
    for k,v in S.items():
        r=cb.do(d,v)
        if len(r): r['cong_cu']=k; r['ma']=sym; r['nua']=np.select([d.index[r.i.values]<q1,d.index[r.i.values]<q2],[1,2],3); out.append(r)
    a,b=cb.nen_tang(d); a['cong_cu']='MỐC'; b['cong_cu']='MỐC'
    for z in (a,b): z['ma']=sym; z['nua']=np.select([d.index[z.i.values]<q1,d.index[z.i.values]<q2],[1,2],3)
    out+= [a,b]
    return pd.concat(out),len(d)
def chay(khung,syms=SYMS):
    with ProcessPoolExecutor(4) as ex: res=[r for r in ex.map(mot_ma,[(s,khung) for s in syms]) if r is not None]
    R=pd.concat([r[0] for r in res]); nbar=sum(r[1] for r in res)
    return R,nbar
def bang(R,nbar):
    base=R[R.cong_cu=='MỐC'].groupby('dir')[['dung5','dung10','dung20','thuan','nghich']].mean()
    rows=[]
    for k,g in R[R.cong_cu!='MỐC'].groupby('cong_cu'):
        row={'Công cụ':k,'Số tín hiệu':len(g),'Tín hiệu/100 nến':round(100*len(g)/nbar,2),'Nhiễu %':round(100*g.nhieu.mean(),1)}
        for dr,nm in ((1,'MUA'),(-1,'BÁN')):
            x=g[g.dir==dr]
            if len(x)<20: continue
            row[f'{nm} n']=len(x)
            for h in (5,10,20): row[f'{nm} đúng{h} lệch']=round(100*(x[f'dung{h}'].mean()-base.loc[dr,f'dung{h}']),1)
            row[f'{nm} thuận/nghịch']=round(x.thuan.mean()/max(x.nghich.mean(),1e-9),2)
            row[f'{nm} mốc thuận/nghịch']=round(base.loc[dr,'thuan']/base.loc[dr,'nghich'],2)
            row[f'{nm} đúng10 3 giai đoạn']='/'.join(f"{100*(x[x.nua==h].dung10.mean()-R[(R.cong_cu=='MỐC')&(R.dir==dr)&(R.nua==h)].dung10.mean()):+.1f}" for h in (1,2,3))
        rows.append(row)
    T=pd.DataFrame(rows); return T,base
if __name__=='__main__':
    khung=sys.argv[1]; R,n=chay(khung); T,base=bang(R,n)
    os.makedirs('ket-qua',exist_ok=True); T.to_csv(f'ket-qua/cham_{khung}.csv',index=False); R.to_parquet(f'ket-qua/tho_{khung}.parquet')
    pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
    print('nến:',n); print(base.round(3)); print(T.sort_values('MUA đúng10 lệch',ascending=False).to_string(index=False))

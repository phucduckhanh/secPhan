from s26 import *
if __name__=='__main__':
    with mp.Pool(4) as p: out=p.map(job,[(a,R) for a in ['xau','btc'] for R in [60,120,180,240]])
    d=pd.DataFrame([r for o in out for r in o]); d['minS']=d[['IS','OOS']].min(axis=1)
    for a in ['xau','btc']:
        for Rm in [60,120,180,240]:
            g=d[(d.a==a)&(d.Rm==Rm)].sort_values('minS',ascending=False).iloc[0]
            r=s16.sim(g.tr,0.01,maxpos=12)
            print(f'{a} QC {Rm//60}h: {100*r["cagr"]:.1f}%/năm sụt {100*r["dd"]:.1f}% năm tệ {100*r["worst_year"]:.1f}%',flush=True)

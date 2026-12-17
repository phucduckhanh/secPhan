# s43: chia mức rủi ro theo mã trong rổ 5 mã (vàng, BTC, ETH, SOL, ADA), tối đa 5 lệnh
exec(open('s41.py').read().split("for a,tr in T.items()")[0])
import itertools
K=['xau','btc','eth','solusdt','adausdt']
old=s16.asset_of
s16.asset_of=lambda tag: tag if tag in K else old(tag)
for k in K: s16.LEV[k]=s16.LEV['stk']
tr=sum([T[k] for k in K],[])
res=[]
for ws in itertools.product([0.5,1,1.5],repeat=5):
    r=s16.sim(tr,0.01,start='2020-01-01',end='2026-11-12',maxpos=5,w=dict(zip(K,ws)))
    res.append((ws,r['cagr'],r['dd']))
df=pd.DataFrame(res,columns=['w','cagr','dd']); df['ratio']=df.cagr/df.dd
print('đều 1%:',df[df.w==(1,1,1,1,1)].round(3).to_string(index=False))
print('--- lời cao nhất với sụt ≤ 50%'); print(df[df.dd<=0.5].sort_values('cagr',ascending=False).head(8).round(3).to_string(index=False))
print('--- lời/sụt tốt nhất'); print(df.sort_values('ratio',ascending=False).head(8).round(3).to_string(index=False))

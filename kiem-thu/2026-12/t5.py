from alt import *
m15,h1,h4,d1=load('m15'),load('h1'),load('h4'),load('d1')
hc=htf_map(h1,h4,'close'); he=htf_map(h1,h4.assign(e=ema(h4.close,50)),'e')
dc=htf_map(h1,d1,'close'); de=htf_map(h1,d1.assign(e=ema(d1.close,50)),'e')
s1,l1=secphan(h1,d1,extra_buy=(hc>he)&(dc>de),extra_sell=(hc<he)&(dc<de))
s4,l4=secphan(h4,d1)
for cost in (0.3,0.8):
  a=run(h1,s1,l1,mode='trail',trailatr=3,cost=cost); b=run(h4,s4,l4,mode='trail',trailatr=3,cost=cost)
  print('cost',cost); print(split(a,'H1 lọc')); print(split(b,'H4'))
  c=pd.concat([a.assign(k='H1'),b.assign(k='H4')]).sort_values('t').reset_index(drop=True)
  print(split(c,'GỘP H1+H4'))
  print(peryear(a)); print(peryear(b)); print(peryear(c))
a=run(h1,s1,l1,mode='trail',trailatr=3); b=run(h4,s4,l4,mode='trail',trailatr=3)
c=pd.concat([a,b]).sort_values('t')
# longest losing streak, bars held
for n,x in [('H1',a),('H4',b),('gộp',c)]:
    L=(x.R<0).astype(int); s=(L.groupby((L!=L.shift()).cumsum()).cumsum()).max()
    print(n,'chuỗi thua dài nhất',s,'giữ TB (nến)',round(x.bars.mean(),1),'R lớn nhất',round(x.R.max(),1),'tháng âm %',round(100*(x.set_index('t').R.resample('ME').sum()<0).mean()))

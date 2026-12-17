from strat import *
m15,h1,h4,d1=load('m15'),load('h1'),load('h4'),load('d1')
for name,df,ht in [('M15',m15,h1),('H1',h1,h4),('H4',h4,d1)]:
    sig,sld=secphan(df,ht)
    t=run(df,sig,sld)
    print(split(t,'secPhan '+name))
    tb=t[t.d==1]; ts=t[t.d==-1]
    print(stats(tb,'  chỉ MUA')); print(stats(ts,'  chỉ BÁN'))
    if name=='M15': print(peryear(t))

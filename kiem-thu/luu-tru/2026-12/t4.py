from alt import *
m15,h1,h4,d1=load('m15'),load('h1'),load('h4'),load('d1')
print('=== M15/H1 với bộ lọc khung lớn mạnh hơn')
for name,df in [('M15',m15),('H1',h1)]:
    hc=htf_map(df,h4,'close'); he=htf_map(df,h4.assign(e=ema(h4.close,50)),'e')
    dc=htf_map(df,d1,'close'); de=htf_map(df,d1.assign(e=ema(d1.close,50)),'e')
    E=htf_map(df,h4.assign(x=er(h4.close,20)),'x')
    for lab,fb,fs in [('H4+D1 cùng hướng',(hc>he)&(dc>de),(hc<he)&(dc<de)),
                      ('H4 ER>0.3',(hc>he)&(E>0.3),(hc<he)&(E>0.3)),
                      ('H4+D1+ER>0.3',(hc>he)&(dc>de)&(E>0.3),(hc<he)&(dc<de)&(E>0.3))]:
        sig,sld=secphan(df,h4 if name=='M15' else d1,extra_buy=fb,extra_sell=fs)
        print(split(run(df,sig,sld),f'{name} {lab}'))
        print(split(run(df,sig,sld,mode='trail',trailatr=3),f'{name} {lab} trail3'))
print('=== H4 biến thể')
dc=htf_map(h4,d1,'close'); 
for lab,kw in [('gốc',{}),('không DMI',dict(use_dmi=False)),('điểm>=50',dict(minscore=50)),('điểm>=70',dict(minscore=70)),('SLmin1.0',dict(slmin=1.0)),('SLmin1.5',dict(slmin=1.5)),('đệm0.5',dict(buf=0.5)),('chỉ MUA',dict(allow_sell=False))]:
    sig,sld=secphan(h4,d1,**kw)
    print(split(run(h4,sig,sld),'H4 '+lab)); print(split(run(h4,sig,sld,mode='trail',trailatr=3),'H4 '+lab+' trail3'))

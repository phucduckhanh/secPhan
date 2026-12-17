import json,time,urllib.request,pandas as pd,sys
syms="VCB CTG VPL MBB HPG STB ACB VNM MSN FPT SSI SHB BVH VIX EIB REE HCM KBC GMD VND SBT HAG PVD KDH KDC LGC DXG DPM DHG".split()
now=int(time.time())
def get(u):
    for k in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30))
        except Exception as e: time.sleep(2)
    return {}
for s in syms:
    fr=[]
    for d in range(400,0,-10):
        f=now-86400*d; t=f+86400*10
        j=get(f"https://dchart-api.vndirect.com.vn/dchart/history?resolution=1&symbol={s}&from={f}&to={t}")
        if j.get('t'): fr.append(pd.DataFrame({k:j[k] for k in 'tohlcv'}))
    df=pd.concat(fr).drop_duplicates('t').sort_values('t')
    df.index=pd.to_datetime(df.t,unit='s').dt.tz_localize('UTC').dt.tz_convert('Asia/Ho_Chi_Minh')
    df=df.rename(columns=dict(o='open',h='high',l='low',c='close',v='volume'))[['open','high','low','close','volume']]
    df.to_parquet(f'/home/user/vnd/m1/{s}.parquet'); print(s,len(df),df.index[0],df.index[-1],flush=True)

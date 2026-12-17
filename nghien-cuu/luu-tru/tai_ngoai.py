# Tải nến 1' NGOÀI VN chỉ để kiểm nghiệm (không lưu vào kho, không lưu project): /home/claude/du-lieu-ngoai/<MA>.parquet
# Crypto: data.binance.vision (zip tháng/ngày). Vàng, cổ phiếu Mỹ: datafeed.dukascopy.com (bi5 nến phút theo ngày, giá BID).
import io,os,sys,lzma,struct,zipfile,datetime as dt,urllib.request,pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor
OUT='/home/claude/du-lieu-ngoai'; os.makedirs(OUT,exist_ok=True)
D0=dt.date(2026,1,1); D1=dt.date(2026,12,10)
CRYPTO=['BTCUSDT','ETHUSDT','SOLUSDT','EURUSDT']   # EURUSDT: ngoại tệ thay khi dukascopy chặn
DUKA={'XAUUSD':1000,'XAGUSD':1000,'AAPLUSUSD':1000,'NVDAUSUSD':1000,'TSLAUSUSD':1000,'MSFTUSUSD':1000,'AMZNUSUSD':1000,
      'EURUSD':100000,'GBPUSD':100000,'USDJPY':1000,'AUDUSD':100000}
def get(u):
    import time
    for k in range(3):
        try:
            with urllib.request.urlopen(u,timeout=60) as r: return r.read()
        except urllib.error.HTTPError as e:
            if e.code==404: return b''
            time.sleep(2*(k+1))   # 429 dukascopy: chờ rồi thử lại
        except Exception: time.sleep(2)
    print('  lỗi tải',u,file=sys.stderr); return None
def binance(sym):
    parts=[]; m=dt.date(D0.year,D0.month,1)
    urls=[]
    while m<=D1.replace(day=1):
        urls.append(f'https://data.binance.vision/data/spot/monthly/klines/{sym}/1m/{sym}-1m-{m:%Y-%m}.zip'); m=(m+dt.timedelta(days=32)).replace(day=1)
    def one(u):
        b=get(u)
        if not b and '/monthly/' in u:   # tháng chưa đóng: lấy theo ngày
            y,mo=map(int,u[-11:-4].split('-')); out=[]
            d=dt.date(y,mo,1)
            while d.month==mo and d<=D1:
                bb=get(f'https://data.binance.vision/data/spot/daily/klines/{sym}/1m/{sym}-1m-{d:%Y-%m-%d}.zip')
                if bb: out.append(rd(bb))
                d+=dt.timedelta(days=1)
            return pd.concat(out) if out else None
        return rd(b) if b else None
    def rd(b):
        z=zipfile.ZipFile(io.BytesIO(b)); x=pd.read_csv(z.open(z.namelist()[0]),header=None,usecols=range(6))
        x.columns=['t','open','high','low','close','volume']; t=x.t.astype('int64'); t=np.where(t>1e14,t//1000,t)
        x.index=pd.to_datetime(t,unit='ms',utc=True); return x.drop(columns='t')
    with ThreadPoolExecutor(6) as ex: parts=[p for p in ex.map(one,urls) if p is not None]
    return pd.concat(parts)
def duka(sym,pt):
    days=[D0+dt.timedelta(days=i) for i in range((D1-D0).days+1)]
    C=f'{OUT}/cache/{sym}'; os.makedirs(C,exist_ok=True)
    def one(d):
        f=f'{C}/{d}.bi5'
        if os.path.exists(f): b=open(f,'rb').read()
        else:
            b=get(f'https://datafeed.dukascopy.com/datafeed/{sym}/{d.year}/{d.month-1:02d}/{d.day:02d}/BID_candles_min_1.bi5')
            if b is None: return None
            open(f,'wb').write(b)   # lưu tạm từng ngày để tải lại không mất phần đã có
        if not b: return None
        try: raw=lzma.decompress(b)
        except Exception: return None
        n=len(raw)//24; a=np.frombuffer(raw[:n*24],dtype='>i4').reshape(n,6)
        v=np.frombuffer(raw[:n*24],dtype='>f4').reshape(n,6)[:,5].astype('float64')
        base=pd.Timestamp(d,tz='UTC'); x=pd.DataFrame({'open':a[:,1]/pt,'close':a[:,2]/pt,'low':a[:,3]/pt,'high':a[:,4]/pt,'volume':v},index=base+pd.to_timedelta(a[:,0],unit='s'))
        return x[x.volume>0]
    with ThreadPoolExecutor(1) as ex: parts=[p for p in ex.map(one,days) if p is not None and len(p)]
    return pd.concat(parts)[['open','high','low','close','volume']]
if __name__=='__main__':
    ds=sys.argv[1:] or CRYPTO+list(DUKA)
    for s in ds:
        x=binance(s) if s in CRYPTO else duka(s,DUKA[s])
        x=x[~x.index.duplicated()].sort_index().astype(float); x.to_parquet(f'{OUT}/{s}.parquet')
        print(s,len(x),x.index[0],x.index[-1],round(x.close.iloc[-1],2),flush=True)

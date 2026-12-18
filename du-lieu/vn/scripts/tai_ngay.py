# Tải nến NGÀY cổ phiếu VN nhiều năm (Entrade/DNSE, dự phòng VNDirect). Chạy được nhiều lần (ghi đè, bỏ trùng).
# Lưu (kho: du-lieu/vn/): du-lieu-vn/ngay/MÃ.parquet (open, high, low, close, volume; giá nghìn đồng, đã điều chỉnh theo nguồn).
import json,subprocess,time,os,datetime as dt
import pandas as pd
ROOT='/mnt/project-files/secphan/du-lieu-vn'
os.makedirs(f'{ROOT}/ngay',exist_ok=True)
SYMS=sorted(f[:-8] for f in os.listdir(f'{ROOT}/m1') if f.endswith('.parquet'))
def curl(u): return subprocess.run(['curl','-s','--compressed','-A','Mozilla/5.0','--max-time','60',u],capture_output=True,text=True).stdout
def frame(d):
    if not d or not d.get('t'): return None
    x=pd.DataFrame({'open':d['o'],'high':d['h'],'low':d['l'],'close':d['c'],'volume':d['v']},index=pd.to_datetime(d['t'],unit='s',utc=True).tz_convert('Asia/Ho_Chi_Minh').normalize().tz_localize(None))
    x.index.name='ngay'; return x
def ent(kind,s,a,b):
    try: return frame(json.loads(curl(f'https://services.entrade.com.vn/chart-api/v2/ohlcs/{kind}?from={a}&to={b}&symbol={s}&resolution=1D')))
    except Exception: return None
def vnd(s,a,b):
    try: return frame(json.loads(curl(f'https://dchart-api.vndirect.com.vn/dchart/history?resolution=D&symbol={s}&from={a}&to={b}')))
    except Exception: return None
start=int(dt.datetime(2010,1,1).timestamp()); end=int(time.time())+86400
log=[]
for kind,s in [('stock',s) for s in SYMS]+[('index','VNINDEX'),('index','VN30'),('derivative','VN30F1M')]:
    parts=[]; src='entrade'
    a=start
    while a<end:
        b=min(a+3*365*86400,end); x=ent(kind,s,a,b)
        if x is not None: parts.append(x)
        a=b; time.sleep(0.3)
    if not parts:
        src='vndirect'; x=vnd(s,start,end)
        if x is not None: parts=[x]
    if not parts: log.append(f'{s} LỖI không lấy được'); continue
    m=pd.concat(parts); m=m[~m.index.duplicated(keep='last')].sort_index()
    p=f'{ROOT}/ngay/{s}.parquet'
    if os.path.exists(p):
        o=pd.read_parquet(p); m=pd.concat([o,m]); m=m[~m.index.duplicated(keep='last')].sort_index()
    m.to_parquet(p); log.append(f'{s} ngày {len(m)} nến {m.index[0].date()}→{m.index[-1].date()} ({src})')
open(f'{ROOT}/nhat-ky.txt','a').write(f'== tai_ngay {dt.datetime.now().isoformat()}\n'+'\n'.join(log)+'\n')
print('\n'.join(log))

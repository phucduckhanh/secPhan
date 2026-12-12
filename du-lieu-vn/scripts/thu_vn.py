# Thu dữ liệu cổ phiếu VN trong ngày (chạy sau 15:00 giờ VN, ngày giao dịch).
# Nguồn công khai: Vietcap (khớp lệnh từng giao dịch + nước ngoài + room + sổ lệnh cuối phiên), Entrade/DNSE (nến 1' kèm khối lượng).
# Lưu: du-lieu-vn/tick/YYYY-MM-DD/MÃ.csv.gz, du-lieu-vn/nn/YYYY-MM-DD.csv, du-lieu-vn/m1/MÃ.parquet (nối thêm, bỏ trùng), fut/VN30F1M.parquet
import json,subprocess,time,os,sys,datetime as dt,gzip,csv
import pandas as pd
from ngay_vn import thuoc_ngay_vn
ROOT='/mnt/project-files/secphan/du-lieu-vn'
SYMS=sorted(f[:-8] for f in os.listdir(f'{ROOT}/m1') if f.endswith('.parquet'))
UA='Mozilla/5.0'
def curl(args):
    return subprocess.run(['curl','-s','--compressed','-A',UA,'--max-time','30']+args,capture_output=True,text=True).stdout
def vci(path,body):
    return json.loads(curl(['-H','Content-Type: application/json','-X','POST','https://trading.vietcap.com.vn/api/'+path,'-d',json.dumps(body)]))
def ticks(sym):
    out=[];t=None
    for _ in range(3000):
        d=vci('market-watch/LEData/getAll',{"symbol":sym,"limit":100,"truncTime":t})
        if not d: break
        out+=d; nt=int(d[-1]['truncTime'])
        if t is not None and nt>=t: break
        t=nt; time.sleep(0.12)
    return out
today=dt.datetime.now(dt.timezone(dt.timedelta(hours=7))).date().isoformat()
os.makedirs(f'{ROOT}/tick/{today}',exist_ok=True); os.makedirs(f'{ROOT}/nn',exist_ok=True)
log=[]
# 1) khớp lệnh từng giao dịch
for s in SYMS:
    try:
        d=ticks(s); d=[x for x in d if thuoc_ngay_vn(x.get('createdAt'), today)]
        rows=sorted({x['id']:x for x in d}.values(),key=lambda x:int(x['truncTime']))
        with gzip.open(f'{ROOT}/tick/{today}/{s}.csv.gz','wt',newline='') as f:
            w=csv.writer(f); w.writerow(['time_utc','side','price','volume','acc_volume'])
            for x in rows: w.writerow([x['createdAt'],'MUA' if x['matchType']=='b' else ('BAN' if x['matchType']=='s' else x['matchType']),float(x['matchPrice']),float(x['matchVol']),float(x['accumulatedVolume'])])
        log.append(f'{s} tick {len(rows)}')
    except Exception as e: log.append(f'{s} tick LỖI {e}')
# 2) nước ngoài, room, sổ lệnh cuối phiên
try:
    L=vci('price/symbols/getList',{"symbols":SYMS}); rec=[]
    for x in L:
        m=x.get('matchPrice') or {}; b=x.get('bidAsk') or {}
        r={'date':today,'symbol':x['listingInfo']['symbol'],'open':m.get('openPrice'),'high':m.get('highest'),'low':m.get('lowest'),'close':m.get('matchPrice'),'ref':m.get('referencePrice'),'volume':m.get('accumulatedVolume'),'value':m.get('accumulatedValue'),
           'nn_mua_kl':m.get('foreignBuyVolume'),'nn_ban_kl':m.get('foreignSellVolume'),'nn_mua_gt':m.get('foreignBuyValue'),'nn_ban_gt':m.get('foreignSellValue'),'room_con':m.get('currentRoom'),'room_tong':m.get('totalRoom')}
        for i,p in enumerate(b.get('bidPrices') or []): r[f'mua{i+1}_gia']=p['price']; r[f'mua{i+1}_kl']=p['volume']
        for i,p in enumerate(b.get('askPrices') or []): r[f'ban{i+1}_gia']=p['price']; r[f'ban{i+1}_kl']=p['volume']
        rec.append(r)
    pd.DataFrame(rec).to_csv(f'{ROOT}/nn/{today}.csv',index=False); log.append(f'nn {len(rec)} mã')
except Exception as e: log.append(f'nn LỖI {e}')
# 3) nến 1' (Entrade) nối vào kho
def ent(kind,s,frm,to):
    d=json.loads(curl([f'https://services.entrade.com.vn/chart-api/v2/ohlcs/{kind}?from={frm}&to={to}&symbol={s}&resolution=1']))
    if not d.get('t'): return None
    x=pd.DataFrame({'open':d['o'],'high':d['h'],'low':d['l'],'close':d['c'],'volume':d['v']},index=pd.to_datetime(d['t'],unit='s',utc=True).tz_convert('Asia/Ho_Chi_Minh')); x.index.name='t'; return x
to=int(time.time()); frm=to-20*86400
for kind,s,p in [('stock',s,f'{ROOT}/m1/{s}.parquet') for s in SYMS]+[('index','VN30F1M',f'{ROOT}/fut/VN30F1M.parquet')]:
    try:
        n=ent(kind,s,frm,to); old=pd.read_parquet(p)
        if n is not None:
            m=pd.concat([old,n]); m=m[~m.index.duplicated(keep='last')].sort_index(); m.to_parquet(p); log.append(f'{s} m1 +{len(m)-len(old)} (tổng {len(m)}, {m.index.normalize().nunique()} ngày)')
        else: log.append(f'{s} m1 không có dữ liệu mới')
    except Exception as e: log.append(f'{s} m1 LỖI {e}')
open(f'{ROOT}/nhat-ky.txt','a').write(f'== {today} {dt.datetime.now().isoformat()}\n'+'\n'.join(log)+'\n')
print('\n'.join(log[-8:])); print('tick tổng:',sum(int(l.split()[-1]) for l in log if ' tick ' in l and 'LỖI' not in l))

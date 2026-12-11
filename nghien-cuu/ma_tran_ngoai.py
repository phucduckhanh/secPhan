# Ma trận khung xem × khung chốt (giống ma_tran_ltf.py) cho mã NGOÀI VN: crypto, vàng, cổ phiếu Mỹ.
# Dữ liệu tải bằng tai_ngoai.py vào /home/claude/du-lieu-ngoai (chỉ để thử, không lưu kho).
import os,sys,numpy as np,pandas as pd,chi_bao as cb
from concurrent.futures import ProcessPoolExecutor
SRC='/home/claude/du-lieu-ngoai'
def doc_m1(sym): return pd.read_parquet(f'{SRC}/{sym}.parquet')
def gop(m1,p):
    """Gộp nến 1' thành khung p phút, neo theo nến đầu tiên mỗi ngày (UTC), không gộp qua ngày."""
    t=m1.index; d=t.normalize(); s=pd.Series(t,index=t).groupby(d.values).transform('min').values
    k=((t.values-s)//np.timedelta64(p,'m')).astype(int)
    g=m1.groupby([d.values,k],sort=True).agg(open=('open','first'),high=('high','max'),low=('low','min'),close=('close','last'),volume=('volume','sum'))
    g.index=m1.index[np.r_[0,np.nonzero((d.values[1:]!=d.values[:-1])|(k[1:]!=k[:-1]))[0]+1]]; return g
def doc_ngay(sym):
    m=doc_m1(sym); g=m.resample('1D').agg({'open':'first','high':'max','low':'min','close':'last','volume':'sum'}).dropna()
    g.index=g.index.tz_localize(None)+pd.Timedelta(hours=9); return g   # ma_tran_ltf cộng 15h → đóng nến = hết ngày UTC
cb.doc_m1=doc_m1; cb.gop=gop; cb.doc_ngay=doc_ngay
import ma_tran_ltf as mt
LOAI={'BTCUSDT':'Crypto','ETHUSDT':'Crypto','SOLUSDT':'Crypto','XAUUSD':'Vàng/bạc','XAGUSD':'Vàng/bạc',
      'EURUSDT':'Ngoại tệ','EURUSD':'Ngoại tệ','GBPUSD':'Ngoại tệ','USDJPY':'Ngoại tệ','AUDUSD':'Ngoại tệ'}
def chay(sym):
    return [dict(r,ma=sym,loai=LOAI.get(sym,'Cổ phiếu Mỹ')) for r in mt.mot(sym)]
if __name__=='__main__':
    syms=sys.argv[1:] or sorted(f[:-8] for f in os.listdir(SRC) if f.endswith('.parquet'))
    with ProcessPoolExecutor(4) as ex: R=pd.DataFrame([r for o in ex.map(chay,syms) for r in o])
    R.to_parquet('/home/claude/du-lieu-ngoai/ma_tran_ngoai.parquet')
    pd.set_option('display.width',220)
    for loai,G in R.groupby('loai'):
        print(f'\n===== {loai} ({", ".join(sorted(G.ma.unique()))}) =====')
        T=G.groupby(['khung','chot']).agg(lenh=('dung','size'),dung=('dung','mean'),ket_qua=('ket_qua','mean'),tra_lai=('tra_lai','mean'),som=('som','mean'))
        print(T.round(3).to_string())

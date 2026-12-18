# Gộp kết quả đợt 3 (nghien-cuu/ket-qua/dot3/*.txt, xuất từ tradingview_dot3.pine) theo nhóm mã.
import re,glob,collections,os
G={'Ngoại tệ':['EURUSD','GBPUSD','USDJPY','AUDUSD'],'Vàng/bạc':['XAUUSD','XAGUSD'],'Crypto':['BTCUSDT','ETHUSDT','SOLUSDT'],'Mỹ+Chỉ số':['AAPL','NVDA','MSFT','SPY'],'VN (1D)':['FPT','VCB','HPG']}
num=r'(-?[\d.]+|-)'
pat=re.compile(r'^(\S[^:]*): (\d+)/(\d+)\D+?'+num+'/'+num+r'%\D*?'+num+'/'+num)
def f(x): return None if x=='-' else float(x)
out=collections.OrderedDict()
for g,ms in G.items():
  acc=collections.defaultdict(lambda:[0,0,0,0,0,0])  # n1,hit1*n,r1*n,n2,...
  for m in ms:
    fn=[p for p in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ket-qua','dot3','*.txt')) if '_'+m+'_' in p][0]
    for line in open(fn):
      line=line.split(' | ')[0]
      mm=pat.match(line.strip())
      if not mm: continue
      k=mm.group(1).strip(); n1,n2=int(mm.group(2)),int(mm.group(3))
      h1,h2,r1,r2=map(f,mm.group(4,5,6,7))
      a=acc[k]
      if n1 and h1 is not None: a[0]+=n1;a[1]+=n1*h1;a[2]+=n1*r1
      if n2 and h2 is not None: a[3]+=n2;a[4]+=n2*h2;a[5]+=n2*r2
  print('==',g)
  for k,a in acc.items():
    if k.startswith('ht') and k[2] in '456': continue
    s=lambda n,x: '-' if n==0 else f'{x/n:.0f}'
    t=lambda n,x: '-' if n==0 else f'{x/n:+.2f}'
    N=a[0]+a[3]; H=(a[1]+a[4])/N if N else 0
    print(f'{k:12s} N {a[0]:4d}/{a[3]:4d}  đúng {s(a[0],a[1]):>3}/{s(a[3],a[4]):>3}% gộp {H:4.1f}%  TB {t(a[0],a[2])}/{t(a[3],a[5])}')

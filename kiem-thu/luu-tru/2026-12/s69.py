# s69: khung nhỏ (15', 5') có quy chiếu riêng, so với chuẩn 45'. Cùng nguồn nến 5' cho mọi khung. Cộng R sau phí + swap giả định.
exec(open('./s66.py').read().split("CFG={")[0])
import sys
def load5(a):
    p={'btc':'/home/user/btdata/btcusdt/m5.pkl','eth':'/home/user/btdata/ethusdt/m5.pkl','xau':'/home/user/btdata/xau5/m5.pkl'}[a]
    m=pd.read_pickle(p); return m[m.index>='2019-10-01']
def refdir(m,b,ref):
    rb=build(m,ref); rd=-st_mql(rb,3.0); keys=b.index.values-b.index.values%(ref*60)
    return pd.Series(rd,rb.index).shift(1).reindex(keys).fillna(0).values.astype(int)
def test(a,m,tf,F,sl,refs):
    b=build(m,tf); D=-st_mql(b,F); A=atr_rma(b.high.values,b.low.values,b.close.values,14)
    R=None
    for r in refs:
        x=refdir(m,b,r); R=x if R is None else np.where(R==x,R,0)
    T=run(a,b,D,A,R,sl)[0]; T=T[T.t>=1577836800]; return rep(T)
a=sys.argv[1]; m=load5(a); cr=a!='xau'
std=(45,2,2,[240] if a=='btc' else []) if cr else (45,3,3,[180])
cases=[('CHUẨN 45\'',)+std]
for F in (2,3,4):
    for sl in (2,3):
        for refs in ([45],[90],[240 if cr else 180],[45,240 if cr else 180],[]):
            cases.append(('15\'',15,F,sl,refs))
for F in (2,3,4):
    for sl in (2,3):
        for refs in ([15],[45],[240 if cr else 180],[45,240 if cr else 180]):
            cases.append(('5\'',5,F,sl,refs))
for name,tf,F,sl,refs in cases:
    if a=='eth' and name.startswith('CHUẨN'): refs=[]
    r,s,dd,nt=test(a,m,tf,F,sl,refs)
    print(f'{a}\t{name}\ths{F} SL{sl}\tQC {"+".join(map(str,refs)) or "không"}\t{nt} lệnh\t'+'/'.join(f'{v:+.0f}' for v in r)+f'\t{s:+.0f}R\tsụt {dd:.0f}R',flush=True)

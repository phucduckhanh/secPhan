"""Tổng hợp kết quả đợt 5 (mô hình giá + mô hình nến) đo trên TradingView.

Đầu vào: nghien-cuu/ket-qua/dot5/dot5.json — {"PREFIX:TICKER|TF": "DOT5|...|i:w1,c1,m1,w2,n2,t2,rr|..."}
Cách 1: sau H nến, giá đi đúng chiều? so với nền (tỉ lệ nến có close > close[H]).
Cách 2: chạm mục tiêu trước điểm sai (trong 3H nến); hoà vốn = 1/(1+RR TB).
"""
import json, sys, pathlib
from collections import defaultdict

TEN = ["Cờ", "Đỉnh/Đáy đôi", "Đáy đôi", "Vai-đầu-vai", "VĐV ngược", "Tam giác tăng", "Tam giác giảm",
       "Tam giác cân", "Nêm tăng", "Nêm giảm", "Chữ nhật", "AB=CD", "Gartley", "Dơi", "Bướm", "Cua",
       "Nhấn chìm", "Harami", "Nến trong (phá)", "Búa/Người treo cổ", "Búa ngược/Sao băng",
       "Doji chuồn chuồn/bia mộ", "Đường xuyên/Mây đen", "Nhíp", "Sao mai/hôm", "Ba lính/Ba quạ", "Marubozu"]
TEN[1] = "Đỉnh đôi"
NHOM = {"OANDA:EURUSD": "Ngoại tệ", "OANDA:GBPUSD": "Ngoại tệ", "OANDA:USDJPY": "Ngoại tệ",
        "OANDA:XAUUSD": "Vàng/bạc", "OANDA:XAGUSD": "Vàng/bạc",
        "BINANCE:BTCUSDT": "Crypto", "BINANCE:ETHUSDT": "Crypto", "BINANCE:SOLUSDT": "Crypto",
        "BATS:SPY": "Mỹ", "BATS:NVDA": "Mỹ", "BATS:AAPL": "Mỹ", "BATS:MSFT": "Mỹ"}
THU_TU_NHOM = ["Ngoại tệ", "Vàng/bạc", "Crypto", "Mỹ", "VN"]
TF_TEN = {"15": "15m", "45": "45m", "240": "4h", "1D": "1D", "D": "1D"}
MIN_N = 30  # cỡ mẫu tối thiểu để kết luận


def doc(path):
    raw = json.loads(pathlib.Path(path).read_text())
    rows = []
    for key, line in raw.items():
        p = line.strip().split("|")
        sym, tf = p[1], TF_TEN.get(p[2], p[2])
        meta = dict(x.split("=", 1) for x in p[3:] if "=" in x and ":" not in x)
        up, nb = map(int, meta["base"].split("/"))
        nhom = NHOM.get(sym, "VN" if sym.startswith("HOSE:") else "khác")
        bm = float(meta.get("bm", "nan"))
        for item in p[6:]:
            if ":" not in item:
                continue
            i, v = item.split(":")
            vals = list(map(float, v.split(",")))
            w1, c1, m1, w2, n2, t2, rr = vals[:7]
            er = vals[7] if len(vals) > 7 else float("nan")
            rows.append(dict(sym=sym, tf=tf, nhom=nhom, k=int(i) // 2, huong="tăng" if int(i) % 2 == 0 else "giảm",
                             w1=w1, c1=c1, m1=m1, w2=w2, n2=n2, t2=t2, rr=rr, er=er, up=up, nb=nb, bm=bm))
    return rows


def gop(rows, keyf):
    agg = defaultdict(lambda: dict(w1=0, c1=0, m1=0, w2=0, n2=0, t2=0, rr=0, er=0, base=0, bmv=0, bmc=0))
    for r in rows:
        a = agg[keyf(r)]
        for f in ("w1", "c1", "m1", "w2", "n2", "t2", "rr", "er"):
            a[f] += r[f]
        sg = 1 if r["huong"] == "tăng" else -1
        if r["bm"] == r["bm"]:  # bỏ mã có bm lỗi (NaN)
            a["bmv"] += sg * r["bm"] / r["nb"] * r["c1"]  # đi TB của nến bất kỳ theo hướng mô hình (ATR)
            a["bmc"] += r["c1"]
        # nền cách 1 theo hướng: tăng -> tỉ lệ nến lên; giảm -> tỉ lệ nến xuống; gia quyền theo c1
        base = r["up"] / r["nb"] if r["huong"] == "tăng" else 1 - r["up"] / r["nb"]
        a["base"] += base * r["c1"]
    out = {}
    for k, a in agg.items():
        c1, n2 = a["c1"], a["n2"]
        if c1 == 0 and n2 == 0:
            continue
        p1 = a["w1"] / c1 if c1 else float("nan")
        b1 = a["base"] / c1 if c1 else float("nan")
        rr = a["rr"] / n2 if n2 else float("nan")
        dec = n2 - a["t2"]  # lệnh đã phân thắng/thua (bỏ hết giờ)
        p2 = a["w2"] / n2 if n2 else float("nan")
        be = 1 / (1 + rr) if n2 else float("nan")
        ky = (p2 * rr - (1 - p2)) if dec else float("nan")  # kỳ vọng theo R trên lệnh đã phân thắng/thua
        import math
        z1 = (p1 - b1) / math.sqrt(b1 * (1 - b1) / c1) if c1 else 0
        e = a["er"] / n2 if n2 else float("nan")
        out[k] = dict(c1=int(c1), p1=p1, b1=b1, d1=p1 - b1, z1=z1, m1=a["m1"] / c1 if c1 else 0,
                      bmv=a["bmv"] / a["bmc"] if a["bmc"] else 0, e=e, ze=e * math.sqrt(n2) / max(1.0, rr) if n2 else 0,
                      n2=int(n2), p2=p2, be=be, d2=p2 - be, rr=rr, hg=a["t2"] / n2 if n2 else 0, ky=ky)
    return out


def danh_gia(s):
    """Cách 1: % đúng sau H nến so với nền (z ≥ 1.5 mới tính là vượt).
    Cách 2: kết quả TB theo R (mục tiêu trước điểm sai; hết giờ tính theo giá đóng), z ≥ 1.5 mới tính dương.
    TỐT = vượt cả hai; khá = vượt một; kém = thua rõ cả hai."""
    if s["c1"] < MIN_N:
        return "ít mẫu"
    a = s["z1"] >= 1.5 and s["d1"] >= 0.02
    b = s["ze"] >= 1.5 and s["e"] >= 0.05
    if a and b:
        return "TỐT"
    if a or b:
        return "khá"
    if s["z1"] <= -1.5 and s["ze"] <= -1.5:
        return "kém"
    return "ngang nền"


def bang(out, title, keys):
    lines = [f"\n### {title}\n", "| Mô hình | Hướng | Mẫu | Cách 1 đúng | Nền | Chênh | Đi TB (ATR) | Nền đi TB | Cách 2 tới mục tiêu | Hết giờ | RR mục tiêu | KQ TB (R) | Đánh giá |",
             "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
    for k in keys:
        if k not in out:
            continue
        s = out[k]
        lines.append(f"| {TEN[k[-2]]} | {k[-1]} | {s['c1']} | {s['p1']:.0%} | {s['b1']:.0%} | {s['d1']*100:+.0f} | {s['m1']:+.2f} | {s['bmv']:+.2f} | "
                     f"{s['p2']:.0%} | {s['hg']:.0%} | {s['rr']:.2f} | {s['e']:+.2f} | {danh_gia(s)} |")
    return "\n".join(lines)


def main(path, outp):
    rows = doc(path)
    syms = sorted({(r["sym"], r["tf"]) for r in rows})
    md = [f"Số mã×khung: {len(syms)}; dòng: {len(rows)}"]
    tot = gop(rows, lambda r: (r["k"], r["huong"]))
    md.append(bang(tot, "Tất cả mã, mọi khung", sorted(tot)))
    for nh in THU_TU_NHOM:
        o = gop([r for r in rows if r["nhom"] == nh], lambda r: (r["k"], r["huong"]))
        if o:
            md.append(bang(o, f"Nhóm {nh} (mọi khung)", sorted(o)))
    for tf in ["15m", "45m", "4h", "1D"]:
        o = gop([r for r in rows if r["tf"] == tf], lambda r: (r["k"], r["huong"]))
        if o:
            md.append(bang(o, f"Khung {tf} (mọi nhóm trừ VN)" if tf != "1D" else "Khung 1D", sorted(o)))
    # ma trận nhóm × mô hình: chênh cách 2 (gộp hai hướng)
    md.append("\n### Ma trận nhóm × mô hình (gộp 2 hướng): chênh % đúng cách 1 so nền (điểm) / KQ TB cách 2 (R), mẫu\n")
    md.append("| Mô hình | " + " | ".join(THU_TU_NHOM) + " |")
    md.append("|---|" + "---|" * len(THU_TU_NHOM))
    by = {nh: gop([r for r in rows if r["nhom"] == nh], lambda r: r["k"]) for nh in THU_TU_NHOM}
    for k in range(len(TEN)):
        cells = []
        for nh in THU_TU_NHOM:
            s = by[nh].get(k)
            cells.append("" if not s else f"{s['d1']*100:+.0f}đ/{s['e']:+.2f}R ({s['c1']}) {danh_gia(s)}")
        md.append(f"| {TEN[k]} | " + " | ".join(cells) + " |")
    md.append("\n### Ma trận khung × mô hình (gộp 2 hướng, trừ VN)\n")
    tfs = ["15m", "45m", "4h", "1D"]
    md.append("| Mô hình | " + " | ".join(tfs) + " |")
    md.append("|---|" + "---|" * len(tfs))
    bt = {tf: gop([r for r in rows if r["tf"] == tf and r["nhom"] != "VN"], lambda r: r["k"]) for tf in tfs}
    for k in range(len(TEN)):
        cells = []
        for tf in tfs:
            s = bt[tf].get(k)
            cells.append("" if not s else f"{s['d1']*100:+.0f}đ/{s['e']:+.2f}R ({s['c1']}) {danh_gia(s)}")
        md.append(f"| {TEN[k]} | " + " | ".join(cells) + " |")
    pathlib.Path(outp).write_text("\n".join(md) + "\n")
    # JSON để chọn mặc định
    sel = {nh: {TEN[k]: dict(danh_gia=danh_gia(s), d1=round(s["d1"], 3), e=round(s["e"], 3), p1=round(s["p1"], 3), p2=round(s["p2"], 3), n=s["c1"]) for k, s in by[nh].items()} for nh in THU_TU_NHOM}
    pathlib.Path(outp).with_suffix(".json").write_text(json.dumps(sel, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

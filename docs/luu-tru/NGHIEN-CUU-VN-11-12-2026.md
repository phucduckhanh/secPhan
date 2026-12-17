# Nghiên cứu cải tiến secPhan

Khảo sát kỹ thuật mới: [CHAT-LUONG-1.3.0.md](CHAT-LUONG-1.3.0.md), chỉ26 cổ phiếuVN, không phải tối ưu5 nhóm hoặc backtest Pine đầy đủ.

> Cập nhật12/12/2026: tài liệu dưới đây là nghiên cứu lịch sử, gồm logic robot cũ. RMA/Supertrend trong `nghien-cuu/chi_bao.py` đã sửa cách khởi tạo và dải dùng để đảo chiều. Chưa chạy lại toàn bộ kết quả cũ; không dùng chúng để khẳng định secPhan1.3.0 tối ưu. Dữ liệu VN thiếu phiên và chưa có kiểm chứng5 nhóm.

## Kiểm thử 09/12/2026: vàng nến 1 phút 01/2020–11/2026 (dẫn tới v1.1.0)
- Dữ liệu: XAUUSD nến 1 phút 02/01/2020–11/11/2026 (~2,4 triệu nến, kho dữ liệu công khai trên GitHub), gộp thành 15 phút, H1, H4, D1. Không phải giá OANDA/Pepperstone.
- Mô phỏng logic secPhan v1.0.0 bằng Python (`kiem-thu/2026-12/`), phí 0,3 USD/oz mỗi lệnh, nến chạm cả SL và TP tính SL trước. Chọn trên 2020–2023, kiểm chứng trên 2024–2026.

| Biến thể | 2020–23: TB/lệnh · số lệnh/năm | 2024–26: TB/lệnh · số lệnh/năm | Kết luận |
|---|---|---|---|
| v1.0.0, 15 phút | −0,045R · 596 (sụt 137R) | +0,001R · 663 | Không có lợi thế sau phí |
| v1.0.0, H1 | −0,042R · 167 | −0,024R · 179 | Không có lợi thế |
| v1.0.0, H4 (4 TP) | +0,179R · 42 | +0,272R · 43 | Có lời, mọi năm dương |
| **H4 + SL kéo 3 ATR** | **+0,195R · 42** | **+0,349R · 46** | **Mặc định từ v1.1.0** |
| **H1 + lọc H4 & ngày + SL kéo 3 ATR** | **+0,096R · 120** | **+0,204R · 123** | **Lọc H4 & ngày đưa vào v1.1.0** |
| 15 phút + lọc H4/ngày/độ xu hướng | −0,08 đến +0,04R | +0,03 đến +0,16R | Vẫn âm giai đoạn đầu |
| Quét SL rồi đánh ngược (15 phút/H1/H4) | −0,04 đến −0,22R | −0,16 đến +0,20R | Lỗ, không dùng |
| Phá đỉnh/đáy Donchian H4 | −0,02 đến +0,24R | +0,36 đến +0,43R | Chỉ tốt khi vàng tăng mạnh, không dùng |

- Trên H4, đổi điểm tối thiểu (50/60/70), SL tối thiểu (0,7/1,0/1,5 ATR), đệm SL (0,2/0,5 ATR), bật/tắt DMI: kết quả gần như không đổi (ổn định).
- Phí 0,8 USD: H4 vẫn +0,17 / +0,34R; H1 còn +0,04 / +0,17R.
- Giới hạn: dữ liệu nguồn công khai; chưa mô phỏng giới hạn lỗ ngày, trượt giá lúc ra tin; mới thử vàng.

## Kiểm thử 08/12/2026 (Yahoo GC=F, 60 ngày 15 phút, 2 năm 1 giờ)

## Cách làm
- Dữ liệu: hợp đồng tương lai vàng GC=F (Yahoo Finance), khung 5 phút và 15 phút (29/09–08/12/2026, ~60 ngày), khung 1 giờ (~2 năm, 13.762 nến). Giá tương lai sát giá vàng giao ngay, dùng để so sánh tương đối giữa các biến thể.
- Mô phỏng logic secPhan (khi chưa có lọc DMI) bằng Python (`kiem-thu/bt.py`): vào lệnh khi nến đóng, chốt 1/4 ở mỗi TP, dời SL, giới hạn lệnh/ngày, lọc phiên; **trừ spread 0,3 USD mỗi lệnh**; nến chạm cả SL và TP tính SL.
- Chống "chỉnh cho đẹp số liệu": khung 15 phút chia 60% đầu (dùng để chọn) và 40% sau (kiểm chứng); khung 1 giờ chia 3 giai đoạn, cải tiến phải tốt ở cả 3.
- Đơn vị: R (1R = số tiền rủi ro mỗi lệnh). "TB/lệnh" là lời/lỗ trung bình mỗi lệnh sau spread.

## Kết quả chính
| Biến thể | 15 phút (60 ngày): số lệnh · TB/lệnh | 1 giờ (2 năm): số lệnh · TB/lệnh · 3 giai đoạn | Kết luận |
|---|---|---|---|
| Logic gốc (chưa có DMI) | 82 · +0,14R | 263 · +0,14R · 0,00 / 0,21 / 0,17 | Có lời nhẹ ở 15 phút và 1 giờ |
| **+ Lọc hướng DMI** (+DI > −DI khi mua) | 74 · **+0,16R** | 243 · **+0,19R** · 0,13 / 0,22 / 0,20; sụt giảm 6,3R thay vì 10,5R | **Đã đưa vào** (tốt ở cả 3 giai đoạn) |
| + ADX ≥ 20 | 58 · +0,11R | 213 · +0,11R | Không đưa vào (giảm số lệnh, không tăng lời) |
| + ADX ≥ 25 | 35 · +0,16R | 165 · +0,05R | Không đưa vào |
| + VWAP | 81 · +0,14R | 254 · +0,13R | Không khác biệt |
| Bắt buộc khung lớn cùng hướng | 76 · +0,19R | 251 · +0,12R | Không ổn định, không đưa vào |
| TP 1-2-3-4R | 70 · +0,20R | 220 · +0,15R | Chưa thuyết phục, giữ 1-1,5-2-3R |
| Một TP duy nhất 1,5R | 85 · +0,02R | 302 · +0,15R | Kém hơn ở 15 phút, giữ chốt từng phần |
| Bỏ dời SL | 62 · +0,10R | 184 · +0,07R | Dời SL có ích, giữ |
| **Bỏ lọc phiên** | 128 · **−0,01R** | 340 · +0,02R | **Lọc phiên rất quan trọng**, giữ |
| Khung 5 phút (gốc) | 153 · −0,01R | – | **Không có lời** → bảng báo đỏ khi khung < 15 phút |

## Kết luận
1. Logic gốc có lời nhẹ trên dữ liệu đã thử ở khung 15 phút và 1 giờ, sau spread. Mẫu 15 phút còn nhỏ (82 lệnh), cần theo dõi thêm.
2. Lọc hướng DMI (quy tắc của Wilder, Schaap nhấn mạnh trong "ADXcellence") là cải tiến duy nhất tốt ổn định → bật mặc định.
3. Lọc phiên 14:00–02:00 giờ VN và dời SL là hai thành phần quan trọng nhất, không nên tắt.
4. Không dùng secPhan ở khung dưới 15 phút.
5. Với vốn 1.000 USD, rủi ro 1%: phần lớn setup vàng có SL xa hơn 10 USD nên bị bỏ qua (15 phút: còn ~1/25 setup; 1 giờ: gần như không còn). Đây là giới hạn về vốn, không phải về tín hiệu.

## Giới hạn
Dữ liệu ngắn (15 phút chỉ 60 ngày), dùng giá tương lai thay giá Exness, spread cố định, chưa tính trượt giá và phí qua đêm. Kết quả quá khứ không bảo đảm tương lai. Đây là kiểm thử công cụ, không phải lời khuyên đầu tư.

## Nguồn
- Kho kiến thức: `Securities/Securities-Knowledge-Base.md` mục 4.2, 4.5; `Securities/Books/03-ADX-Power-Trend-Schaap.md` (DMI Trade Direction Rule, ADX > 25).
- Script mở tham khảo ý tưởng: XAUUSD 15m 200 EMA + UT Bot + ADX (https://www.tradingview.com/script/bXMbB82A/), EMA Crossover Strategy 15M (https://www.tradingview.com/script/UEFr9IXn-EMA-Crossover-Strategy-15M/).
- Kiểm thử vàng trên tick thật, nhận xét chênh lệch 5-10% so với dữ liệu phút: https://www.mql5.com/en/blogs/post/778827
- Dữ liệu: Yahoo Finance GC=F.

## Kiểm thử quy tắc GIỮ / CHỐT HẾT sau TP1 (08/12/2026)
Mã: `kiem-thu/bt2.py`, `kiem-thu/run4.py`. Nền: bản hiện tại có DMI, spread 0,3 USD. Sau khi chạm TP (lệnh MUA; BÁN đối xứng), đóng phần còn lại tại giá đóng cửa nếu: E = đóng dưới EMA21; K = nến giảm thân ≥ 50% đóng dưới đáy nến trước; D = −DI > +DI. "next" = chỉ xét nến ngay sau nến chạm TP; "any" = xét mọi nến sau đó.

| Biến thể | 1h (2 năm) lệnh · TB R · DD | 15m (60 ngày) lệnh · TB R · DD |
|---|---|---|
| Hiện tại (không có quy tắc) | 243 · +0,185 · 6,3 | 74 · +0,161 · 5,0 |
| next E+K+D | 247 · +0,174 · 6,2 | 74 · +0,171 · 5,0 |
| any E+K+D | 265 · +0,189 · 6,6 | 75 · +0,166 · 6,9 |
| any E | 257 · +0,197 · 6,3 | 75 · +0,152 · 5,8 |
| next D | 244 · +0,189 · 6,3 | 74 · +0,161 · 5,0 |

Kết luận: chênh lệch chỉ ±0,01-0,03R mỗi lệnh, không biến thể nào tốt hơn rõ ràng ở cả hai khung và cả ba giai đoạn; "any" làm sụt giảm lớn hơn ở 15m. Quy tắc không cải thiện lời lỗ, chỉ hữu ích như cảnh báo trực quan. Giữ thống kê theo kế hoạch cũ (1/4 mỗi TP).

## Mô hình giá, ngưỡng cản/hỗ trợ (kiểm thử 08/12/2026, `kiem-thu/pat.py`)

Dữ liệu Yahoo GC=F (vàng tương lai): 1 giờ 2 năm, 15 phút 60 ngày; đỉnh/đáy xoay 5 nến; vào khi nến đóng phá đường cổ, SL ngoài đáy/đỉnh 0,2 ATR, mục tiêu = chiều cao mô hình; trừ spread 0,3.

| Mô hình (1 giờ) | Số lần | Đạt mục tiêu | Cần để hoà vốn | TB mỗi lệnh |
|---|---|---|---|---|
| 2 đáy | 49 | 61% | 59% | +0,01R |
| 2 đỉnh | 41 | 63% | 62% | 0,00R |
| 3 đáy | 11 | 45% | 55% | -0,18R |
| 3 đỉnh | 19 | 68% | 61% | +0,11R |
| Vai-đầu-vai ngược (mua) | 23 | 61% | 46% | +0,24R |
| Vai-đầu-vai (bán) | 21 | 52% | 48% | +0,04R |
| Tất cả | 164 | 60% | 56% | +0,04R |

15 phút (60 ngày): tổng 42 lần, +0,08R; từng mô hình chỉ 3-12 lần, không đủ để kết luận.

Vùng cản/hỗ trợ (≥2 đỉnh/đáy trong 0,5 ATR) nằm trong 1 ATR phía trước lệnh secPhan: 1 giờ tốt hơn (+0,21R so với +0,17R), 15 phút kém hơn (+0,09R so với +0,20R): hai khung ngược nhau nên không dùng làm bộ lọc.

Kết luận: mô hình giá đạt mục tiêu khoảng 60% nhưng mục tiêu thường gần hơn SL (R:R dưới 1), nên gần như hoà vốn; không có lợi thế khi dùng riêng. Chỉ nên vẽ để tham khảo. Mẫu nhỏ, chưa tính trượt giá.

## Kiểm thử mô hình bổ sung: tam giác, nêm, cờ, cốc tay cầm (08/12/2026, kiem-thu/pat2.py)

Dữ liệu Yahoo GC=F (1 giờ 2 năm, 15 phút 60 ngày, 5 phút), spread 0,3. Vào lệnh ở nến đóng phá vỡ, SL phía bên kia mô hình (+0,2 ATR), mục tiêu = chiều cao mô hình (cờ: chiều dài cán cờ; cốc: độ sâu cốc).

| Nhóm | 1 giờ | 15 phút | 5 phút |
|---|---|---|---|
| Tất cả mô hình mới | n=718, đạt mục tiêu 30,6%, −0,05R | n=240, 26,2%, −0,21R | n=689, 31,6%, −0,11R |
| (so sánh) 2-3 đáy/đỉnh + vai-đầu-vai | n=164, 60,4%, +0,04R | n=42, 61,9%, +0,08R | — |

Không mô hình mới nào dương ổn định ở cả 3 khung (ví dụ cốc tay cầm +0,56R ở 1 giờ nhưng −1,01R ở 15 phút; tam giác cân +0,30R ở 1 giờ, −1,03R ở 15 phút). Giá chỉ tới mục tiêu khoảng 1/3 số lần.

## Phân tích 11/12/2026 (sau v3.5.0): nến đảo chiều, SL theo chỉ số, nguyên tắc TV độc lập

Bảng ghi chú chi tiết: mục 68–74 (Claude Doc "secPhan v3 – bảng ghi chú nghiên cứu"). Mã: `kiem-thu/2026-12/s76.py`, `s77.py`, `s78.py` (dựa trên `s62.py` → `s66.py` → `s69.py`; dữ liệu nến 5' vàng, BTCUSDT, ETHUSDT 2019–11/2026 ở máy kiểm thử). Kết quả cộng R 2020–11/2026, nến 45' như robot, sau phí + swap, trung bình 3 mốc nến (lệch 0/15/30 phút).

### Nguyên tắc người dùng chốt (11/12 13:46–13:50)
- secPhan = chỉ báo TradingView độc lập: khuyến nghị CHỈ dựa vào tín hiệu mua/bán của chỉ số, khối lượng và công cụ phân tích kỹ thuật; không dùng vốn, % rủi ro, phí, kỳ vọng lợi nhuận (mục 73).
- Robot MT5 tách sang dự án khác (kho robPhan); phân tích có phí/vốn để chỉnh robot sau (mục 72, 74). Khi secPhan xong sẽ nối sang kho robPhan để build robot.

### Nến đảo chiều + khối lượng để vào sớm (s76, s77; mục 70)
Mẫu: nhấn chìm, búa/pin, sao mai/hôm, xuyên/mây đen, gộp tất cả. Lọc: ở đáy/đỉnh 20 nến, khối lượng > 1 / 1,5 / 2 lần MA20, RSI, cùng quy chiếu. Vào sớm ngược Supertrend, SL dưới/trên 2 nến (−0,2 ATR) hoặc k ATR, giữ tới khi Supertrend đổi chiều ngược lệnh.

| Cách | Vàng | BTC | ETH | Tổng |
|---|---|---|---|---|
| Chuẩn (chỉ Supertrend, quy chiếu) | +100 | +137 | +188 | +425R |
| Nhấn chìm + KL > 2×MA20 + cùng quy chiếu | +130 | +125 | +191 | +446R |
| Gộp mẫu + KL > 2×MA20 + cùng quy chiếu | +167 | +104 | +182 | +453R |
| Sao mai/hôm + đáy + KL + cùng quy chiếu | +109 | +136 | +193 | +438R |
| Gộp mẫu ở đáy, KL > MA20 (không quy chiếu) | +106 | +4 | +180 | +290R |

Kết luận: tốt nhất chỉ +2–7% và chỉ hơn chuẩn ở 1–2/3 mã; vàng hưởng lợi đều, BTC phần lớn kém; nến không kèm khối lượng kém hẳn; lệnh vào sớm thắng 25–35%. Không thay Supertrend. Trên đồ thị có thể vẽ dấu gợi ý "nến đảo chiều + khối lượng" (không tính thống kê).

### SL theo chính chỉ số (s78; mục 71)
| Cách đặt SL | Vàng | BTC | ETH | Tổng |
|---|---|---|---|---|
| Hiện tại k×ATR(14) cố định (vàng 3, crypto 2) + thoát khi đóng qua Supertrend | +100 (sụt 21) | +137 (55) | +188 (68) | +425R |
| SL = đường Supertrend lúc vào, cố định | +88 (19) | +118 (42) | +158 (55) | +364R |
| Đường − 0,5 ATR | +72 | +116 | +166 | +354R |
| SL kéo theo đường, chạm trong nến là thoát | +57 | +10 | +82 | +149R |
| Không SL cứng, chỉ thoát khi nến đóng qua đường | +77 | +148 | +178 | +403R |
| 2,5 ATR cả 3 mã (cho robot) | +114 | +129 | +209 | +452R |

Đề xuất cho đồ thị: SL = đường Supertrend lúc vào, mức thoát dời theo đường mỗi nến (thoát khi nến đóng qua). Kéo sát đường và thoát khi chạm trong nến bị quét nhiều, kém hẳn.

### Cho robot (để sau, mục 72)
SL 2,5 ATR cả 3 mã (+452R) cần kiểm theo năm; vàng vào sớm nến đảo chiều + khối lượng; xem lại phân bổ 50/30/20 (BTC nhạy mốc nến); so robot với TV trên demo Pepperstone; mục 52 (lệnh con), 56 (ETH 15') chờ quyết.

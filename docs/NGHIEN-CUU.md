# Nghiên cứu cải tiến secPhan — 08/12/2026

## Cách làm
- Dữ liệu: hợp đồng tương lai vàng GC=F (Yahoo Finance), khung 5 phút và 15 phút (29/09–08/12/2026, ~60 ngày), khung 1 giờ (~2 năm, 13.762 nến). Giá tương lai sát giá vàng giao ngay, dùng để so sánh tương đối giữa các biến thể.
- Mô phỏng đúng logic secPhan 2.0.0 bằng Python (`kiem-thu/bt.py`): vào lệnh khi nến đóng, chốt 1/4 ở mỗi TP, dời SL, giới hạn lệnh/ngày, lọc phiên; **trừ spread 0,3 USD mỗi lệnh**; nến chạm cả SL và TP tính SL.
- Chống "chỉnh cho đẹp số liệu": khung 15 phút chia 60% đầu (dùng để chọn) và 40% sau (kiểm chứng); khung 1 giờ chia 3 giai đoạn, cải tiến phải tốt ở cả 3.
- Đơn vị: R (1R = số tiền rủi ro mỗi lệnh). "TB/lệnh" là lời/lỗ trung bình mỗi lệnh sau spread.

## Kết quả chính
| Biến thể | 15 phút (60 ngày): số lệnh · TB/lệnh | 1 giờ (2 năm): số lệnh · TB/lệnh · 3 giai đoạn | Kết luận |
|---|---|---|---|
| secPhan 2.0.0 (gốc) | 82 · +0,14R | 263 · +0,14R · 0,00 / 0,21 / 0,17 | Có lời nhẹ ở 15 phút và 1 giờ |
| **+ Lọc hướng DMI** (+DI > −DI khi mua) | 74 · **+0,16R** | 243 · **+0,19R** · 0,13 / 0,22 / 0,20; sụt giảm 6,3R thay vì 10,5R | **Đưa vào 2.1.0** (tốt ở cả 3 giai đoạn) |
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
2. Lọc hướng DMI (quy tắc của Wilder, Schaap nhấn mạnh trong "ADXcellence") là cải tiến duy nhất tốt ổn định → bật mặc định ở 2.1.0.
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

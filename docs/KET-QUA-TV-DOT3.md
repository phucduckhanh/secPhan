# Kết quả TV đợt 3 (16/12/2026): công cụ kỹ thuật, hội tụ, số ★, giờ biến động — theo nhóm mã

Script: [nghien-cuu/tradingview_dot3.pine](../nghien-cuu/tradingview_dot3.pine) (chạy tạm trên TV, không lưu/xuất bản), khung 45m, 5000 nến; Cổ phiếu VN trên TV Basic chỉ có **1D** (TV tự chuyển). Bỏ 200 nến đầu. Thước đo không tiền: sau H = 10 nến, R = (đóng[t+10] − đóng[t]) / ATR × chiều; «đúng» khi R > 0. Mỗi số ghi «nửa đầu / nửa sau» mẫu để xem có ổn định không. Số liệu từng mã: [nghien-cuu/ket-qua/dot3/](../nghien-cuu/ket-qua/dot3/), gộp theo nhóm: [TONG-THEO-NHOM.txt](../nghien-cuu/ket-qua/dot3/TONG-THEO-NHOM.txt) (`python3 nghien-cuu/tong_dot3.py`).

Mã đo: Ngoại tệ OANDA EURUSD, GBPUSD, USDJPY, AUDUSD · Vàng/bạc OANDA XAUUSD, XAGUSD · Crypto BINANCE BTCUSDT, ETHUSDT, SOLUSDT · Mỹ BATS AAPL, NVDA, MSFT, SPY (giờ chính) · VN HOSE FPT, VCB, HPG (1D).

**% đúng gộp theo nhóm (nửa đầu/nửa sau):**

| Công cụ | Ngoại tệ | Vàng/bạc | Crypto | Mỹ + Chỉ số | VN (1D) |
|---|---|---|---|---|---|
| ST 10/3 đảo chiều | 45/53 | 53/45 | 44/48 | 51/52 | 45/48 |
| RSI 30/70 cắt | 60/46 | 52/52 | 53/50 | 45/49 | 43/45 |
| Stoch 20/80 | 57/50 | 46/50 | 49/50 | 45/51 | 45/45 |
| CCI ±100 | 52/51 | 45/49 | 49/50 | 47/52 | 45/44 |
| MACD cắt | 49/52 | 46/50 | 46/51 | 48/52 | 49/48 |
| WaveTrend ±53 | 63/48 | 45/53 | 43/54 | 47/52 | 43/45 |
| Phân kỳ RSI | 53/42 | 58/50 | 43/67 | 50/47 | 50/41 |
| Phân kỳ MACD | 51/44 | 63/49 | 41/61 | 54/52 | 46/40 |
| EMA 50/200 cắt | 36/60 | 55/54 | 44/49 | 55/48 | 58/36 |
| KL ≥ 2×MA20 (chiều nến) | 49/50 | 50/52 | 49/48 | 50/50 | 49/50 |
| DMI cắt + ADX > 20 | 48/48 | 51/52 | 50/46 | 49/49 | 44/47 |

**% đúng theo số ★ ở lúc ST đảo (gộp, nửa đầu/nửa sau; N mỗi nửa 0–120):**

| ★ | Ngoại tệ | Vàng/bạc | Crypto | Mỹ + Chỉ số | VN (1D) |
|---|---|---|---|---|---|
| ★1 | 75/40 | 0/20 | 86/60 | 47/67 | 29/43 |
| ★2 | 49/58 | 64/50 | 57/58 | 50/47 | 50/39 |
| ★3 | 37/48 | 44/45 | 41/51 | 52/55 | 47/49 |
| ★4 | 39/57 | 45/45 | 37/35 | 53/51 | 36/56 |
| ★5 | 57/59 | 65/42 | 39/46 | –/55 | 67/52 |

**Giờ biến động (biên độ nến 45m chia ATR, so trung bình cả ngày = 1.00), đổi sang giờ VN mùa đông (NY = VN − 12h; mùa hè Mỹ sớm 1 giờ):**
- Ngoại tệ: mạnh nhất 20–22h VN (8–10h NY, 1.4–1.56), tiếp 14–16h VN (mở phiên London, ~1.3), 8–9h VN ~1.1; yếu nhất 3–6h VN (0.54–0.72).
- Vàng/bạc: 20–22h VN (1.35–1.67), 8–9h VN (1.3–1.46); yếu nhất 4–5h VN (~0.55–0.6).
- Crypto (UTC): 20–22h VN (13–15h UTC, ~1.26–1.59), còn lại gần 0.8–1.1.
- Mỹ (giờ chính): nến đầu 21:30 VN ~1.9 lần, 22h ~1.1, giữa phiên ~0.75. VN: chưa đo trong ngày (TV Basic chỉ có 1D cho HOSE).

**Kết luận đợt 3:**
1. Không công cụ đơn nào vượt rõ 50% ổn định cả hai nửa ở nhóm nào; chênh lệch nằm trong nhiễu mẫu (±5–8 điểm). Phân kỳ MACD ở Vàng/bạc và Mỹ hơi trên 50% (55%, 53%) nhưng nửa sau giảm → chưa đủ để thành bộ lọc mặc định.
2. Cổ phiếu VN (1D): các tín hiệu đảo chiều quá mua/quá bán (RSI, Stoch, CCI, WT, phân kỳ) chỉ 41–45% → giá VN hay đi tiếp theo đà; không nên dùng chúng làm tín hiệu đảo chiều cho VN.
3. Hội tụ ≥ 3 công cụ khác nhau trong 3 nến gần như không xảy ra (0–18 lần mỗi nhóm); 2 công cụ ≈ 50% → hội tụ kiểu này không giúp. Muốn đo tiếp phải nới cửa sổ (5–10 nến) hoặc thiết kế khác.
4. Số ★ (1.5.0) **không** tăng đều theo tỉ lệ đúng ở nhóm nào; ★ chỉ là số xác nhận cùng chiều, không phải xác suất. Không nên ghi ★ như «độ tin cậy».
5. Giờ biến động ổn định và rõ giữa các mã cùng nhóm → đủ căn cứ để hiện trong bảng (góp ý 7), tính theo nhóm/giờ sàn của mã.

# Kết quả khảo sát tham số trực tiếp trên TradingView

**51 nguồn/mã/khung, 9 bộ Supertrend, 3 giai đoạn = 1.377 dòng thống kê.** Gồm 31 cổ phiếu khung 1D và EURUSD/XAUUSD/XAGUSD/ETH/BTC ở 1m/5m/15m/45m. Chỉ dữ liệu TV; mọi chart quan sát có nhãn Indicative data. Đây là khảo sát trên nguồn tài khoản đang được cấp, chưa chứng nhận dữ liệu thời gian thực/nguồn chính thống đủ quyền.

Nguồn phép thử: `nghien-cuu/tradingview_profiles.pine`, commit 7bcd116. ST ATR 7/10/14 × hệ số 2/3/4; vào/thoát mở nến sau tín hiệu đóng, thoát khi ST đảo. Cổ phiếu BUY/THOÁT, mã khác hai chiều. Chuẩn hoá kết quả theo ATR14 tại tín hiệu vào; không tính tiền, phí hoặc giả định danh mục đầu tư. Sụt giảm chỉ tính chuỗi lệnh đóng; Noise3 chỉ đếm lệnh lỗ đảo trong 3 nến, không đại diện toàn bộ nhiễu.

Chia 70/15/15 theo số nến tải, warmup 200, loại lệnh cắt ranh giới/chưa thoát. Độ dài và ngày bắt đầu khác theo nguồn/mã, có trong bằng chứng gốc. Không cộng các mã khác cửa sổ thành một kiểm chứng ngành đồng thời. Cửa sổ giữ lại đã được xem trong khảo sát nên không gọi là ngoài mẫu chưa đụng.

Cột ứng viên chọn tổng biến độngATR cao nhất ở tập xác nhận, khóa lựa chọn rồi báo kết quả đoạn sau. Đây là phép đo độ bền, không tự áp tham số thắng vào sản phẩm. Ngưỡng ban đầu 30 lệnh mỗi đoạn xác nhận/giữlại chưa đủ ở phần lớn trường hợp. Các chỉ số RSI/WaveTrend/EMA/TP chưa được xác nhận đã tối ưu từ lưới ST này.

| Nguồn / mã | Khung | ST10/3: N xác nhận / sau | ST10/3: TB ATR xác nhận / sau | Ứng viên theo xác nhận | TB ATR đoạn sau của ứng viên |
| --- | --- | ---: | ---: | --- | ---: |
| OANDA:EURUSD | 1 | 25 / 27 | 0.675 / -0.793 | ST7/3 | -0.907 |
| OANDA:EURUSD | 5 | 19 / 18 | -0.286 / 2.914 | ST14/4 | 3.748 |
| OANDA:EURUSD | 15 | 18 / 19 | 0.890 / -0.558 | ST14/2 | -0.570 |
| OANDA:EURUSD | 45 | 18 / 20 | 0.465 / 0.494 | ST7/2 | -0.555 |
| OANDA:XAUUSD | 1 | 16 / 19 | -1.331 / 0.343 | ST7/2 | 0.525 |
| OANDA:XAUUSD | 5 | 18 / 16 | -1.056 / 0.668 | ST7/2 | -0.099 |
| OANDA:XAUUSD | 15 | 15 / 19 | 0.124 / -0.700 | ST10/2 | -0.248 |
| OANDA:XAUUSD | 45 | 16 / 17 | 0.641 / 1.151 | ST14/2 | 1.539 |
| OANDA:XAGUSD | 1 | 17 / 17 | -0.203 / 1.452 | ST14/3 | 1.235 |
| OANDA:XAGUSD | 5 | 20 / 14 | -1.309 / 2.627 | ST10/2 | 0.302 |
| OANDA:XAGUSD | 15 | 14 / 18 | 0.676 / 0.097 | ST14/3 | -0.067 |
| OANDA:XAGUSD | 45 | 18 / 18 | 1.024 / 1.578 | ST7/3 | 1.583 |
| BINANCE:ETHUSDT | 1 | 24 / 14 | -1.058 / 3.878 | ST7/4 | 6.486 |
| BINANCE:ETHUSDT | 5 | 14 / 17 | 1.168 / -0.710 | ST14/2 | 0.195 |
| BINANCE:ETHUSDT | 15 | 17 / 17 | -0.059 / -0.164 | ST7/2 | 0.008 |
| BINANCE:ETHUSDT | 45 | 15 / 16 | 0.959 / -0.246 | ST14/2 | 1.211 |
| BINANCE:BTCUSDT | 1 | 28 / 14 | -1.275 / 4.011 | ST10/4 | 7.709 |
| BINANCE:BTCUSDT | 5 | 14 / 17 | 1.346 / -0.344 | ST7/2 | -0.218 |
| BINANCE:BTCUSDT | 15 | 19 / 15 | 0.384 / -0.276 | ST10/2 | 0.141 |
| BINANCE:BTCUSDT | 45 | 14 / 14 | 1.477 / 1.950 | ST10/3 | 1.950 |
| BATS:MSFT | 1D | 11 / 10 | 0.809 / 0.843 | ST7/2 | 0.717 |
| BATS:AAPL | 1D | 9 / 12 | 1.939 / 0.847 | ST7/2 | 1.320 |
| BATS:GOOGL | 1D | 12 / 9 | -0.265 / 4.027 | ST7/2 | 2.639 |
| BATS:META | 1D | 5 / 9 | 7.566 / -0.057 | ST14/3 | 0.432 |
| BATS:AMZN | 1D | 12 / 11 | -0.256 / 0.478 | ST7/2 | 0.124 |
| BATS:NVDA | 1D | 11 / 11 | 3.809 / 2.769 | ST10/2 | -0.078 |
| BATS:AMD | 1D | 11 / 11 | 0.610 / 3.217 | ST10/2 | 1.869 |
| BATS:AVGO | 1D | 10 / 10 | 2.506 / 1.423 | ST14/3 | 1.381 |
| BATS:INTC | 1D | 14 / 14 | -1.412 / 1.030 | ST7/2 | 1.022 |
| BATS:ORCL | 1D | 12 / 11 | 1.201 / 2.162 | ST7/3 | 2.244 |
| BATS:JPM | 1D | 11 / 13 | -0.914 / -0.618 | ST7/4 | -0.475 |
| BATS:BAC | 1D | 12 / 11 | -0.467 / 1.379 | ST7/4 | -0.011 |
| BATS:WFC | 1D | 11 / 13 | -0.049 / 0.444 | ST7/3 | 0.010 |
| BATS:V | 1D | 11 / 8 | -1.157 / 1.418 | ST14/3 | 1.580 |
| BATS:MA | 1D | 12 / 8 | -0.855 / 0.595 | ST14/3 | -0.190 |
| BATS:WMT | 1D | 14 / 9 | -0.765 / 2.799 | ST10/4 | 6.363 |
| BATS:COST | 1D | 10 / 8 | 2.178 / 0.829 | ST14/2 | 1.195 |
| BATS:PG | 1D | 10 / 11 | 0.841 / -0.607 | ST14/3 | -0.407 |
| BATS:KO | 1D | 9 / 9 | 0.185 / 3.019 | ST10/2 | 0.589 |
| BATS:PEP | 1D | 8 / 13 | 1.426 / -0.846 | ST14/3 | -0.873 |
| BATS:JNJ | 1D | 11 / 9 | -0.508 / 3.606 | ST10/2 | 0.765 |
| BATS:ABBV | 1D | 6 / 7 | 2.709 / -0.297 | ST10/3 | -0.297 |
| BATS:MRK | 1D | 11 / 10 | 0.266 / -0.358 | ST10/3 | -0.358 |
| BATS:UNH | 1D | 10 / 11 | 0.817 / -0.230 | ST10/2 | -0.255 |
| BATS:XOM | 1D | 11 / 10 | 1.094 / 1.909 | ST10/3 | 1.909 |
| BATS:CSCO | 1D | 9 / 13 | 0.914 / 0.508 | ST14/4 | 1.355 |
| BATS:VZ | 1D | 14 / 11 | -2.209 / -0.076 | ST10/2 | -0.619 |
| BATS:T | 1D | 9 / 9 | -1.571 / 0.945 | ST14/2 | 0.923 |
| BATS:BA | 1D | 10 / 11 | 0.277 / -0.737 | ST10/3 | -0.737 |
| BATS:LMT | 1D | 10 / 11 | 0.362 / 2.210 | ST7/4 | 2.751 |
| BATS:NFLX | 1D | 10 / 10 | 1.281 / 0.354 | ST7/4 | 0.956 |

Kết quả chọn theo xác nhận: **18/51 ứng viên âm ở đoạn sau; 23/51 thấp hơn tổng ATR của ST10/3 ở đoạn sau**. 0/51 đạt đồng thời 30 lệnh mỗi đoạn và kỳ vọng dương ở cả hai đoạn; đạt ngưỡng này cũng chưa thay cho kiểm cuốn chiếu/nguồn/phản ứng realtime.

Ví dụ khác biệt: NVDA 1D chọn ST10/2 theo xác nhận nhưng đoạn sau yếu hơn 10/3; EURUSD 45m chọn ST7/2 theo xác nhận nhưng đoạn sau âm. XAUUSD 45m có ứng viên 7/3 và 14/2 đáng kiểm tiếp; không áp kết quả này cho XAGUSD hoặc mọi khung. Các ví dụ đều là phát hiện trong tập đã xem, chưa là mặc định tối ưu.

Đặc thù từng cổ phiếu từ 60 phiên trên đúng nguồn BATS 1D, giá trị thực `mean(close×volume)` khác đại lượng giá×AVG30 ở danh mục ban đầu. CV = độ lệch chuẩnKL / KL bình quân; CV thấp hơn thể hiện KL đều hơn trong cửa sổ này. ATR% đo biên biến động, không là chỉ số lợi nhuận.

| Nhóm | Mã TV | AVG giá×KL 60D (tỷ USD) | CV KL60 | ATR14/giá % | Gap/ATR TB60 |
| --- | --- | ---: | ---: | ---: | ---: |
| Phần mềm / đám mây | BATS:MSFT | 13.04 | 0.316 | 3.622 | 0.332 |
| Phần mềm / đám mây | BATS:ORCL | 4.31 | 0.504 | 6.958 | 0.311 |
| Thiết bị / hạ tầng mạng | BATS:AAPL | 14.76 | 0.341 | 2.170 | 0.320 |
| Thiết bị / hạ tầng mạng | BATS:CSCO | 2.25 | 0.352 | 3.899 | 0.320 |
| Nền tảng quảng cáo | BATS:META | 13.73 | 0.446 | 3.769 | 0.298 |
| Nền tảng quảng cáo | BATS:GOOGL | 10.59 | 0.527 | 3.847 | 0.395 |
| Bán dẫn | BATS:NVDA | 37.26 | 0.743 | 7.914 | 0.536 |
| Bán dẫn | BATS:AMD | 15.66 | 0.488 | 8.812 | 0.472 |
| Bán dẫn | BATS:INTC | 9.57 | 0.493 | 8.030 | 0.419 |
| Bán dẫn | BATS:AVGO | 9.18 | 0.395 | 5.497 | 0.474 |
| Thương mại điện tử | BATS:AMZN | 11.03 | 0.379 | 3.440 | 0.397 |
| Bán lẻ thiết yếu | BATS:WMT | 2.75 | 0.328 | 2.159 | 0.374 |
| Bán lẻ thiết yếu | BATS:COST | 2.48 | 0.317 | 1.806 | 0.386 |
| Hàng tiêu dùng thiết yếu | BATS:KO | 1.71 | 0.258 | 1.816 | 0.434 |
| Hàng tiêu dùng thiết yếu | BATS:PG | 1.51 | 0.333 | 1.554 | 0.446 |
| Hàng tiêu dùng thiết yếu | BATS:PEP | 1.31 | 0.368 | 2.114 | 0.384 |
| Ngân hàng | BATS:JPM | 2.50 | 0.346 | 2.489 | 0.375 |
| Ngân hàng | BATS:BAC | 2.02 | 0.380 | 2.465 | 0.382 |
| Ngân hàng | BATS:WFC | 1.12 | 0.367 | 2.802 | 0.359 |
| Thanh toán | BATS:V | 2.71 | 0.397 | 1.952 | 0.324 |
| Thanh toán | BATS:MA | 1.92 | 0.285 | 1.967 | 0.313 |
| Dược phẩm | BATS:JNJ | 2.09 | 0.326 | 2.423 | 0.335 |
| Dược phẩm | BATS:ABBV | 1.51 | 0.324 | 2.108 | 0.302 |
| Dược phẩm | BATS:MRK | 1.50 | 0.426 | 2.691 | 0.263 |
| Dịch vụ / bảo hiểm y tế | BATS:UNH | 2.42 | 0.499 | 3.493 | 0.276 |
| Năng lượng | BATS:XOM | 2.29 | 0.358 | 2.474 | 0.394 |
| Viễn thông | BATS:VZ | 1.12 | 0.486 | 2.251 | 0.426 |
| Viễn thông | BATS:T | 1.09 | 0.415 | 2.700 | 0.446 |
| Hàng không / quốc phòng | BATS:BA | 1.54 | 0.697 | 3.213 | 0.232 |
| Hàng không / quốc phòng | BATS:LMT | 0.76 | 0.428 | 2.381 | 0.289 |
| Nội dung trực tuyến | BATS:NFLX | 2.68 | 0.387 | 3.286 | 0.309 |

Ứng dụng: tách ngành/nhóm để hình thành giả thuyết, sau đó kiểm riêng từng mã/nguồn/khung. Mã thiếu mẫu không được mang tham số của mã cùng ngành sang rồi gọi đã tối ưu. Bản 1.4.0 có lựa chọn Cá nhân hoá khảo sát, mặc định bật theo yêu cầu; tắt hoặc ngoài phạm vi hồ sơ dùng mốc chuẩn/tay. Các thay đổi giao diện không được mô tả thành đã tăng lợi nhuận.

Bằng chứng gốc: [cổ phiếu](kiem-chung-1.4.0/tv-profiles-stocks-2026-12-13.txt), [năm mã/bốn khung](kiem-chung-1.4.0/tv-profiles-core-2026-12-13.txt). Tái tạo báo cáo/CSV bằng `python3 scripts/analyze_tv_profiles.py`.

Mặc định khảo sát có lựa chọn: **Cá nhân hoá**, bật mặc định; tắt dùng tham số tay. Sàng cả ba đoạn đã xem theo tiêu chí trongJSON, chọn tổng ATR xác nhận cao nhất trong các bộ qua sàng. Đây là mức thử nghiệm, khác ngưỡng kiểm chứng mạnh30 lệnh mỗi đoạn. Chưa có kết quả theo dõi giai đoạn mới.

| Đúng nguồn/mã/khung | ST khảo sát | N xác nhận/sau | TổngATR khảo sát xác nhận/sau | DD đóng xác nhận/sau |
| --- | --- | ---: | ---: | ---: |
| OANDA:XAUUSD 45 | 14/2 | 25/26 | 34.19/40.02 | 6.46/7.30 |
| OANDA:XAGUSD 45 | 7/3 | 18/18 | 25.57/28.50 | 9.76/12.45 |
| BINANCE:ETHUSDT 45 | 14/2 | 28/22 | 16.00/26.65 | 10.72/7.89 |
| BATS:COST 1D | 14/2 | 16/19 | 32.07/22.71 | 2.23/7.29 |

Chỉ biểu đồ chuẩn, đúng phiên regular/chiều đã đo, lọc tham chiếu và thoát LTF riêng tắt. Ngoài phạm vi dùng cơ sở. Lịch sử Pine với hồ sơ cố định mới là tái mô phỏng; không là ngoài mẫu. [Hồ sơ và tiêu chí](../cau-hinh/ho-so-tham-so-tv.json).

Phép thử vào sớm:20 ngữ cảnh ×9 ý tưởng, cùng SL2ATR/TP3ATR của khung benchmark đã đóng, mở nến kế, giới hạn 12 giờ giao dịch theo số nến; chạm SL/TP cùng nến tính SL trước. Khác cách thoát ST/TP động của sản phẩm, nên chưa dùng để tự đổi điều kiện vào sớm. Các số liệu của khung/nguồn chồng nhau không cộng thành lợi nhuận độc lập.

| Nguồn/khung | STbenchmark: N/TB R | STlocal+MA co: N/TB R | Hồi RSI/WT: N/TB R |
| --- | ---: | ---: | ---: |
| OANDA:EURUSD 1 | 1/1.500 | 1/1.500 | 3/0.667 |
| OANDA:EURUSD 5 | 4/0.372 | 8/0.151 | 15/0.173 |
| OANDA:EURUSD 15 | 12/0.160 | 22/0.425 | 32/0.171 |
| OANDA:EURUSD 45 | 38/0.428 | 28/0.266 | 46/0.010 |
| OANDA:XAUUSD 1 | 1/0.264 | 3/0.133 | 2/-0.513 |
| OANDA:XAUUSD 5 | 5/0.253 | 10/0.796 | 14/0.122 |
| OANDA:XAUUSD 15 | 15/0.275 | 22/-0.047 | 39/0.089 |
| OANDA:XAUUSD 45 | 35/0.035 | 22/0.089 | 45/0.104 |
| OANDA:XAGUSD 1 | 2/-1.000 | 2/0.250 | 3/0.667 |
| OANDA:XAGUSD 5 | 8/-0.569 | 12/0.722 | 17/0.613 |
| OANDA:XAGUSD 15 | 15/0.091 | 20/0.412 | 33/0.088 |
| OANDA:XAGUSD 45 | 37/0.137 | 25/0.208 | 53/-0.035 |
| BINANCE:ETHUSDT 1 | 0/— | 1/1.500 | 3/0.667 |
| BINANCE:ETHUSDT 5 | 2/0.737 | 8/-0.449 | 13/0.078 |
| BINANCE:ETHUSDT 15 | 12/-0.236 | 16/-0.117 | 25/0.053 |
| BINANCE:ETHUSDT 45 | 32/-0.174 | 23/-0.082 | 37/0.197 |
| BINANCE:BTCUSDT 1 | 0/— | 3/0.179 | 3/0.210 |
| BINANCE:BTCUSDT 5 | 3/1.031 | 10/-0.112 | 14/-0.027 |
| BINANCE:BTCUSDT 15 | 9/0.307 | 13/-0.579 | 32/-0.123 |
| BINANCE:BTCUSDT 45 | 30/0.189 | 27/0.229 | 45/0.177 |

N nhỏ không thể xác nhận tỉ lệ thắng. Lọc MA co có thể bỏ nhịp; chưa áp như cửa bắt buộc. [Bằng chứng vào sớm](kiem-chung-1.4.0/tv-early-core-2026-12-13.txt), [CSV](kiem-chung-1.4.0/tv-early-results.csv).

## Đợt 3 (16/12/2026): công cụ kỹ thuật, hội tụ, số ★, giờ biến động — theo nhóm mã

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

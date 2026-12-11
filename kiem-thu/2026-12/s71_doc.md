# Thống kê kiểm chứng secPhan v3.3 (lướt 45')

Kiểm thử trên dữ liệu quá khứ từ 01/2020 đến 11/2026. Mỗi lệnh tính bằng R, với 1R là số tiền mất nếu chạm SL. Kết quả là R cộng dồn từng lệnh (không lãi kép), **đã trừ phí và swap giả định**. Cách mô phỏng: vào lệnh ở giá mở nến 45' kế tiếp sau khi nến tín hiệu đóng; nếu giá mở vượt qua SL thì tính theo giá mở; nến 45' dựng theo giờ UTC giống robot.

## Tóm tắt

| Mã | Số lệnh | Tỉ lệ thắng | Cộng R | R TB/lệnh | Hệ số lời | Sụt vốn lớn nhất | Chuỗi thua dài nhất | Số năm có lời |
|---|---|---|---|---|---|---|---|---|
| BTC | 1.474 | 31% | +231,6R | +0,16 | 1,26 | 30,5R | 18 lệnh | 6/7 |
| ETH | 3.146 | 32% | +198,7R | +0,06 | 1,11 | 58,0R | 17 lệnh | 6/7 |
| Vàng | 503 | 35% | +111,4R | +0,22 | 1,45 | 22,6R | 12 lệnh | 6/7 |
| **Cả 3** | **5.123** | | **+541,7R** | | | | | |

Hệ số lời là tổng lời chia tổng lỗ. Ở cả ba mã, khoảng 2/3 số lệnh thua, nhưng lệnh thua thường mất không quá 1R. Lời đến từ một số ít nhịp lớn được giữ tới khi Supertrend đổi chiều.

## Theo từng năm

### BTC (quy chiếu 4 giờ, hệ số 2, SL 2 ATR)

| Năm | Số lệnh | Tỉ lệ thắng | Cộng R | R TB/lệnh | Lệnh lời nhất | Lệnh lỗ nặng nhất | Sụt vốn lớn nhất | Giữ TB |
|---|---|---|---|---|---|---|---|---|
| 2020 | 178 | 27% | +48,8R | +0,27 | +19,9R | -2,4R | 19,3R | 18,5 giờ |
| 2021 | 213 | 37% | +44,0R | +0,21 | +8,0R | -1,1R | 10,7R | 16,6 giờ |
| 2022 | 205 | 28% | -4,5R | -0,02 | +10,4R | -1,6R | 22,1R | 15,9 giờ |
| 2023 | 212 | 30% | +30,2R | +0,14 | +17,0R | -3,8R | 17,7R | 14,6 giờ |
| 2024 | 226 | 32% | +55,7R | +0,25 | +25,8R | -2,4R | 13,4R | 13,9 giờ |
| 2025 | 247 | 30% | +19,0R | +0,08 | +12,0R | -3,7R | 22,6R | 14,5 giờ |
| 2026 | 193 | 28% | +38,3R | +0,20 | +47,0R | -1,7R | 30,5R | 14,0 giờ |
| **Tổng** | **1474** | **31%** | **+231,6R** | **+0,16** | | | **30,5R** | |

### ETH (không lọc quy chiếu, hệ số 2, SL 2 ATR)

| Năm | Số lệnh | Tỉ lệ thắng | Cộng R | R TB/lệnh | Lệnh lời nhất | Lệnh lỗ nặng nhất | Sụt vốn lớn nhất | Giữ TB |
|---|---|---|---|---|---|---|---|---|
| 2020 | 420 | 32% | +47,0R | +0,11 | +12,2R | -1,9R | 15,0R | 18,0 giờ |
| 2021 | 482 | 32% | +6,4R | +0,01 | +10,5R | -1,6R | 17,4R | 15,7 giờ |
| 2022 | 446 | 35% | +61,0R | +0,14 | +12,6R | -1,8R | 13,6R | 17,4 giờ |
| 2023 | 448 | 29% | -10,3R | -0,02 | +15,8R | -1,6R | 58,0R | 17,1 giờ |
| 2024 | 454 | 33% | +46,6R | +0,10 | +17,1R | -2,4R | 17,5R | 17,0 giờ |
| 2025 | 494 | 30% | +6,4R | +0,01 | +15,7R | -2,6R | 41,4R | 15,5 giờ |
| 2026 | 402 | 30% | +41,8R | +0,10 | +37,5R | -2,5R | 43,9R | 16,1 giờ |
| **Tổng** | **3146** | **32%** | **+198,7R** | **+0,06** | | | **58,0R** | |

### Vàng (quy chiếu 3 giờ, hệ số 3, SL 3 ATR)

| Năm | Số lệnh | Tỉ lệ thắng | Cộng R | R TB/lệnh | Lệnh lời nhất | Lệnh lỗ nặng nhất | Sụt vốn lớn nhất | Giữ TB |
|---|---|---|---|---|---|---|---|---|
| 2020 | 65 | 32% | +37,1R | +0,57 | +21,3R | -1,1R | 8,6R | 53,0 giờ |
| 2021 | 78 | 32% | -5,6R | -0,07 | +5,8R | -1,1R | 16,3R | 38,6 giờ |
| 2022 | 83 | 35% | +7,1R | +0,09 | +8,2R | -1,2R | 7,2R | 37,1 giờ |
| 2023 | 69 | 43% | +25,4R | +0,37 | +5,5R | -2,4R | 10,8R | 43,6 giờ |
| 2024 | 68 | 32% | +12,5R | +0,18 | +13,0R | -1,1R | 7,4R | 41,6 giờ |
| 2025 | 79 | 34% | +14,1R | +0,18 | +9,0R | -1,0R | 8,9R | 41,9 giờ |
| 2026 | 61 | 39% | +20,7R | +0,34 | +8,7R | -1,9R | 6,1R | 44,2 giờ |
| **Tổng** | **503** | **35%** | **+111,4R** | **+0,22** | | | **22,6R** | |

## Kiểm độ bền

| Phép thử | BTC | ETH | Vàng | Ý nghĩa |
|---|---|---|---|---|
| Kết quả chuẩn | +231,6R | +198,7R | +111,4R | |
| Phí gấp đôi | +138,0R | +66,0R | +102,3R | Vẫn có lời. ETH nhạy phí nhất vì nhiều lệnh. |
| Không tính swap | +277,4R | +270,6R | +126,1R | Swap qua đêm ăn khoảng 15–70R. |
| Phần lời từ 5% lệnh lời nhất | +646R | +1.042R | +166R | Bỏ 5% lệnh tốt nhất thì cả ba đều lỗ. Phải vào **đủ mọi lệnh**, không được chọn lệnh. |
| Dời mốc nến 45' (s58) | +251 / +111 / +147R | ổn định | ổn định | BTC rất nhạy mốc nến. Trên sàn Pepperstone, BTC có thể chỉ được khoảng một nửa. |
| Năm lỗ | 2022 (−4,5R) | 2023 (−10,3R) | 2021 (−5,6R) | Mỗi mã có 1 năm lỗ nhẹ. Chưa năm nào lỗ nặng. |

## Các phương án khác đã thử nhưng kém hơn

- **Khung 15' và 5' tự vào và tự thoát lệnh (s69):** 5' lỗ với mọi quy chiếu. 15' chỉ ngang 45' nhưng sụt vốn gấp 2 đến 4 lần.
- **Khung nhỏ chỉ chọn điểm vào, thoát theo 45' (s70):** không lời hơn trên mỗi R rủi ro. Lệnh con thực chất chỉ là nhồi thêm rủi ro.
- **Thêm cách vào lệnh để bắt các nhịp bị lỡ (s66):** cả 5 cách thử đều làm giảm tổng R.
- **Vào cả các lệnh ngược quy chiếu (s55):** BTC −119R, vàng −60R, nên giữ bộ lọc quy chiếu. Riêng ETH bỏ lọc thì tốt hơn.
- **Chốt lời từng phần ở TP (s60):** lời giảm mạnh, năm xấu lỗ sâu hơn, nên giữ cả lệnh.
- **Chế độ phá vỡ đỉnh và đáy (s64):** +127R, so với +722R của Supertrend trong cùng phép thử.

## Khớp giữa TradingView, robot và kiểm thử

- TradingView v3.3.0 cho cùng 84 lệnh và +6,32R như v3.2.1 trên cùng một biểu đồ, nên tín hiệu không đổi giữa hai bản.
- Logic robot dịch sang Python trùng 100% giờ vào lệnh với kiểm thử (s62). Tín hiệu BTC lúc 07/12 19:00 và 08/12 21:15 trên TradingView cũng trùng với Python.
- **Chưa có số liệu thật:** robot chưa chạy trên demo. Khi chạy, nhật ký `secPhan-nhatky-<tài khoản>.csv` sẽ là thống kê thật để đối chiếu với bảng này.

## Giới hạn cần biết

- **Tham số chọn trên chính dữ liệu này.** Hệ số, SL và quy chiếu được chọn trên cùng giai đoạn 2020–2026, nên kết quả thật thường thấp hơn.
- **Dữ liệu khác sàn.** Kiểm thử dùng giá Bitstamp, Binance và vàng 1 phút công khai, không phải giá Pepperstone. Riêng BTC lệch nhiều do mốc nến.
- **Phí và swap là giả định:** BTC và ETH 0,06% mỗi lượt khứ hồi, vàng 0,012%. Swap BTC và ETH 18%/năm, vàng 4%/năm, tính trên giá trị lệnh.
- **Tỉ lệ thắng thấp (31–35%).** Có thể gặp chuỗi 12 đến 18 lệnh thua liên tiếp, đó là bình thường với hệ thống theo xu hướng này.

## Nguồn dữ liệu và mã

- **BTC:** nến phút Bitstamp, kho công khai ff137/bitstamp-btcusd-minute-data.
- **ETH:** Binance, kho công khai parshant231234-eng và data.binance.vision.
- **Vàng:** nến 1 phút XAUUSD, kho công khai parshant65-lang.
- **Mã kiểm thử:** s15 đến s62 trên GitHub (kiem-thu/2026-12). s64 đến s71 trên OneDrive > Claude > secPhan > kiem-thu-bo-sung. Bảng này do s71.py tạo.

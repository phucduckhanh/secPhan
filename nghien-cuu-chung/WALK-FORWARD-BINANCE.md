# Walk-forward Supertrend trên Binance

Mô phỏng trên nến Spot, phí khứ hồi giả định 10 điểm cơ bản. Tham số chọn theo validation của từng cửa sổ. Kết quả OOS gộp chỉ tính lệnh đóng nằm trong cửa sổ. Dữ liệu này chưa xác nhận khớp Pine hoặc MT5.

| Mã | Khung | Tham số từng cửa sổ | Lệnh OOS | E ứng viên (R) | E đối chứng (R) | Sụt vốn ứng viên (R) |
|---|---|---|---:|---:|---:|---:|
| BTCUSDT | 1m | 10/3, 10/3, 10/3, 10/3 | 2671 | -1.108 | -1.108 | 2964.317 |
| BTCUSDT | 5m | 10/3, 10/3, 10/3, 10/3 | 331 | -0.420 | -0.420 | 142.295 |
| BTCUSDT | 15m | 10/3, 20/5, 10/3, 20/5 | 61 | -0.176 | -0.305 | 21.512 |
| BTCUSDT | 45m | 10/2.5, 14/2, 10/2.5, 10/2.5 | 33 | -0.030 | -0.128 | 4.309 |
| BTCUSDT | 1h | 14/2, 14/2, 10/3, 10/3 | 23 | -0.040 | -0.265 | 4.934 |
| BTCUSDT | 4h | 10/3, 10/3, 10/3, 10/3 | 3 | -1.090 | -1.090 | 3.269 |
| BTCUSDT | 1D | Thiếu nến | — | — | — | — |
| BTCUSDT | 1W | Thiếu nến | — | — | — | — |
| ETHUSDT | 1m | 10/3, 10/3, 10/3, 10/3 | 2100 | -0.690 | -0.690 | 1451.864 |
| ETHUSDT | 5m | 20/5, 10/3, 10/3, 10/3 | 253 | -0.241 | -0.287 | 64.105 |
| ETHUSDT | 15m | 20/5, 20/5, 10/3, 20/5 | 41 | 0.048 | -0.151 | 4.387 |
| ETHUSDT | 45m | 10/2.5, 14/2, 14/2, 14/2 | 37 | 0.134 | 0.214 | 6.055 |
| ETHUSDT | 1h | 14/2, 10/3, 10/3, 14/2 | 32 | -0.265 | -0.421 | 10.959 |
| ETHUSDT | 4h | 10/3, 10/3, 10/3, 10/3 | 1 | -1.145 | -1.145 | 1.145 |
| ETHUSDT | 1D | Thiếu nến | — | — | — | — |
| ETHUSDT | 1W | Thiếu nến | — | — | — | — |
| SOLUSDT | 1m | 10/3, 10/3, 10/3, 10/3 | 1840 | -0.397 | -0.397 | 737.095 |
| SOLUSDT | 5m | 14/2, 10/3, 10/3, 10/3 | 362 | -0.271 | -0.273 | 102.943 |
| SOLUSDT | 15m | 20/5, 10/2.5, 20/5, 20/5 | 53 | -0.201 | -0.047 | 16.920 |
| SOLUSDT | 45m | 10/2.5, 14/2, 14/2, 14/2 | 29 | 0.406 | 0.119 | 4.445 |
| SOLUSDT | 1h | 10/3, 10/3, 10/3, 14/2 | 23 | -0.062 | -0.098 | 3.000 |
| SOLUSDT | 4h | 10/3, 10/3, 10/3, 10/3 | 1 | -0.657 | -0.657 | 0.657 |
| SOLUSDT | 1D | Thiếu nến | — | — | — | — |
| SOLUSDT | 1W | Thiếu nến | — | — | — | — |

[Báo cáo chi tiết](doi-chieu/binance-chart-walk-forward-20261218.json) chứa PF, MFE, MAE, precision, recall, độ trễ và các cửa sổ. Đối chứng dùng tham số Supertrend của hồ sơ secPhan, chưa mô phỏng toàn bộ secPhan. Chưa tính spread, swap, trượt giá hoặc giới hạn bán khống. Các tham số từng cửa sổ chỉ phục vụ nghiên cứu.

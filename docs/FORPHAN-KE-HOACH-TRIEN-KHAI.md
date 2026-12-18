# forPhan — phương án triển khai tiếp

## Phương án được chọn

1. Giữ `forPhan` và `secPhan` độc lập; dùng cùng dữ liệu, provider, timezone,
   phí, slippage và quy tắc vào/thoát.
2. Dùng raw OHLC Binance cho `BINANCE:BTCUSDT` và `BINANCE:ETHUSDT` 45m.
   Khung 45m được tạo từ ba nến 15m liên tiếp; giữ lại cả nguồn 15m.
3. Port các biểu thức Pine có ảnh hưởng tín hiệu sang Python theo từng lớp:
   Supertrend/ATR → EMA/volume/momentum → breakout → Event Engine → trade
   evaluator. Mỗi lớp phải có fixture và test, không dùng proxy để mở gate.
4. Với `OANDA:XAUUSD` và mã Mỹ, chỉ chạy khi có OHLC đúng provider; không
   dùng Binance hay nguồn khác để thay thế.
5. Chạy 3 mode trên cùng cửa sổ dữ liệu, chọn tham số chỉ trên in-sample,
   khóa lại ở validation, rồi báo cáo out-of-sample.

## Điều kiện dừng

- Không có raw OHLC đủ warm-up hoặc có gap: dừng dataset đó.
- Tín hiệu Python không khớp fixture/Pine: dừng comparison.
- Thiếu comparison hoặc walk-forward: không tag/release `forPhan v1.0.0`.

Kiểm tra nhanh bằng `python3 scripts/forphan_gate_report.py`.

Môi trường kiểm thử nghiên cứu dùng `python3 -m pip install -r
requirements-research.txt`; các dependency này chỉ phục vụ kiểm thử/phân
tích, không thay thế biên dịch Pine trên TradingView.

## Signal export

`tradingview/secPhan.pine` có ba plot ẩn dành cho xuất dữ liệu chart:
`forPhan export event code`, `forPhan export event price` và `forPhan export
event time`. Bit code được ghi ngay trên nến phát sinh sự kiện. Sau khi dán
file mới vào Pine Editor và compile, dùng chức năng Export chart data để lấy
CSV; không dùng giá nhìn trên màn hình thay thế cho CSV. CSV đó là đầu vào cho
`scripts/compare_signal_exports.py` sau khi tách thành event rows.

## Tiêu chí chọn mặc định

Không có một mode “tối ưu nhất” chung chỉ từ BTC/ETH hoặc từ proxy. Bộ chọn
chỉ cho phép đề xuất mặc định khi cùng một mode đồng thời đạt OOS expectancy
 dương, PF > 1, drawdown dưới ngưỡng, có comparison đo được và vượt secPhan ở
 mọi context đã đăng ký. Nếu các mã chọn mode khác nhau, giữ mặc định an toàn
 và báo `NO_DEFAULT`; cấu hình theo mã được ưu tiên.

# Lịch sử phiên bản forPhan

Mỗi bản ghi dòng `Học từ: <sản phẩm> vX.Y.Z — <điều đã học>` (hoặc `Học từ: không`). Tag: `forPhan-vX.Y.Z`.

## 1.0.0 — chưa phát hành (đang qua cổng phát hành)

Học từ: secPhan v2.0.0 — toàn bộ nền chỉ báo (Supertrend BUY/SELL, SL, TP động, bảng nhiều khung, thoát theo mã → loại, hồ sơ Supertrend 4 mã); secPhan v2.1.0 — Supertrend theo loại × khung (Mỹ + Chỉ số 4h 20/5, Crypto 45m 10/2,5; đợt 9).

- Nhận diện `forPhan v1.0.0`; alert, nhãn và bản quyền riêng.
- 3 chế độ mục tiêu advisory: Bắt nhịp mạnh (breakout 10), Cân bằng (20, mặc định), Bảo toàn (30); không thay BUY/SELL lõi.
- Cảnh báo sớm, tiếp diễn/breakout, vào lại sau pullback EMA50: mặc định tắt, không tạo vị thế.
- Hàng Xu hướng 7 khung (1m, 5m, 15m, 45m, 4h, 1D, 1W), tự bỏ khung trùng.
- `scale = scale.none` để chỉ báo bám thang giá khi kéo chart (sửa cùng lúc với secPhan, 18/12/2026).
- Event engine với định danh sự kiện ổn định; ba plot ẩn xuất CSV (`forPhan export event code/price/time`) để so sánh với secPhan.
- Hồ sơ rủi ro 5 loại tài sản (SL cấu trúc + ATR, TP tối đa/bậc thang, trailing) và chính sách thoát mã → loại → khung: chỉ cấu hình, mặc định tắt.
- Biên nhận: biên dịch/hiển thị trên TV (BTCUSD 45m, người dùng xác nhận 18/12/2026, commit `1a93c2e`); OHLC thô Binance BTC/ETH 45m. Còn thiếu: so sánh với secPhan, walk-forward.
- 18/12/2026: chuyển từ nhánh `forPhan` vào thư mục `forPhan/` của `main`; dữ liệu Binance sang `du-lieu/binance/`.

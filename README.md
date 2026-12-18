# robPhan — robot MT5 theo tín hiệu secPhan

Nhánh `robPhan` của kho [phucduckhanh/secPhan](https://github.com/phucduckhanh/secPhan). secPhan (nhánh `main`) là chỉ báo TradingView, phân tích kỹ thuật thuần. robPhan là Expert Advisor MetaTrader 5 tự giao dịch theo tín hiệu đó, thêm phần vốn, rủi ro, phí và thông báo.

## Bản hiện tại: robPhan 1.0.0 (18/12/2026)
- Tín hiệu theo **secPhan 2.1.0**: Supertrend khung giao dịch (mặc định 45') đảo chiều ở nến đã đóng; tham số Supertrend theo mã/loại × khung như ô Cá nhân hoá của secPhan; khung tham chiếu mặc định chỉ xem.
- SL bảo hiểm đặt trên sàn k×ATR14; thoát khi Supertrend đổi chiều ở nến đóng.
- Tổng rủi ro 3% vốn chia BTC 50 / ETH 30 / vàng 20 (mã khác 20) cho các mã đang có lệnh.
- Chi tiết: [docs/LOGIC.md](docs/LOGIC.md). Ghi chú, trạng thái, việc chờ: [docs/NHAT-KY.md](docs/NHAT-KY.md).

## Tệp
- `mt5/robPhan.mq5`: mã nguồn robot.
- `.github/workflows/build-mt5.yml`: dịch .ex5 bằng GitHub Actions (chạy tay), Release `robPhan-vX.Y.Z`.
- `docs/`: logic, nhật ký, lịch sử phiên bản.

Chưa chạy trên tài khoản demo. Chạy demo ít nhất 1–2 tuần trước khi dùng tiền thật.

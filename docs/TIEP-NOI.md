# Bàn giao dự án robot (11/12/2026)

Từ 11/12/2026 người dùng tách thành 2 dự án riêng: **secPhan** (chỉ báo TradingView, khuyến nghị kỹ thuật thuần, không lợi nhuận/vốn/phí) và **dự án robot** (kho này). Đọc trước: `README.md`, `docs/CHO-CHINH.md`, `docs/LOGIC.md`, `docs/NGHIEN-CUU.md`.

## Hiện trạng
- `mt5/robPhan.mq5` = robot secPhan 3.5.0 đổi tên, robPhan v1.0.0. Logic: Supertrend 45' dựng từ M15 theo mốc UTC, lọc quy chiếu Supertrend(10,3) 3 giờ (crypto 4 giờ, ETH không lọc), vàng hệ số 3 SL 3 ATR, crypto hệ số 2 SL 2 ATR, thoát khi Supertrend đổi chiều hoặc chạm SL; tổng rủi ro 3% vốn chia BTC 50 / ETH 30 / vàng 20; báo khi vốn < 50% gốc hoặc tụt 50% từ đỉnh; báo ✓ mỗi giờ; nhật ký CSV.
- Build .ex5: workflow chỉ chạy tay; trên kho riêng tư lần chạy thử dừng ngay từ đầu (có thể do phút Actions/Billing). Người dùng: "chưa build vội".
- Tài khoản: demo Pepperstone MT5 (cài bản MT5 riêng của Pepperstone, máy Windows). Chưa chạy robot trên demo, chưa so lệnh với TradingView.

## Quy tắc người dùng
- Trả lời tiếng Việt, viết đủ "quy chiếu" (không viết tắt).
- Thảo luận trước khi sửa: ghi chú, chỉ làm khi người dùng nói rõ "làm".
- Thống kê cộng R từng lệnh sau phí + swap; chọn theo phương án lợi nhuận cao nhất, kiểm nhiều mốc nến và theo năm.
- Không đưa tài khoản, mật khẩu, số dư thật vào kho.

## Ghi chú môi trường
- MT5: dùng bản MT5 riêng của Pepperstone (nút "Tải về MT5" trên trang Pepperstone); bản MetaQuotes không đăng nhập được demo Pepperstone. Máy chủ demo: Pepperstone-Demo. Robot chạy trên máy Windows bật liên tục.
- Lệnh robot có thể chốt tay bằng app MT5 điện thoại đăng nhập cùng tài khoản. Tài khoản TradingView của Pepperstone là loại riêng, không thấy lệnh MT5.
- Robot gửi báo push MT5 (✓ mỗi giờ, vốn < 50% gốc, tụt 50% từ đỉnh, lệnh ngược quy chiếu).
- Nguồn dữ liệu kiểm thử: vàng 1' kho công khai parshant65-lang (gold-xauusd-1m), crypto data.binance.vision, CP Mỹ eshaanmattoo/us_stocks. Nhạy mốc nến 45' (Pepperstone dịch mốc ~8 lần/năm).

## Tài liệu khác trong kho
- docs/BANG-GHI-CHU.md: bảng ghi chú chung (mục 1–75) chép từ secPhan; các mục nhóm Vốn/Robot là phần của dự án này.
- docs/LICH-LOC-MA.md: lịch lọc mã theo lợi nhuận (chuyển từ secPhan).
- Dự án chỉ báo TradingView: kho công khai phucduckhanh/secPhan. Khi secPhan xong sẽ nối sang đây để build robot theo.

## Việc chờ: xem `docs/CHO-CHINH.md` (SL 2,5 ATR, dời SL khi có lời, vàng vào sớm nến đảo chiều + khối lượng, phân bổ, so demo).

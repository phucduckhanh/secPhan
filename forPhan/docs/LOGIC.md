# Logic forPhan

Phiên bản: v1.0.1 (đang kiểm chứng).

forPhan dùng nền tín hiệu của secPhan 2.0.0: BUY/SELL khi Supertrend nến đã đóng đảo chiều, SL theo đường Supertrend, TP động, thoát theo mã → loại. Logic đầy đủ của nền này ở `secPhan/docs/LOGIC.md` tại tag [`v2.0.0`](https://github.com/phucduckhanh/secPhan/blob/v2.0.0/docs/LOGIC.md). Tài liệu này chỉ ghi phần forPhan khác.

## Khác với secPhan

1. **Tham số Supertrend:** hồ sơ 4 mã như secPhan 2.0.0, thêm 2 ô theo loại × khung của secPhan 2.1.0 (Mỹ + Chỉ số 4h 20/5; Crypto 45m 10/2,5), ngoài phạm vi dùng 10/3.
2. **Chế độ mục tiêu** (`forPhan: chế độ mục tiêu`): đổi độ dài kênh breakout (Bắt nhịp mạnh 10, Cân bằng 20, Bảo toàn 30) và độ chặt động lượng cho các cảnh báo advisory. Không đổi BUY/SELL/SL/TP lõi.
3. **Cảnh báo advisory** (mặc định tắt, chỉ nến đã đóng):
   - Sớm: chưa có vị thế, giá đóng phá đỉnh/đáy kênh, động lượng và hoạt động cùng hướng.
   - Tiếp diễn: đang giữ vị thế, giá tiếp tục phá biên kênh cùng hướng.
   - Vào lại: pullback về EMA50 rồi đóng nến trở lại cùng hướng.
4. **Chính sách mã → loại → khung** (mặc định tắt): ưu tiên hồ sơ mã, sau đó loại tài sản, cuối cùng khung xem, để chọn cách thoát khung nhỏ.
5. **Hồ sơ rủi ro 5 loại:** SL cấu trúc + ATR, TP tối đa theo dư địa kỹ thuật, TP bậc thang và trailing. Hiện chỉ là cấu hình mô phỏng, chưa nối vào thoát lõi.
6. **Xuất sự kiện:** ba plot ẩn ghi mã bit sự kiện, giá và thời điểm trên nến phát sinh, để Export chart data → `scripts/compare_signal_exports.py`.

### Hiển thị học từ secPhan 2.1.2

Ô Xu hướng tự điều chỉnh chiều rộng và chiều cao theo cỡ chữ khi độ rộng tự động. Kích thước nhập tay vẫn được tôn trọng. ADX14 ở dòng EMA50/200 chỉ cung cấp bối cảnh, không lọc BUY/SELL.

### Nhóm chung và hồ sơ riêng

Nhóm dùng quy tắc chung của forPhan. Hồ sơ riêng đã có trong forPhan được ưu tiên đúng nguồn, mã, khung, phiên và chiều. Bảng thông tin ghi «ST riêng mã» hoặc «ST theo nhóm» ở dòng Nhóm khi phù hợp.

`nghien-cuu/forphan_stock_exit_references.py` lưu 15 quan sát từ secPhan để tham khảo và đối chiếu. Chúng không tham gia tính tín hiệu hay thoát của forPhan. Muốn áp dụng một ý tưởng cần kiểm thử độc lập trên dữ liệu đúng nguồn, so với đối chứng và kiểm tra ngoài mẫu. Hồ sơ ST COST 1D đã có từ trước vẫn giữ nguyên trạng thái khảo sát.

Mã Pine sau thay đổi hiển thị cần được biên dịch lại trên TradingView.

## Cổng phát hành

`python3 forPhan/scripts/check.py --require-release` kiểm tra native compile theo mã băm, OHLC, comparison và walk-forward. Kế hoạch thu mới nằm ở `kiem-thu/native-all-plan-current.json`. Kiểm kê bằng `scripts/native_inbox.py` với thư mục log và hai đường dẫn đầu ra mới. Biên bản cũ chỉ dùng làm lịch sử.

### Hướng chốt ngày 19/12/2026

1. Giữ BUY/SELL xác nhận Supertrend, SL/TP lõi và mặc định Cân bằng. Ba chế độ 10/20/30 chỉ điều chỉnh cảnh báo tham khảo. Tín hiệu sớm và thoát theo khung nhỏ vẫn tắt mặc định.
2. Thu cặp secPhan–forPhan cùng nguồn, mã, khung, nến và thiết lập sau mốc kế hoạch. Ưu tiên BTCUSDT, ETHUSDT, XAUUSD 45m, EURUSD 45m và AAPL/NVDA 4h để kiểm tra quy trình trước. Sau đó hoàn tất phạm vi 96 tổ hợp đã đăng ký.
3. Đo độ trễ, precision, recall, nhịp bỏ sót, expectancy, PF, MFE, MAE và drawdown. Chia theo thời gian, khóa lựa chọn trên tập xác thực và đánh giá ngoài mẫu chưa xem. Cùng điều kiện cho hai chỉ báo.
4. Thử riêng tín hiệu sớm và xác nhận một nến nhỏ đã đóng, vào/ra từng phần, TP thích ứng. Kết quả nghiên cứu lịch sử chưa đủ nhất quán để thay lõi. Tính chi phí theo sản phẩm và tài khoản Exness khi có dữ liệu, gồm spread, commission, swap và trượt giá. Không dùng phí Binance làm phí Exness.
5. Chỉ đổi mặc định khi bằng chứng ngoài mẫu đạt tiêu chí đã đăng ký và drawdown trong giới hạn. Chỉ phát hành khi mọi cổng mở. Sau đó mới đồng bộ robPhan theo phiên bản forPhan đã chốt.

Kết quả so sánh chỉ có giá trị trong phạm vi dữ liệu và chi phí đã kiểm. secPhan giữ độc lập. forPhan là nền cá nhân hoá cho robPhan.

## Kiểm tra trục giá trên TradingView

forPhan dùng `overlay = true` và không khai báo `scale` riêng. Theo [tài liệu Pine](https://www.tradingview.com/pine-script-docs/language/declaration-statements/), mặc định dùng trục giá chính của vùng biểu đồ.

Nếu kéo dọc mà đường chỉ báo không đi cùng nến, mở menu của forPhan → **Pin to Scale** và chọn đúng trục của mã giá. Kiểm tra cả secPhan nếu đang mở đồng thời. Sau đó kéo dọc và phóng to/thu nhỏ, đối chiếu đường Supertrend với mức giá trên trục. Nếu đang dùng bản script cũ, gỡ và thêm lại đúng bản trước khi kiểm. Bảng được neo theo vùng biểu đồ nên giữ nguyên vị trí trên màn hình.

Kiểm thử nguồn chỉ xác nhận khai báo. Việc ghim trục và kéo trên chart cần kiểm tra trực tiếp trong TradingView.

## Giới hạn

Không tính vốn, phí, đòn bẩy hay lợi nhuận tiền (phần đó thuộc robPhan). Không gọi chế độ nào là tối ưu khi chưa có kiểm thử ngoài mẫu.

### Hiển thị tham chiếu và ADX

Ô Tham chiếu được vẽ sau các dòng trong hàng đợi để tránh bị ghi đè. Dòng EMA50/200 ở chế độ Đầy đủ tiêu chí hiển thị ADX14 của khung xem đã đóng. ADX không tham gia điều kiện BUY/SELL. Sau thay đổi nguồn, cần xác nhận biên dịch TradingView và đối chiếu theo mã băm mới.

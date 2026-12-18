# Logic forPhan

Phiên bản: v1.0.0 (chưa phát hành).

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

### Nhóm chung và hồ sơ riêng

Nhóm dùng quy tắc chung của forPhan. Hồ sơ riêng đã có trong forPhan được ưu tiên đúng nguồn, mã, khung, phiên và chiều. Bảng thông tin ghi «ST riêng mã» hoặc «ST theo nhóm» ở dòng Nhóm khi phù hợp.

`nghien-cuu/forphan_stock_exit_references.py` lưu 15 quan sát từ secPhan để tham khảo và đối chiếu. Chúng không tham gia tính tín hiệu hay thoát của forPhan. Muốn áp dụng một ý tưởng cần kiểm thử độc lập trên dữ liệu đúng nguồn, so với đối chứng và kiểm tra ngoài mẫu. Hồ sơ ST COST 1D đã có từ trước vẫn giữ nguyên trạng thái khảo sát.

Mã Pine sau thay đổi hiển thị cần được biên dịch lại trên TradingView.

## Cổng phát hành

`scripts/forphan_gate_report.py` chỉ báo `ready` khi có đủ: biên bản biên dịch TV (`kiem-thu/chi-bao/native-forphan-*.json`), OHLC thô đúng nguồn trong `du-lieu/binance/`, biên bản so sánh (`*comparison*.json`) và walk-forward (`*walk-forward*.json`) trong `kiem-thu/`. Kết quả proxy trong `nghien-cuu/ket-qua/` mang nhãn PROXY, không mở cổng.

## Giới hạn

Không tính vốn, phí, đòn bẩy hay lợi nhuận tiền (phần đó thuộc robPhan). Không gọi chế độ nào là tối ưu khi chưa có kiểm thử ngoài mẫu.

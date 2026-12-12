# secPhan

Chỉ báo TradingView độc lập **v1.3.1** của @phucduckhanh: BUY/SELL, SL theo Supertrend, TP động giữ dấu mốc đã chạm, bảng hướng 1m · 5m · 15m · 45m · tham chiếu theo nhóm mã. Phân tích giá và hoạt động/khối lượng; không tính vốn, phí, đòn bẩy hay lợi nhuận tiền.

- [Tải bản phát hành](https://github.com/phucduckhanh/secPhan/releases/latest) · [Mã Pine v6](tradingview/secPhan.pine) · [Cách cài và dùng](docs/HUONG-DAN.md).
- [Logic và giới hạn](docs/LOGIC.md) · [Nguồn dữ liệu](docs/NGUON-DU-LIEU.md) · [Nhật ký thống nhất](docs/NHAT-KY.md) · [Lịch sử phiên bản](docs/LICH-SU.md).
- Giá BUY/SELL/SL/TP ở trục phải mặc định tắt, giáSupertrend có công tắc riêng mặc định bật. Màu BUY xanh dương/SELL hồng/SL cam/TP tím chàm; Supertrend xanh tăng/đỏ giảm. Hai bảng dùng chung cỡ chữ/độ rộng, mặc định độ rộng tự động vừa chữ.
- Mặc định ẩn lịch sử; bảng nhiều khung chỉ để xem, không tự lọc tín hiệu. Có công tắc1m riêng để đổi toàn bộ BUY/SELL/thoát/đảo chiều, mặc định tắt. LTF chỉ thoát sớm là lựa chọn khác, không dùng đồng thời với nguồn1m. Bảng hướng dẫn hai trang mặc định tắt. Thông số 10/3 là mốc cơ sở, chưa được xác nhận tối ưu cho mọi nhóm.
- EMA50 xanh ngọc đậm, EMA200 nâu, nét2; mặc định có giá trục phải, có nút ẩn riêng. Nhãn khuyến nghị mặc định cách5 nến, trùng thì nối góc vuông về đúng giá.
- Giờ sàn và lịch phiên theo nguồn/sản phẩm; múi giờ tự theo giờ hè. [Phạm vi lịch chuẩn](docs/PHIEN-GIAO-DICH.md) · [Danh sách22 mã nguồn chuẩn](tradingview/secPhan-watchlist.txt).
- Dòng bản quyền mặc định trên phải: **secPhan ver 1.3.1**, tím trần; rê chuột xem email, Telegram. Có lựa chọn vị trí, không dùng logo ảnh trên chart.
- Kiểm tra và đóng gói: `python3 scripts/build.py --output out` (cần numpy, pandas). Đây là gói mã nguồn Pine, không phải tệp MT5. Biên dịch Pine phải thực hiện trong TradingView.

Giữ nguyên mọi bản cũ ở Releases, nhánh `luu-tru-v3`, `tradingview/luu-tru/`, `docs/luu-tru/`, `backups/`. Robot MT5 ở kho robPhan; `mt5/` trong kho này là tư liệu cũ.

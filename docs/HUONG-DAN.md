# Dùng secPhan 1.4.0 trên TradingView

1. Tải `secPhan-1.4.0-TradingView.txt` ở [Releases](https://github.com/phucduckhanh/secPhan/releases/latest), hoặc mở `tradingview/secPhan.pine`.
2. Trong TradingView mở Pine Editor, tạo **New indicator** riêng, dán toàn bộ mã, Add to chart (Cmd/Ctrl+Enter). Chỉ Save vào script secPhan riêng nếu tài khoản cho phép; không ghi đè bitPhan hoặc script khác. Không Publish script.
3. Đối chiếu dòng Nguồn với mã muốn xem. EUR/USD chọn OANDA:EURUSD nếu dùng feed OANDA; không thay bằng EURUSDT. XAUUSD phải nhận nhóm Vàng/bạc. [Nguồn dữ liệu và giới hạn](NGUON-DU-LIEU.md).
4. Xem bảng 1m,5m,15m,45m,tham chiếu. Nền khác là khung đang xem, R là tham chiếu; hướng của nến đã đóng. Mặc định bảng chỉ xem, Lọc tham chiếu, công tắc nguồn1m và LTF đều tắt. Bật “Dùng nến1m quyết định BUY/SELL/thoát” nếu muốn toàn bộ vào/thoát/đảo chiều cùng chỉ số theo1m đóng; bảng ghi rõ nguồn1m. Khi đó LTF riêng không dùng. Nhóm/chiều/khung chọn tay khi metadata không đúng sản phẩm.
5. Trong Hiển thị: bật Hiện lịch sử nếu cần; đổi vị trí; Độ rộng các bảng (%, 0 = tự động) và Cỡ chữ các bảng dùng chung cho bảng thông tin/hướng dẫn; chọn màu tăng/giảm trùng nến chart. Chỉnh tỉ lệ vùng nến rộng/cao để năm ô vuông (màn hình rộng khoảng1.6; cửa sổ hẹp khoảng0.7). Bật Bảng hướng dẫn ở cuối các mục hiện/ẩn nếu cần; có hai trang Tổng quan và Nhóm mã và tham số, mặc định tắt. Có thể ẩn dòng bản quyền; mặc định chữ tím trần trên phải, tooltip hiện thông tin liên hệ.
6. Trục phải: giá BUY/SELL/SL/TP mặc định tắt; bật công tắc riêng trong Hiển thị khi cần. Giá Supertrend mặc định bật, có công tắc riêng. Nếu đã bật mà không thấy giá, mở chart Settings → Scales and lines, bật nhãn giá của indicator. Các mức trùng nhau (SL và ST) có thể xếp nhãn sát nhau; màu/tên phân biệt trong Style/Data Window. BUY/SELL là giá tín hiệu, không phải giá khớp thực tế.
7. Muốn cảnh báo: tạo alert cho secPhan, chọn **Any alert() function call** để có giá và giờ. Khi thay mã/khung/thông số hoặc cập nhật script, tạo lại alert tương ứng; alert cũ giữ bản chụp cấu hình lúc tạo.

TP gốc đã chạm vẫn giữ dấu mốc dù TP động dời xa hơn. “Tiếp cận” khác “đã chạm”; “chạm ST” khác xác nhận thoát đóng nến. Cổ phiếu VN dùng T+2 dự kiến để tham khảo, quyền bán kiểm tại CTCK. [Logic đầy đủ](LOGIC.md).

Từ1.3.1, bản quyền mặc định **trên phải** (có vị trí riêng), thay cho hàng cuối bảng. EMA50/200 mặc định nét2, màu đậm khác nhau và có giá trục phải. Tắt “Giá EMA50/200 ở trục phải” chỉ ẩn giá; tắt “EMA50/200” ẩn cả đường/giá. Nhãn khuyến nghị cùng cột cách5 nến, khi cần sẽ nối góc vuông về mức thật.

Dòng Giờ sàn và Lịch phiên theo nguồn/sản phẩm, gồm múi giờ và nghỉ tuần/nghỉ trong ngày. Lịch chuẩn không bao gồm lễ/đóng sớm/bảo trì; giờ chỉ đổi khi Pine chạy. Mã chưa xác minh báo rõ, không tự gán24/7. Xem [phạm vi và nguồn](PHIEN-GIAO-DICH.md).

Để nến cuối gần giữa vùng vẽ và chừa chỗ cho bảng: Chart Settings→Canvas→Margins→Right. Bố cục đang dùng (1280×720, mở watchlist) đã đặt200bars, lưu layout và kiểm lại sau tải trang. Khoảng này doTradingView quản lý theo số nến, không phải tham sốPine; khi zoom hoặc đổi kích thước vùng chart cần canh lại. Giữ nhãn khuyến nghị cách5 nến; chọn vị trí bảng còn trống.

Build từ repo: cài numpy,pandas rồi chạy `python3 scripts/build.py --output out`. Gói ZIP chứa mã Pine, hướng dẫn, logic và manifest SHA256. Biên dịch Pine gốc chỉ thực hiện trong Pine Editor; build Python không tạo mã nhị phân TradingView/MT5.

# Kiểm chứng secPhan 1.4.0 — đang hoàn thiện

Bản này có thay đổi ST theo hồ sơ khảo sát TV và giao diện. Chưa có biên bản native hợp lệ cho mã sản phẩm cuối; **chưa phát hành chính thức**. Build Python không thay biên dịch Pine.

## Bằng chứng đã có

- Công cụ lưới ST đã biên dịch/chạy trực tiếp trên TV tại mã `7bcd116`: 51 nguồn/mã/khung × 9 bộ × 3 đoạn, tổng1.377 dòng. Công cụ vào sớm đã chạy 20 ngữ cảnh ×9 ý tưởng sau sửa tên tham số dành riêng `text` thành `cellText`. Bằng chứng gốc ở [thư mục kiểm chứng](kiem-chung-1.4.0/), số liệu và công thức ở [KET-QUA-TV.md](KET-QUA-TV.md).
- Bốn hồ sơ khảo sát qua sàng ba đoạn đã xem, mặc định bật qua Cá nhân hoá; off/ngoài phạm vi về cơ sở. Chưa hồ sơ nào đạt ngưỡng mạnh 30 lệnh mỗi đoạn gần nhất. Đây là bằng chứng hiệu chỉnh ST, chưa chứng minh tối ưu toàn bộ secPhan. Không áp sang nhà cung cấp/ngành/khung khác.
- Danh mục 31 cổ phiếu/15 nhóm có nguồn/thời gian và thanh khoản; đo thêm đặc thù 60 phiên theo nguồn BATS. TV hiển thị Indicative data; không chứng nhận dữ liệu toàn thị trường đủ quyền hoặc realtime.
- Kiểm mã gồm TP chỉ dời thuận và giữ dấu chạm, điều kiện nguồn1m, thứ tự đa khung, hồ sơ đúng nguồn/khung/phiên/chiều/loại biểu đồ, loại dữ liệu hỏng, chọn ứng viên không đọc đoạn sau và tiêu chí thử nghiệm minh bạch. Kết quả chạy cuối phải lấy từ build log; không suy từ số bài kiểm.

## Cần kiểm trên mã sản phẩm cuối

Pine compile/runtime, giá trị ST thực tế khi Cá nhân hoá bật/tắt và sai nguồn/khung; nguồn1m không dùng bộ45m. Tooltip cột trái/phải, bảng đầy đủ,4 trang hướng dẫn, size chung/riêng. Nguồn số liệu mới phải cùng nến tín hiệu đã đóng; khoảng TP dùng ATR nguồn. HT/KC tắt/ngắn/trung/dài, nhãn đúng khung, vùng bắt đầu ở thời điểm xác nhận; không đổi tín hiệu. Bố cục/nến giữa, không để lại chỉ báo nghiên cứu; bảo toàn lựa chọn trực tiếp của người dùng.

TV từng báo ngắt phiên do tài khoản đang hoạt động trong Chrome. Không bấm Connect để ngắt phiên đó; thử editor trên dữ liệu có sẵn nếu được. `build.py --require-native` chặn phát hành khi chưa có biên bản đạt và SHA256 đúng mã cuối.

## Giới hạn phải giữ

Không có xác nhận tối đa lợi nhuận. Phép thử ST dùng mở nến sau, thoát ST; khác sản phẩm vào close và TP động/thoát1m tuỳ chọn. Các đoạn đã xem, ngưỡng sàng xây sau khi xem; cần đoạn mới và mẫu lớn hơn. DD chỉ chuỗi lệnh đóng; Noise3 không bao trùm mọi tín hiệu nhiễu. RSI/WT/EMA/TP chưa được hiệu chỉnh riêng từ lưới này. Chưa đầy đủ parity Pine/Python, alert realtime và rollback. VN nghiên cứu sau cùng, không tải intraday mới. Không Publish hoặc ghi đè script cloud.

Ghi nhận native trung gian88e7879 (13/12 khoảng21:47–21:50 VN): compile/vẽ BTC45m và ETH45m, hồ sơ ETH ON ST1486,80; OFF ST1470,97 theo cùng Close nguồn1483,25; tooltip ATR14=7,97. Bảng đầy đủ, hướng dẫn Tổng quan/Công thức và HT/KC45m/4h đã hiện. Sau thay input TV báo quá thời gian tính Basic; không đánh dấu đạt bản trung gian. Bản sửa giảm tính ST thừa và thoát tìm TP sớm cần kiểm mới.

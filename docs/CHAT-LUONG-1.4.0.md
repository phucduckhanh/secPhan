# Kiểm chứng secPhan 1.4.0

Bản này có thay đổi ST theo hồ sơ khảo sát TV và giao diện. Mã cuối `d07e5cd` đã biên dịch gốc, đối chiếu đúng nội dung và tải lại bố cục TV. [Biên bản native](../kiem-thu/chi-bao/native-1.4.0.json) ghi phạm vi thực thấy; SHA256 Pine `c0aeb63bbe73a5391398a61c0431bb3ea8e40366837a8651c127919db2bc4735`. Build Python không thay biên dịch Pine.

## Bằng chứng đã có

- Công cụ lưới ST đã biên dịch/chạy trực tiếp trên TV tại mã `7bcd116`: 51 nguồn/mã/khung × 9 bộ × 3 đoạn, tổng1.377 dòng. Công cụ vào sớm đã chạy 20 ngữ cảnh ×9 ý tưởng sau sửa tên tham số dành riêng `text` thành `cellText`. Bằng chứng gốc ở [thư mục kiểm chứng](kiem-chung-1.4.0/), số liệu và công thức ở [KET-QUA-TV.md](KET-QUA-TV.md).
- Bốn hồ sơ khảo sát qua sàng ba đoạn đã xem, mặc định bật qua Cá nhân hoá; off/ngoài phạm vi về cơ sở. Chưa hồ sơ nào đạt ngưỡng mạnh 30 lệnh mỗi đoạn gần nhất. Đây là bằng chứng hiệu chỉnh ST, chưa chứng minh tối ưu toàn bộ secPhan. Không áp sang nhà cung cấp/ngành/khung khác.
- Danh mục 31 cổ phiếu/15 nhóm có nguồn/thời gian và thanh khoản; đo thêm đặc thù 60 phiên theo nguồn BATS. TV hiển thị Indicative data; không chứng nhận dữ liệu toàn thị trường đủ quyền hoặc realtime.
- Kiểm mã gồm TP chỉ dời thuận và giữ dấu chạm, điều kiện nguồn1m, thứ tự đa khung, hồ sơ đúng nguồn/khung/phiên/chiều/loại biểu đồ, loại dữ liệu hỏng, chọn ứng viên không đọc đoạn sau và tiêu chí thử nghiệm minh bạch. Kết quả chạy cuối phải lấy từ build log; không suy từ số bài kiểm.

## Phạm vi kiểm mã sản phẩm cuối

Pine compile/runtime, giá trị ST thực tế khi Cá nhân hoá bật/tắt và sai nguồn/khung; nguồn1m không dùng bộ45m. Tooltip cột trái/phải, bảng đầy đủ,4 trang hướng dẫn, size chung/riêng. Nguồn số liệu mới phải cùng nến tín hiệu đã đóng; khoảng TP dùng ATR nguồn. HT/KC tắt/ngắn/trung/dài, nhãn đúng khung, vùng bắt đầu ở thời điểm xác nhận; không đổi tín hiệu. Bố cục/nến giữa, không để lại chỉ báo nghiên cứu; bảo toàn lựa chọn trực tiếp của người dùng.

TV từng báo ngắt phiên do tài khoản đang hoạt động trong Chrome; không bấm Connect. Về sau chart cho chạy lại, kiểm trên editor bình thường mà không giành phiên. `build.py --require-native` chặn phát hành khi chưa có biên bản đạt và SHA256 đúng mã cuối.

## Giới hạn phải giữ

Không có xác nhận tối đa lợi nhuận. Phép thử ST dùng mở nến sau, thoát ST; khác sản phẩm vào close và TP động/thoát1m tuỳ chọn. Các đoạn đã xem, ngưỡng sàng xây sau khi xem; cần đoạn mới và mẫu lớn hơn. DD chỉ chuỗi lệnh đóng; Noise3 không bao trùm mọi tín hiệu nhiễu. RSI/WT/EMA/TP chưa được hiệu chỉnh riêng từ lưới này. Chưa đầy đủ parity Pine/Python, alert realtime và rollback. VN nghiên cứu sau cùng, không tải intraday mới. Không Publish hoặc ghi đè script cloud.

Ghi nhận native trung gian88e7879 (13/12 khoảng21:47–21:50 VN): compile/vẽ BTC45m và ETH45m, hồ sơ ETH ON ST1486,80; OFF ST1470,97 theo cùng Close nguồn1483,25; tooltip ATR14=7,97. Bảng đầy đủ, hướng dẫn Tổng quan/Công thức và HT/KC45m/4h đã hiện. Sau thay input TV báo quá thời gian tính Basic; không đánh dấu đạt bản trung gian. Bản sửa giảm tính ST thừa và thoát tìm TP sớm cần kiểm mới.

Kết quả chốt: **48 bài kiểm tự động đạt**, gồm10.000 ca tất định so tìm TP rút gọn với thứ tự vét cạn gốc, không đổi kết quả chọn mức. Kiểm này là bất biến tìm kiếm toán học, không giả lập Pine rollback. Bản sửa một ST/ngữ cảnh và dừng vòng TP đã chạy được ETH45m nguồn1m, medium4h, COST1D vùng1M; chưa có benchmark tốc độ hoặc kiểm mọi tổ hợp gói Basic. Chi tiết kết quả cũ/thất bại giữ trong biên bản, không xoá.

Phát hành lúc 22:11:03 VN ngày13/12: PR3/main aeac99c, hai workflow đều success. Tải lại 22:12:07: outer SHA và 37 tệp nội bộ khớp, mã Pine khớp native receipt, manifest ghi commit sạch và native=true. [Biên bản phát hành](kiem-chung-1.4.0/release-verification.json). Release giữ bất biến; nhật ký/điểm nối trên main cập nhật sau phát hành.

# Tiếp nối secPhan

Đã kiểm biên dịch gốc và giao diện theo phạm vi biên bản `native-1.3.0.json`; đang đóng gói/phát hành. Phiên bản: **1.3.0**, ngày12/12/2026. Đọc đầu `NHAT-KY.md`, `LOGIC.md`, rồi biên bản `kiem-thu/chi-bao/native-1.3.0.json`. Người dùng đã yêu cầu “hoàn thiện luôn”, “build”, và tiếp tục sau gián đoạn; không quay lại trạng thái chỉ thảo luận.

Yêu cầu bổ sung: công tắc1m thay toàn bộ vào/thoát/đảo chiều (người dùng đã chọn rõ), các chỉ số cùng nguồn; bảng hướng dẫn hai trang mặc định tắt, giải thích5 nhóm và phần chỉ số dùng chung/chưa tối ưu từng cổ phiếu; dòng Xu hướng bên trái, năm ô bên phải theo thời gian, nền riêng khung đang xem.

Đã triển khai năm nhóm/năm ô khung, nguồn theo mã, BUY/SELL/SL/TP/ST ở trục giá, ẩn lịch sử mặc định, sửa dấu mốc TP và nến xác nhận LTF, bỏ ký quỹ. Yêu cầu mới nhất: bỏ ảnh logo, chữ **secPhan ver 1.3.0** phía dưới màu **tím trần**, tooltip có bản quyền, Email phucduckhanh@gmail.com và Telegram te.me/phucduckhanh (giữ đúng chuỗi người dùng cung cấp).

Lệnh kiểm tra/build: `python3 scripts/build.py --output out`; cần numpy,pandas. Python kiểm biểu thức/điều kiện nguồn và công thức nghiên cứu; Pine Editor mới là biên dịch gốc. Không ghi đè bitPhan, không Publish trên TradingView, không sửa robot MT5, không xoá hoặc ghi đè release cũ.

Việc cần bằng chứng bổ sung: dữ liệu chính thống đủ5 nhóm; kiểm tra ngoài mẫu; đo độ trễ, nhiễu, phần nhịp giữ được theo nhóm; đối chiếu Pine/Python từng sự kiện và alert thời gian thực. Không dùng kết quả robot hoặc ma trận cũ để tự nhận tối ưu. T+2 hiện là ước tính ngày có dữ liệu, không xác nhận quyền bán.

Giá BUY/SELL/SL/TP trên trục phải mặc định tắt; giáSupertrend bật riêng. TP tím chàm, SL cam, BUY xanh dương/SELL hồng. Hai bảng chung cỡ chữ và độ rộng0=tự động; hướng dẫn cuối nhóm hiện/ẩn và mặc định tắt.

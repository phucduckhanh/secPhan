# forPhan Breakout Lab

Bản thử nghiệm tạo từ `forPhan.pine` bằng `python3 forPhan/scripts/build_breakout_lab.py`.
Dùng `--check` để kiểm tra bản sinh còn đồng bộ.

Bật “Vào khi phá biên cùng xu hướng” để cho phép vào thêm khi nến đóng
phá biên 10/20/30 nến theo chế độ, động lượng và Supertrend cùng chiều.
Chỉ vào khi đang trống vị thế, bộ lọc khung cho phép và đường Supertrend
nằm đúng phía của giá. Bản thử nghiệm dùng chung quản lý SL/TP và thoát
của forPhan. Tắt các lựa chọn vào/thoát 1m khi thử tính năng này.

Tùy chọn mặc định tắt. Bản thử nghiệm có tên và namespace alert riêng.
Chưa có bằng chứng ngoài mẫu để chọn làm mặc định. Cần native compile,
đối chiếu tín hiệu và walk-forward trước khi đưa vào bản chính.

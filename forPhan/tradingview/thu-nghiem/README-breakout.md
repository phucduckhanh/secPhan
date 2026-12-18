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

## Đối chiếu trên dữ liệu đã lưu

Chạy `python3 forPhan/scripts/breakout_entry_proxy.py --out /tmp/breakout.json`.
Nguồn là nến Binance Spot 1m đã kiểm SHA-256, gộp đủ nến thành 45m/15m UTC.
Báo cáo nằm tại `forPhan/nghien-cuu/ket-qua/breakout-entry-proxy-20261218.json`.
Mô phỏng dùng giá đóng, trạng thái liên tục và loại lệnh vượt biên phân đoạn.
Có ba chế độ, phí khứ hồi giả định 5/10/20 bps và hai cách thoát.

Trên đoạn 20% cuối, với phí 10 bps, thoát theo chart cho kết quả giống
cơ sở ở cả BTC, ETH, SOL. Khi chọn thoát 15m, chế độ cân bằng tăng
expectancy của ETH từ 0,266R lên 0,363R. SOL tăng từ 0,026R lên 0,182R
nhưng drawdown tăng từ 4,341R lên 5,085R. BTC không đổi ở đoạn này.

Đây là mô phỏng Python, chưa đối chiếu từng sự kiện với Pine. Dữ liệu
lịch sử có thể đã được xem trong nghiên cứu trước, chưa phải holdout mới.
Không dùng kết quả này để chọn mặc định hay phát hành.

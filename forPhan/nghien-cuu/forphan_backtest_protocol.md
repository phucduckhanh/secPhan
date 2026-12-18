# forPhan v1.0.0 — giao thức so sánh

## Mục tiêu

So sánh `secPhan` và `forPhan` trên cùng dữ liệu để đo độ nhạy, độ chuẩn,
khả năng bắt nhịp mạnh và hiệu quả sau chi phí. Không kết luận chỉ từ một mã,
một khung hoặc một giai đoạn.

## Điều kiện phải giống nhau

- Cùng provider/feed, mã, múi giờ và session.
- Cùng timeframe, giai đoạn kiểm tra và số nến warm-up.
- Cùng quy tắc xác nhận: chỉ dùng nến đã đóng, không lookahead.
- Cùng giá vào giả định, phí, spread/slippage và quy mô vốn.
- Cùng quy tắc không vào lệnh trùng và cùng cách xử lý nến chạm cả SL/TP.
- Không tối ưu tham số trên tập đánh giá cuối.

## Ba tập dữ liệu

1. `in-sample`: dùng để phát hiện lỗi và chọn ít cấu hình hợp lý.
2. `validation`: dùng để loại cấu hình quá khớp.
3. `out-of-sample`: chỉ dùng một lần để báo cáo kết quả cuối.

Sau đó chạy walk-forward: cuộn cửa sổ huấn luyện/kiểm tra theo thời gian,
không xáo trộn nến.

## Chỉ số bắt buộc

- Precision: tỷ lệ tín hiệu có hướng đúng theo quy tắc đã định.
- Recall nhịp mạnh: tỷ lệ nhịp mạnh được bắt.
- Missed strong moves: số nhịp mạnh bỏ sót.
- Lợi nhuận ròng sau phí và expectancy theo R.
- Profit factor, win rate và số lệnh.
- MFE/MAE, drawdown lớn nhất và thời gian hồi drawdown.
- Độ trễ tín hiệu và số cảnh báo lặp.
- Số lần repaint/lookahead hoặc dữ liệu thiếu.

## Quy tắc nhịp mạnh

Phải định nghĩa trước khi xem kết quả: một nhịp mạnh là chuyển động một chiều
đạt tối thiểu `N × ATR` trong `K` nến kể từ vùng bắt đầu, không tính các nến đã
dùng để tạo tín hiệu. `N` và `K` được cố định theo khung, không chỉnh sau khi
thấy kết quả.

## Báo cáo

Mỗi dòng phải ghi: phiên bản, commit, feed, mã, khung, thời gian, cấu hình,
phí/slippage, số tín hiệu, số lệnh, các chỉ số chính và lý do loại cấu hình.

Không chọn bản có lợi nhuận cao nhất nếu nó làm tăng mạnh drawdown, false signal,
độ trễ hoặc số nhịp mạnh bỏ sót. Quyết định cuối dùng bảng cân bằng giữa recall,
precision, expectancy và rủi ro.

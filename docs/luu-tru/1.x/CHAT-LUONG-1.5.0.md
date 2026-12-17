# Kiểm chứng secPhan 1.5.0

Thêm lựa chọn trên nền 1.4.1. Mặc định (chưa tích 1m, thoát theo khung xem) giữ điều kiện BUY/SELL/SL/TP như 1.4.1; bằng chứng hiệu chỉnh 1.4.0 giữ nguyên ([CHAT-LUONG-1.4.0.md](CHAT-LUONG-1.4.0.md)).

## Thay đổi và cách kiểm

- Ô tích 1m: tích cả 3 = nhánh 1m cũ (không đổi mã). Tích BUY/SELL: vòng lặp nến 1m đã đóng (`tc <= timenow`) trong nến khung xem, vào khi ST 1m đổi sang cùng chiều `trend[1]`; mục tiêu, SL, ★ dùng số liệu khung xem của nến trước (`[1]`) để không nhìn trước giá đóng nến hiện tại. Chiều đã giao cho 1m không vào theo ST khung xem nữa.
- Thoát «Tự động: nhỏ hơn 1 bậc»: bậc lớn nhất trong dãy 1m/5m/15m/45m/1h/4h/1D còn nhỏ hơn khung xem; quy tắc 2 nến đảo, còn lời như LTF cũ.
- ★ 1–5: 1 + động lượng cùng chiều + khối lượng ≥ MA20 + giá cùng phía EMA50 và EMA200 + khung tham chiếu cùng chiều. Chỉ là mức xác nhận; đo tỉ lệ đúng theo số ★ ở đợt nghiên cứu TV.
- Thời gian tính: ô Xu hướng khung nhỏ `calc_bars_count` 5000 → 600; request LTF khi không dùng chỉ 50 nến. Profiler TV làm script vượt giới hạn gói Basic nên không dùng để đo; kiểm bằng biên dịch và chạy trên chart.

Biên bản biên dịch gốc: [native-1.5.0.json](../kiem-thu/chi-bao/native-1.5.0.json).

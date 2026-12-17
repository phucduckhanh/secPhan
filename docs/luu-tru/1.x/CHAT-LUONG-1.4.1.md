# Kiểm chứng secPhan 1.4.1

Bản sửa hiển thị trên nền 1.4.0. Không đổi điều kiện tín hiệu, SL, TP, hồ sơ Cá nhân hoá hay tham số; bằng chứng hiệu chỉnh của 1.4.0 giữ nguyên ([CHAT-LUONG-1.4.0.md](CHAT-LUONG-1.4.0.md)).

## Thay đổi và cách kiểm

- Vùng SL/TP: điểm thời gian mỗi bước đổi từ `time_close` sang `time` (giờ mở nến) vì `xloc.bar_time` đặt theo giờ mở nến; chế độ 1m dùng giờ mở nến 1m. Kiểm trên chart: vùng bắt đầu cùng nến với nhãn BUY/SELL và bước đường ST.
- % sau SL/TP: (SL − giá vào)/giá vào × chiều lệnh và (TP − giá vào)/giá vào × chiều lệnh, ở nhãn cột bên phải và dòng SL/TP trong bảng.
- Tooltip bản quyền theo nguyên văn người dùng 16/12/2026.

Biên bản biên dịch gốc: [native-1.4.1.json](../kiem-thu/chi-bao/native-1.4.1.json).

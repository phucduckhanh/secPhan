# Kiểm chứng secPhan 2.0.0

So mã với 1.10.0 (`git diff secPhan-1.10.0 -- tradingview/secPhan.pine`): chỉ đổi chữ hiển thị (Supertrend, loại), khối quy tắc thoát theo mã → loại, dòng Tín hiệu, vị trí vẽ ô khung Tham chiếu, chú thích. Điều kiện BUY/SELL/SL/TP không đổi; cách thoát mặc định đổi theo đợt 7.

- Căn cứ quy tắc thoát: [KET-QUA-TV-DOT7.md](KET-QUA-TV-DOT7.md) (272 lượt TV, 40 mã × 4 khung).
- Biên dịch TV: lần 1 lỗi kiểu (series int ở calc_bars_count) → quy tắc dùng str.contains giữ kiểu simple; lần 2 «main body too long» → gói vào hàm; lần 3 «106.801 token > 100.256» → nén bảng quy tắc (mã nguồn viết gọn, chữ dựng trong mã) và rút chú thích → biên dịch được, chạy không lỗi.
- Danh sách «Đã ưng — kiểm trước mỗi bản» (NHAT-KY Phần A) trên chart TV (GBPUSD 15m, BTCUSDT 45m, FPT 1D): tiêu đề và «MÃ · khung» đúng (1); hàng Xu hướng 1m/5m/15m/45m, ↑ xanh ↓ đỏ, khung đang xem nền khác (2); **ô Tham chiếu hiện «3h ↓», «4h ↓», «1W ↓»** (3, lỗi 1.10.0 đã sửa); **«Supertrend» ghi đủ** (4); Tín hiệu ghi khung thực tế + theo mã/theo loại kèm số đo, Trạng thái «đang âm 0%», Giờ biến động (5); nền bảng trong, bản quyền tím trên phải (6); vùng SL/TP dừng ở nến cuối, mũi tên cách nến cuối 1 nến, nhãn SL cam có % (8–10); lịch sử ẩn mặc định (12); 5 loại mã, không nhóm (15, 15b); PDF hướng dẫn kèm bản (15c).
- Kiểm thử hợp đồng 51/51 OK.

Biên bản: [native-2.0.0.json](../kiem-thu/chi-bao/native-2.0.0.json).

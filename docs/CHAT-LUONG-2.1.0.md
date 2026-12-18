# Kiểm chứng secPhan 2.1.0

So mã với 2.0.0 (`git diff v2.0.0 -- tradingview/secPhan.pine`, nền là main sau rút gọn chữ): chỉ thêm 2 ô Supertrend theo loại × khung trong `f_profile` (3 = Mỹ + Chỉ số 4h 20/5, 4 = Crypto 45m 10/2,5), hàm `f_pN`/`f_pF` gom tham số, ô Xu hướng 4h đọc cùng tham số, chữ «Supertrend theo loại» ở Loại/Tín hiệu/tooltip, số phiên bản. Điều kiện BUY/SELL/SL/TP ở mọi ô khác không đổi.

- Căn cứ: [KET-QUA-TV-DOT9.md](KET-QUA-TV-DOT9.md) (28 bộ × 40 mã × 4 khung, chọn nửa đầu, kiểm nửa sau).
- Biên dịch TV: lần 1 lỗi kiểu (tham số `int p` thành series) → bỏ khai kiểu; lần 2 biên dịch, chạy không lỗi. Token ~97.890/100.256.
- «Đã ưng» trên chart (XAUUSD 15m, BTCUSDT 45m, SPY 4h): tiêu đề «secPhan v2.1.0» và «MÃ · khung» (1); hàng Xu hướng 6 ô, ↑ xanh ↓ đỏ, khung đang xem nền khác (2); ô Tham chiếu «4h ↓»/«1D ↓» + Chỉ xem (3); «Supertrend» ghi đủ (4); Tín hiệu ghi khung và quy tắc (5); nền bảng trong, bản quyền tím «secPhan ver 2.1.0» (6); SL cam có % (9).
- Kiểm thử hợp đồng 51/51 OK (thêm ca theo loại × khung).

Biên bản: [native-2.1.0.json](../kiem-thu/chi-bao/native-2.1.0.json).

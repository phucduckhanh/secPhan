# Kiểm chứng secPhan 2.1.2

So mã với 2.1.1 (`git diff v2.1.1 -- secPhan/tradingview/secPhan.pine`): thêm dòng chú thích 2.1.2; `tScale` theo cỡ chữ cho độ rộng/độ cao ô Xu hướng khi «Độ rộng các bảng» = 0; `ta.dmi(14, 14)` lấy ADX, `srcAdx` theo nến đã đóng, hiện ở dòng EMA50/200 và tooltip; chữ tooltip Cá nhân hoá «(đợt 10 xác nhận)»; số phiên bản. Điều kiện BUY/SELL/SL/TP, tham số, cách thoát không đổi.

- Biên dịch TV (Chrome người dùng, 18/12 12:34 VN): mã theo commit (SHA256 945fb2c5… khớp trong trang) dán vào Untitled script, «Compiled», thêm vào chart BINANCE:ETHUSDT 45m không lỗi, trong trần token. Không Save/Publish; đã gỡ khỏi chart, bố cục không lưu.
- «Đã ưng» trên chart ETHUSDT 45m: tiêu đề «secPhan v2.1.2» trái, «ETHUSDT · 45m» phải (1); hàng Xu hướng 6 ô đều, 45m nền khác, ↑ xanh ↓ đỏ (2); Tham chiếu «4h ↑» + «Chỉ xem» (3); «Supertrend» ghi đủ (4); Tín hiệu «45m · theo khung xem / hồ sơ riêng» (5); nền bảng trong (6); Giờ sàn, Giờ biến động giờ VN (7b); nhãn SELL/SL/TP và vùng như 2.1.1 (8–11).
- Ô Xu hướng: chữ Nhỏ → khung co lại (~280 px so với ~375 px ở chữ Vừa), chữ không bị cắt, ô cuối không giãn; chữ Lớn → khung lớn theo. Dòng EMA50/200 ở «Đầy đủ tiêu chí»: «50>200 · co 0.13ATR · ADX 37.77».
- Kiểm thử hợp đồng 51/51 OK.

Biên bản: [native-2.1.2.json](../kiem-thu/chi-bao/native-2.1.2.json).

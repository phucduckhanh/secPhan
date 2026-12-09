# Danh sách góp ý chờ chốt

Ghi góp ý của người dùng; làm khi người dùng bảo "làm". Việc đã làm ghi vào LICH-SU.md và xoá khỏi đây.

| # | Nội dung | Trạng thái |
|---|---|---|
| 1 | Cổ phiếu VN: thử lọc khối lượng (nến xác nhận > trung bình 20 nến), chỉ thêm nếu kiểm thử tốt | Chờ chốt, cần kiểm thử |
| 2 | Kiểm thử secPhan v1.1.0 trên BTC, chỉ số Mỹ, cổ phiếu (mới thử vàng) | Chờ làm |
| 3 | So tín hiệu robot MT5 với TradingView trên cùng dữ liệu Pepperstone (MT5 Strategy Tester) | Chờ có tài khoản Pepperstone |
| 5 | v2.0.0: chia lệnh. Hiện chỉ có tuỳ chọn chốt 1/2 ở 1R (mặc định tắt). Phương án: (a) bảng hiện song song kết quả "giữ cả lệnh" và "chốt nửa ở 1R"; (b) 4 phần như bản cũ (kiểm thử kém hơn); (c) nhồi thêm lệnh khi xu hướng tiếp diễn (chưa kiểm thử) | Chờ chốt (09/12) |

| 13 | Người dùng 09/12 22:42: tối ưu bằng dữ liệu quá khứ. s12 dò 1.600 bộ (Supertrend 7–20 × 2–4, lọc EMA ngày 0/20/50/100/200, SL 2/3/4/6 ATR; tối ưu 2018/2020–23, kiểm 2024–26), s13 thử quản lý lệnh. Tổng R 2020–23 / 2024–26 (sụt lớn nhất): vàng 1 giờ hiện tại +24,7/+71,1 (22,7/6,1) → EMA100 +26,5/+82,9 (21,7/4,4); vàng 4 giờ EMA50 +11,5/+24,1 → EMA100 +11,1/+40,5 (13,2/3,0); BTC 1 giờ hiện tại +134/+41,8 (21,8/25,9) → hệ số 2 +143/+71 (18,7/20,5), không năm nào âm; BTC 4 giờ hiện tại +67,8/+14,8 (14,8/6,9) → bỏ lọc ngày, hệ số 2,5, SL 2 ATR +214/+32,4 (8,4/12,9). Quản lý lệnh: giữ tới khi Supertrend lật vẫn tốt nhất (hoà vốn 1R, chốt nửa, SL kéo, TP cố định đều kém hơn hoặc ngang). Vàng: thứ hạng IS và OOS gần như không tương quan nên chỉ đổi nhỏ. Đề xuất v2.3.0: mặc định theo mã (vàng EMA100; crypto 1 giờ hệ số 2; crypto 4 giờ bỏ lọc, hệ số 2,5, SL 2 ATR) | Chờ chốt |

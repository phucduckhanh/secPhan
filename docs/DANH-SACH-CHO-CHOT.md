# Danh sách góp ý chờ chốt

Ghi góp ý của người dùng; làm khi người dùng bảo "làm". Việc đã làm ghi vào LICH-SU.md và xoá khỏi đây.

| # | Nội dung | Trạng thái |
|---|---|---|
| 1 | Cổ phiếu VN: thử lọc khối lượng (nến xác nhận > trung bình 20 nến), chỉ thêm nếu kiểm thử tốt | Chờ chốt, cần kiểm thử |
| 2 | Kiểm thử secPhan v1.1.0 trên BTC, chỉ số Mỹ, cổ phiếu (mới thử vàng) | Chờ làm |
| 3 | So tín hiệu robot MT5 với TradingView trên cùng dữ liệu Pepperstone (MT5 Strategy Tester) | Chờ có tài khoản Pepperstone |
| 5 | v2.0.0: chia lệnh. Hiện chỉ có tuỳ chọn chốt 1/2 ở 1R (mặc định tắt). Phương án: (a) bảng hiện song song kết quả "giữ cả lệnh" và "chốt nửa ở 1R"; (b) 4 phần như bản cũ (kiểm thử kém hơn); (c) nhồi thêm lệnh khi xu hướng tiếp diễn (chưa kiểm thử) | Chờ chốt (09/12) |
| 11 | Người dùng 09/12 18:33: MUA bị bỏ lúc bật đáy (vàng 1 giờ 20:00 04/12) vì ngày GIẢM. Kiểm thử s10 (lệnh ngược xu hướng ngày, lời TB 2020–23 / 2024–26): vàng 1 giờ lệnh ngược đều lỗ (khi 4 giờ cùng chiều −0,11R/−0,11R; thêm ★★ +0,15/−0,27R), tổng không bằng bản gốc (+0,39R, sụt 6R gần đây); vàng 4 giờ lệnh ngược −0,32/−0,24R. BTC 4 giờ: lệnh ngược khi Supertrend ngày cùng chiều +0,32/+0,51R, tổng +75,6R/+25,9R so với gốc +67,8R/+14,8R, sụt tương đương. BTC 1 giờ: lẫn lộn (≈0). Đề xuất: giữ lọc cho vàng; thêm tuỳ chọn "cho lệnh ngược xu hướng ngày khi Supertrend ngày đã đổi chiều", bật sẵn cho crypto khung 4 giờ | Chờ chốt |
| 12 | Người dùng 09/12 18:34: xu hướng khung lớn đổi chiều muộn, lỡ nhịp lời mạnh. Kiểm thử s11 bộ lọc nhanh hơn (tổng R 2020–23 / 2024–26): vàng 1 giờ EMA50 ngày (gốc) +24,7/+71,1R, EMA20 +29,7/+50,2, EMA10 +26,0/+50,7, Supertrend 4 giờ +26,1/+44,0, Supertrend ngày +13,7/+19,8; BTC 1 giờ gốc +134/+41,8, EMA10 +104/+56, Supertrend 4 giờ +113/+38. Bộ lọc nhanh bắt sớm hơn nhưng cũng đổi chiều sai nhiều hơn, tổng không hơn. Giữ EMA50 ngày | Đã kiểm, không đổi |

# Danh sách góp ý chờ chốt

Ghi góp ý của người dùng; làm khi người dùng bảo "làm". Việc đã làm ghi vào LICH-SU.md và xoá khỏi đây.

| # | Nội dung | Trạng thái |
|---|---|---|
| 1 | Cổ phiếu VN: thử lọc khối lượng (nến xác nhận > trung bình 20 nến), chỉ thêm nếu kiểm thử tốt | Chờ chốt, cần kiểm thử |
| 2 | Kiểm thử secPhan v1.1.0 trên BTC, chỉ số Mỹ, cổ phiếu (mới thử vàng) | Chờ làm |
| 3 | So tín hiệu robot MT5 với TradingView trên cùng dữ liệu Pepperstone (MT5 Strategy Tester) | Chờ có tài khoản Pepperstone |
| 4 | v2.0.0: mặc định hiện đủ để nghiên cứu: lệnh đã qua (90 lệnh), tín hiệu bị lọc vì ngược xu hướng ngày (mờ xám), tô nền xu hướng ngày, mốc 1R/2R/3R của lệnh đang chạy, nhãn đóng ghi số nến giữ + lời cao nhất đã đạt, bảng thống kê chi tiết (MUA/BÁN riêng, chuỗi thua dài nhất, sụt vốn lớn nhất theo R, có tuỳ chọn trừ phí ước tính) | Chờ chốt (09/12) |
| 5 | v2.0.0: chia lệnh. Hiện chỉ có tuỳ chọn chốt 1/2 ở 1R (mặc định tắt). Phương án: (a) bảng hiện song song kết quả "giữ cả lệnh" và "chốt nửa ở 1R"; (b) 4 phần như bản cũ (kiểm thử kém hơn); (c) nhồi thêm lệnh khi xu hướng tiếp diễn (chưa kiểm thử) | Chờ chốt (09/12) |
| 6 | v2.0.0: người dùng muốn có đủ điểm vào, cắt lỗ, chốt lãi. Kiểm thử 1 giờ (lời TB/lệnh 2020–23 / 2024–26): không TP vàng +0,10/+0,39R, BTC +0,30/+0,14R; TP cố định 1R vàng +0,03/+0,12, BTC −0,02/−0,07; TP 2R vàng +0,06/+0,31, BTC +0,05/−0,05; TP 3R vàng +0,04/+0,43, BTC +0,04/+0,01; chốt nửa ở 2R vàng +0,08/+0,35, BTC +0,17/+0,05. Đề xuất: vẽ TP1/TP2/TP3 = 1R/2R/3R để tham khảo và báo khi chạm, chốt thật bằng Supertrend; hoặc tuỳ chọn chốt nửa ở TP2 | Chờ chốt (09/12) |
| 7 | Người dùng: xác định xu hướng khung lớn trước, xem/vào lệnh ở khung nhỏ. Kiểm thử (kiem-thu/2026-12/s7.py, R = 3 ATR khung 15 phút): vào khi Supertrend 15 phút lật cùng chiều ngày + H1 + H4, thoát khi 15 phút lật: vàng +0,04/+0,15R (~100 lệnh/năm, sụt 47R; phí gấp đôi thì 2020–23 âm), BTC +0,33/+0,16R (~130 lệnh/năm, sụt 40R; phí gấp đôi +0,26/+0,06). So với khung 1 giờ: vàng 1 giờ tốt hơn hẳn; BTC 15 phút nhiều R/năm hơn nhưng sụt vốn gần gấp đôi và nhạy phí. Đề xuất: thêm bảng xu hướng các khung (ngày, 4 giờ, 1 giờ, 15 phút) + tuỳ chọn "vào lệnh ở khung 15 phút khi các khung lớn cùng chiều" (mặc định tắt, chỉ cho BTC) | Chờ chốt (09/12) |

# Danh sách góp ý chờ chốt

Ghi góp ý của người dùng; làm khi người dùng bảo "làm". Việc đã làm ghi vào LICH-SU.md và xoá khỏi đây.

| # | Nội dung | Trạng thái |
|---|---|---|
| 1 | Cổ phiếu VN: thử lọc khối lượng (nến xác nhận > trung bình 20 nến), chỉ thêm nếu kiểm thử tốt | Chờ chốt, cần kiểm thử |
| 2 | Kiểm thử secPhan v1.1.0 trên BTC, chỉ số Mỹ, cổ phiếu (mới thử vàng) | Chờ làm |
| 3 | So tín hiệu robot MT5 với TradingView trên cùng dữ liệu Pepperstone (MT5 Strategy Tester) | Chờ có tài khoản Pepperstone |
| 5 | v2.0.0: chia lệnh. Hiện chỉ có tuỳ chọn chốt 1/2 ở 1R (mặc định tắt). Phương án: (a) bảng hiện song song kết quả "giữ cả lệnh" và "chốt nửa ở 1R"; (b) 4 phần như bản cũ (kiểm thử kém hơn); (c) nhồi thêm lệnh: đã kiểm thử s15–s16 (09/12 tối), trên cả tài khoản chỉ ngang với tăng % rủi ro nên KHÔNG đề xuất | Chờ chốt (09/12) |

| 14 | Quản lý vốn cho tài khoản ký quỹ (s16–s18): rủi ro 1% vốn hiện có mỗi lệnh, tối đa 12 lệnh mở, không quá 1,5%; vốn 1.000 USD tạm chưa đánh vàng 1h (lô 1 oz rủi ro ~5%) tới khi vốn ~3.500–5.000 USD. Báo cáo: https://claude.ai/artifact/UbLYxksP9S5PVrZ8Y4ZJ21 | Chờ chốt (09/12) |
| 15 | Bảng TradingView thêm dòng "Cỡ lệnh": nhập vốn + % rủi ro, tính lot theo SL, cảnh báo khi lô nhỏ nhất > 2 lần mức rủi ro | Chờ chốt (09/12) |
| 16 | Robot MT5 v2.3.0 kèm quản lý vốn ở #14 (đếm lệnh mở trên mọi mã, dừng lỗ ngày 3%) | Chờ chốt (09/12) |
| 17 | BTC 1 giờ "bỏ lỡ quá nhiều" (10/12): kiểm thử s19, các lệnh bị lọc ngày bỏ qua lỗ trung bình (−0,4R/năm 2018–23, −11,8R/năm 2024–26). Chỉ "MUA ngược khi Supertrend 4 giờ đã TĂNG" hơi lời (+1,3/+4,3R/năm, ~22 lệnh/năm), quá ít bằng chứng; chưa đề xuất | Chờ chốt (10/12) |

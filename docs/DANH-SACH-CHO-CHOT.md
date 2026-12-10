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
| 18 | Chế độ lướt (10/12, người dùng muốn mặc định 15 phút, xu hướng ngày chỉ tham khảo). Kiểm thử s20–s21 (vàng 2020–11/2026, BTC 06/2018–12/2026, có phí): 15 phút không lọc lỗ nặng; 15 phút lọc Supertrend 1h+4h có lời nhưng sụt vốn rất lớn (vàng +7,8/+23,2R/năm, sụt 74R; BTC +32/+47R/năm, sụt 74R); 45 phút lọc Supertrend 4h (BTC hệ số 2, SL 2) +31/+39R/năm sụt 29–30R, tốt hơn BTC 1 giờ hiện tại; vàng 45 phút lọc 1h +10/+15R/năm sụt 15/11R. Đóng hết cuối phiên làm mất gần hết lời ở mọi cấu hình. Đề xuất: thêm 3 chế độ (Lướt 15', Lướt 45', Xu hướng 1 giờ), khuyên mặc định 45' | Chờ người dùng chọn (10/12) |
| 19 | Khung lướt hợp lý (s24–s25, 10/12): 15' lợi thế mỏng (chỉ 25–50% bộ tham số có lời, tài khoản sụt 73%); 30' và 45' bền nhất (100% bộ tham số có lời khi quy chiếu 3 giờ); quy chiếu 3 giờ dùng chung được cho 30', 45', 1 giờ. Tài khoản 1%/lệnh vàng+BTC 2020–26: 45' quy chiếu 3h +44%/năm sụt 37%; 45' (vàng QC 1h, BTC QC 4h) +48% sụt 31%; 30' +40% sụt 30%; 1 giờ QC 3h/4h +34% sụt 23%; 15' +24% sụt 73%. Người dùng chốt 10/12 07:47: chọn khung 15'/30'/45'/1 giờ, MẶC ĐỊNH 45', quy chiếu 3 giờ (chỉnh được), xu hướng ngày chỉ tham khảo, có ô giờ vào lệnh (mặc định tắt) | Đã chốt, chờ lệnh "làm" |
| 20 | v2.5.0 thêm (người dùng 10/12 07:52–07:53): mặc định 2 chiều cho MỌI dòng mã (cổ phiếu ghi "BÁN (hàng có sẵn)", bảng ghi kết quả kiểm thử: CP Mỹ cả hai chiều +0,2/+0,7R/năm/mã so với chỉ MUA +2,2R); bảng thông tin LUÔN ghi rõ 5 dòng mã (Vàng/bạc 45' QC 3h; Crypto 45' QC 4h; CP Mỹ + chỉ số Ngày; CP VN Ngày; Ngoại tệ 45' QC 3h chưa kiểm thử) kèm khung, quy chiếu, tham số, đánh dấu dòng của mã đang xem | Đã chốt, chờ lệnh "làm" |

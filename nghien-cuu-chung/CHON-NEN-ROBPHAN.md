# Chọn nền tín hiệu cho robPhan

## Quyết định

Dùng **forPhan v1.0.1** làm đặc tả tín hiệu mục tiêu cho robPhan. Giữ secPhan v2.1.2 độc lập làm đối chứng. Lựa chọn này theo mục tiêu cá nhân hoá đã thống nhất. Chưa có bằng chứng forPhan sinh lợi tốt hơn secPhan trên Exness.

## Bằng chứng

- [Ma trận TradingView lịch sử](doi-chieu/forphan-secphan-native-events-matrix-20261218.json) dùng nguồn forPhan có SHA-256 bắt đầu `a962fd7d`, trước thay đổi hiển thị của bản phát hành. Trên 96 tổ hợp, 1.006/1.006 điểm vào trùng nến và chiều. Trong 926 lệnh đóng ghép được, 810 trùng giá và giờ thoát, 116 khác. Giá thoát forPhan tốt hơn ở 40 và kém hơn ở 76 lệnh theo cách chấm của báo cáo. Expectancy cao hơn ở forPhan trên 21 tổ hợp, secPhan trên 16, bằng nhau trên 59. Các tổ hợp có thể chồng lấp dữ liệu.
- [Pilot nguồn hiện tại](../forPhan/nghien-cuu/ket-qua/native-pilot-btc45-20261219.json) trên BINANCE:BTCUSDT 45m có 598 nến chung. Sau khởi động, hai bên cùng 11 lệnh đóng, expectancy 0,149R, PF 1,465 và drawdown 2,022R với phí giả định 10 bps mỗi vòng. Có 1 thoát thiếu điểm vào và 1 vị thế mở ở biên. Không có nến sau mốc đăng ký trong mẫu.
- [Nghiên cứu 45m](../forPhan/nghien-cuu/ket-qua/snapshot-45m-wf-20261219.json) dùng mô phỏng đơn giản trên Binance Spot. Chưa chứng minh lợi thế ổn định của breakout sớm. Đây chưa phải kiểm chứng toàn bộ Pine.
- [Biên bản phát hành](../forPhan/kiem-thu/release-waiver-1.0.1.json) ghi rõ comparison và walk_forward được hoãn. Bản phát hành chưa được xác nhận hiệu quả ngoài mẫu.

## Cách chuyển sang MT5

1. Khóa phiên bản và mã băm Pine forPhan. Đặc tả riêng tín hiệu xác nhận, SL/TP, thoát, thứ tự xử lý và thiết lập theo mã. Ba chế độ 10/20/30 hiện chỉ điều khiển cảnh báo tham khảo. Giữ chúng ngoài lệnh tự động cho tới khi có kiểm chứng riêng.
2. Giữ secPhan làm đối chứng độc lập. Đối chiếu từng nến và sự kiện forPhan với lõi MQL5 trên cùng OHLC, gồm phiên, múi giờ, thời gian đóng, điều kiện khởi tạo ATR và quy tắc đảo chiều. Xác minh riêng việc ghép M15 thành 45m và thay đổi giờ máy chủ.
3. Kiểm tra EA hiện tại trước khi đồng bộ. [robPhan.mq5](../robPhan/mt5/robPhan.mq5) là bản thử Supertrend với tham số nhập chung, có khóa lệnh thật và mặc định chỉ ghi tín hiệu. Chưa chứng minh tương đương toàn bộ forPhan, nhất là hồ sơ mã, quy tắc thoát và TP.
4. Trên dữ liệu đúng sản phẩm Exness, mô phỏng bid/ask, spread, commission, swap, trượt giá và quy đổi tiền. Không tính spread hai lần nếu giá khớp đã dùng bid/ask. Xem [máy tính Exness](https://www.exness.com/calculator/) và [giải thích trượt giá](https://get.exness.help/hc/en-us/articles/4418146279954-How-slippage-happens).
5. So sánh cùng điều kiện và kiểm tra ngoài mẫu. Theo dõi expectancy ròng, PF, drawdown, độ trễ, precision/recall, MFE/MAE và số lệnh. Xác minh giới hạn rủi ro, ký quỹ, lệnh trùng, lỗi khớp và khởi động lại trên demo trước khi cân nhắc giao dịch thật.

Khi forPhan đổi logic, cập nhật phiên bản tham chiếu của robPhan và chạy lại kiểm thử tương đương. Không tự động đưa mọi thay đổi vào lệnh thật.

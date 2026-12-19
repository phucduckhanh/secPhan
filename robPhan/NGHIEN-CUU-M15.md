# robPhan — lựa chọn M15 và xác nhận khung nhỏ

Bản demo 1.0.2 dùng Supertrend M15 đã đóng (mặc định 10/3). Sau khi M15 đảo hướng, chờ đúng một nến M1 đóng. Chỉ vào nếu Supertrend M1 cùng hướng. Thoát theo đảo hướng M15 hoặc SL tại sàn. M5 chưa được dùng trong EA. Có thể tắt `UseM1Confirm` để thử M15 trực tiếp trên demo.

## Kết quả

[Báo cáo Binance](https://github.com/phucduckhanh/secPhan/blob/main/nghien-cuu-chung/doi-chieu/robphan-m15-delay-20261219.json) so sánh BTC/ETH/SOL trên dữ liệu phút. Với BTC và chi phí giả định 20 bps mỗi vòng, vào ngay đạt −18,14R trên 187 lệnh, M1 chờ và cùng hướng đạt −13,39R trên 175 lệnh, M5 chờ và cùng hướng đạt −21,15R trên 185 lệnh. PF lần lượt 0,84 / 0,87 / 0,81. M1 là ứng viên demo, chưa có bằng chứng sinh lời ổn định.

[Báo cáo 12 mã](https://github.com/phucduckhanh/secPhan/blob/main/nghien-cuu-chung/doi-chieu/robphan-m15-12-proxy-20261219.json) kiểm tra thêm 5 ngày Yahoo. Vàng/bạc dùng GC=F/SI=F, chỉ số dùng chỉ số tiền mặt, crypto dùng cặp USD của Yahoo. Đây là nguồn tham chiếu khác Exness. Một số mã không có tín hiệu sau khởi động. Mẫu quá ngắn để chọn tham số riêng theo mã. Các số liệu theo mã và phương án nằm trong báo cáo.

Mô phỏng dùng giá mở phút tiếp theo, SL M15 ban đầu, phí giả định 10/20 bps, bán khống giả định. Chưa mô phỏng spread thực, swap, trượt giá, giới hạn danh mục hoặc khớp lệnh MT5. Các cửa sổ nghiên cứu đã được xem trước. Chưa có kiểm chứng độc lập ngoài mẫu đủ dài.

## Hướng tiếp theo

Giữ M15 cho giao dịch ngắn hạn. M45 và các khung đầu tư khác được nghiên cứu riêng theo loại và mã, có thể tham khảo cách phân hồ sơ của secPhan. Chưa áp hồ sơ đầu tư vào EA này. Trước khi cân nhắc giao dịch thật, cần dữ liệu Exness M1/M15, kiểm thử Strategy Tester, đối chiếu tín hiệu và theo dõi demo có chi phí thực.

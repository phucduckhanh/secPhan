# Robot secPhan cho MT5

`secPhan.mq5` là Expert Advisor theo đúng `docs/LOGIC.md`: cùng điều kiện vào lệnh, điểm setup, SL, TP1–TP4 (chốt 1/4 mỗi mức), dời SL như chỉ báo trên TradingView.

Thêm ở MT5:
- Tự đọc equity để tính khối lượng theo % rủi ro (mặc định 1%).
- Giới hạn lỗ trong ngày theo giờ VN (mặc định 3%, chỉnh được, 0 = tắt). Không giới hạn số lệnh, không dừng theo số lệnh thua.
- Dừng hẳn khi equity sụt 15% từ đỉnh (0 = tắt; bật "Đặt lại đỉnh equity" một lần để chạy lại).
- Bỏ qua tín hiệu khi spread > 0,15 ATR, khi ký quỹ cần > 50% ký quỹ trống, hoặc khi lot nhỏ nhất vẫn vượt rủi ro.
- Mỗi lệnh chia tối đa 4 lệnh con, mỗi lệnh một TP; SL chung, dời theo TP.
- Gửi thông báo về app MT5 trên điện thoại (cần nhập MetaQuotes ID trong MT5: Tools → Options → Notifications).
- Khởi động lại MT5 vẫn nhớ lệnh đang chạy.

Cách dùng: chạy thử bằng Strategy Tester và tài khoản demo Pepperstone ít nhất 2 tuần trước khi dùng tiền thật. Dùng một tài khoản con riêng cho robot.

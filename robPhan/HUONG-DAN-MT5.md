# robPhan 1.0.2 — cài và sử dụng trên MT5 Windows

© 2026 @phucduckhanh. Bảo lưu mọi quyền.

## Phạm vi

Bản thử nghiệm chỉ cho tài khoản **Demo**. M15 quyết định tín hiệu và thoát khi đảo hướng. Mặc định chờ một nến M1 đã đóng cùng hướng trước khi mở vị thế. M5 chỉ có trong nghiên cứu. EA không tự dùng M45 và không hỗ trợ tài khoản thật. SL tại sàn có thể khớp trong nến.

## Cài đặt

1. Giải nén gói phát hành. Mở MT5 Windows, chọn **File → Open Data Folder**.
2. Chép `robPhan.ex5` vào `MQL5\\Experts\\robPhan\\`. Có thể chép cả `robPhan.mq5` vào cùng thư mục. Tạo thư mục nếu chưa có.
3. Nếu cần biên dịch lại, nhấn **F4**, mở `robPhan.mq5`, nhấn **F7**. Kiểm tra 0 errors. File EX5 được tạo cạnh mã nguồn.
4. Chép `robPhan-1000-demo.set` vào `MQL5\\Presets\\`. Preset bốn vị thế có thể nạp riêng để nghiên cứu, chưa phải cấu hình mặc định.
5. Trở lại MT5, nhấn **Ctrl+N**, nhấp phải **Expert Advisors → Refresh**. Mở một chart và kéo robPhan lên chart. Chỉ gắn một lần vì EA quét nhiều mã bằng bộ hẹn giờ.
6. Trong **Inputs → Load**, chọn `robPhan-1000-demo.set`. Nhấn OK. Có thể dùng chart M15 để dễ theo dõi. EA đọc M15 và M1 của từng mã độc lập với khung chart.

## Kiểm tra trước khi cho phép lệnh demo

1. Đăng nhập đúng tài khoản **Exness Demo** qua **File → Login to Trade Account**. Kiểm tra server và trạng thái kết nối.
2. Mở **Market Watch → Symbols** hoặc **Specification** để đối chiếu tên, phiên, bước lot, ký quỹ và chi phí. `BrokerSymbols` phải có đủ 12 tên đúng thứ tự tương ứng với XAUUSD, XAGUSD, BTCUSDT, ETHUSDT, SOLUSDT, EURUSD, GBPUSD, USDJPY, SPX500USD, NAS100USD, AAPL, NVDA. Tên mặc định chỉ là ví dụ. Mã không có tại sàn cần bỏ khỏi `EnabledCanonicalSymbols`. Chuỗi rỗng sẽ bật cả 12 mã khi đã xác minh đủ tên. Giữ đủ 12 mục trong `BrokerSymbols` theo thứ tự.
3. Preset mặc định chọn EURUSD, ETHUSDT, BTCUSDT, XAUUSD. `UseM1Confirm=true` chờ nến M1 đầu tiên sau tín hiệu M15 đóng và cùng hướng. Không đủ dữ liệu hoặc tín hiệu quá hạn thì bỏ qua.
4. Điền `RiskCostPerLot` theo chi phí khứ hồi ước tính, tính bằng tiền tài khoản trên một lot. Giá trị 0 mặc định chưa tính phí. Rủi ro thực có thể vượt dự kiến do gap và trượt giá.
5. Sau khi xác minh mã và chi phí, đặt `ConfirmBrokerSymbols=true`, `EnableDemoOrders=true` trong Inputs. Cho phép Algo Trading ở cả MT5 và cửa sổ EA. Kiểm tra các EA khác trước khi bật nút toàn nền tảng. Tài khoản thật bị EA khóa.

## Sử dụng và theo dõi

- **Ctrl+T → Trade** xem vị thế mở, **History** xem lệnh đã thực hiện, **Experts** xem tín hiệu và lỗi. **Journal** ghi sự kiện nền tảng.
- Không có lệnh ngay khi gắn là bình thường. EA chờ một lần đảo M15 mới, sau đó chờ M1 xác nhận. Giới hạn vốn, ký quỹ hoặc lot tối thiểu có thể khiến lệnh bị bỏ qua.
- Preset 1.000 USD giới hạn tối đa 2 vị thế, rủi ro 0,25% mỗi lệnh, tổng 0,5%, một vị thế mỗi nhóm, ký quỹ tối đa 20%, trần đòn bẩy 1:100.
- Để dừng mở lệnh, tắt Algo Trading hoặc gỡ EA. Việc này không tự đóng vị thế đang mở. Kiểm tra và quản lý vị thế còn lại trong Trade.
- Nếu không thấy EA, kiểm tra đường dẫn bằng Open Data Folder và biên dịch lại. Nếu không có tín hiệu, kiểm tra Experts, kết nối, lịch phiên và dữ liệu M1/M15.

## Giới hạn

Biên dịch MetaEditor đạt 0 lỗi, 0 cảnh báo. Chưa xác nhận khớp lệnh Exness hoặc đối chiếu đầy đủ trong Strategy Tester. Kết quả nghiên cứu M1/M5 là mô phỏng trên nguồn khác, chưa chứng minh lợi nhuận. Xem báo cáo chung và nhật ký trong repo.

# robPhan

Robot MT5 phát triển độc lập. [Kết quả đối chiếu chung](../nghien-cuu-chung/) và [nhật ký chung](../NHAT-KY.md#robphan) lưu bối cảnh nghiên cứu.

## Bản thử nghiệm 1.0.0

Nguồn [robPhan.mq5](mt5/robPhan.mq5) tạo nến 45 phút từ M15 đã đóng theo UTC, tính Supertrend Wilder, theo dõi danh sách mã có thể chỉnh theo tên broker. Tín hiệu đảo chiều đóng nến dùng để mở/đóng vị thế. Stop tại broker được siết theo Supertrend trên nến đóng. Đây là quy tắc khớp lệnh riêng cần đối soát với secPhan.

Học từ secPhan v2.1.2 — Supertrend và nến đóng. Học từ forPhan v1.0.0 — nguyên tắc tách dữ liệu nghiên cứu và kiểm tra ngoài mẫu. Bản này chưa triển khai đầy đủ walk-forward.

- Mặc định chỉ ghi tín hiệu. Đặt lệnh chỉ được phép trên tài khoản demo khi bật cả ba ô `EnableDemoOrders`, `ConfirmBrokerSymbols` và `ConfirmServerUtcOffset`. Tài khoản thật bị chặn.
- Xác minh tên mã, phiên và lệch giờ máy chủ trước khi bật demo. Nếu broker đổi giờ mùa hè, phải cập nhật độ lệch UTC và xác minh lại mốc 45 phút. Chưa xác nhận các tên mã mặc định với Exness.
- Giới hạn rủi ro mỗi lệnh, tổng rủi ro theo stop của vị thế, ký quỹ và sụt vốn từ đỉnh equity. Từ 25% sụt vốn với trần mặc định 30%, giảm nửa rủi ro. Không mở lệnh mới khi chạm trần. Lệnh đang mở vẫn có thể lỗ thêm. Mức lot tối thiểu vượt ngân sách sẽ bị bỏ qua.
- `CapitalLimit` giới hạn vốn dùng tính rủi ro theo đơn vị tiền tài khoản, 0 dùng equity hiện tại. Rủi ro tính theo giá và stop, chưa tính đủ phí, gap, trượt giá, swap hoặc tương quan USD. Lệnh chờ chưa được tính vào rủi ro.
- Trạng thái đỉnh equity được lưu trong biến toàn cục của terminal theo tài khoản và magic. Nạp/rút tiền cần rà lại mốc này trước khi tiếp tục.

## Kiểm chứng

`python3 -m unittest discover -s robPhan/kiem-thu` kiểm tra tham chiếu Python và hợp đồng nguồn. [Biên nhận MetaEditor](kiem-thu/native-1.0.0.json) gắn với SHA-256 của nguồn, biên dịch 0 lỗi và 0 cảnh báo. Kết quả lõi MQL và Python được kiểm riêng như bên dưới. Strategy Tester, phí broker và demo hai tuần vẫn chưa được xác minh. Chưa đủ điều kiện phát hành hay giao dịch thật. Tệp EX5 thử nghiệm không được phát hành.

© 2026 @phucduckhanh. Bảo lưu mọi quyền. Thư viện chuẩn MQL5 thuộc chủ sở hữu tương ứng.

### Đối chiếu tham chiếu Pine

[Báo cáo chung](../nghien-cuu-chung/doi-chieu/robphan-pine-reference-20261218.json) so sánh đảo chiều Supertrend Python với BUY/SELL xác nhận của secPhan trên OHLC Pine Logs đã thu. Dữ liệu gốc giữ cục bộ. Có thể chạy lại từng mã bằng `python3 robPhan/scripts/audit_pine_reference.py <log> --feed <nguồn:mã> --timeframe <khung> --length <ATR> --factor <hệ số> --side both --out <báo-cáo>`. Dùng `--side buy` cho mẫu cổ phiếu chỉ BUY.

Phép đo bỏ 200 nến đầu và dùng tham số đúng hồ sơ Pine của từng mẫu. Bộ tham chiếu chỉ đo đảo chiều thô. Chưa kiểm tra mã MQL chạy trong Strategy Tester, nến M15 ghép 45 phút hoặc quy tắc vị thế và thoát của secPhan.

### Walk-forward Supertrend trên Binance

Chạy `python3 robPhan/scripts/walk_forward_binance.py --out <tệp.json>` từ gốc kho. Báo cáo dùng nến Spot 1m đã kiểm mã băm, ghép theo UTC và chọn tham số trên validation trước mỗi cửa sổ ngoài mẫu. So sánh với Supertrend dùng tham số hồ sơ secPhan theo mã và khung. Phí khứ hồi giả định 10 điểm cơ bản.

[Báo cáo chung](../nghien-cuu-chung/doi-chieu/binance-chart-walk-forward-20261218.json) có kết quả từng cửa sổ. Mô phỏng đảo chiều theo giá đóng nến, chưa mô phỏng stop tại broker, spread, swap, trượt giá hoặc danh mục. Lệnh bán trên Spot chỉ là mô phỏng. Khung 1D và 1W chưa đủ nến khởi động. Không dùng để chọn mặc định giao dịch.

### Kiểm thử lõi MQL

[Báo cáo ghép nến](../nghien-cuu-chung/doi-chieu/binance-aggregation-20261218.json) đối chiếu OHLC Binance 1m, 15m và 45m. Tái tạo bằng \`python3 robPhan/scripts/audit_bar_aggregation.py --out <báo-cáo.json>\`.

[Báo cáo lõi MQL](../nghien-cuu-chung/doi-chieu/robphan-native-core-20261218.json) ghi kết quả chạy script chỉ đọc trên MT5 và so sánh với Python. Để tái lập từ gốc kho

1. Chạy \`python3 robPhan/scripts/native_parity.py prepare <thư-mục-tạm>\`.
2. Biên dịch \`PhanParity.mq5\` trong MetaEditor. Chép EX5 vào MQL5/Scripts và hai tệp CSV đầu vào vào MQL5/Files của MT5 thử nghiệm tách riêng. Tắt giao dịch và kết nối mạng khi chạy script.
3. Chép hai tệp \`*_result.csv\` từ MQL5/Files về thư mục tạm, giữ nguyên các tệp đã tạo.
4. Chạy \`python3 robPhan/scripts/native_parity.py compare <thư-mục-tạm> --out <báo-cáo.json>\`.

Script chỉ gọi hàm ghép nến và Supertrend trích từ EA, không gửi lệnh. Phép đo dùng tối đa 1.800 nến M15 đã đóng mỗi mã và bốn độ lệch giờ cố định. Chưa kiểm tra vòng đời lệnh, phiên broker, chuyển giờ mùa hè hoặc toàn bộ Strategy Tester.

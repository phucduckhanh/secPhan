# Kết quả đối chiếu dùng chung

[Danh mục máy đọc](index.json) và [báo cáo](doi-chieu/) phục vụ secPhan, forPhan và robPhan. Nhật ký quyết định duy nhất vẫn ở [NHAT-KY](../NHAT-KY.md).

[Ma trận 12 mã × 8 khung](MA-TRAN.md) ghi tham số nghiên cứu và mức bằng chứng từng ô. [Walk-forward Binance](WALK-FORWARD-BINANCE.md) tóm tắt kết quả theo mã và khung.

## Cách sử dụng

- Mỗi báo cáo giữ nguồn, mã, khung, phạm vi, mã băm và giới hạn phép đo. Kiểm tra mã băm bằng `python3 nghien-cuu-chung/verify.py` từ gốc kho.
- secPhan và forPhan dùng kết quả để đối chiếu phiên bản và nghiên cứu riêng. Ba chế độ forPhan chỉ đổi cảnh báo tham khảo.
- robPhan có thể dùng số liệu tổng hợp để thiết kế thử nghiệm. Cần kiểm chứng riêng dữ liệu broker, quy cách hợp đồng, spread, phí, trượt giá và khớp lệnh MT5 trước khi giao dịch.
- Báo cáo walk-forward cảnh báo chọn giữa ba chế độ trên validation. Các báo cáo đối chiếu lệnh còn dùng cấu hình cố định. Chưa có chọn tham số lệnh và cuốn cửa sổ đầy đủ. Không dùng báo cáo để mở cổng phát hành hoặc bật robot tự giao dịch.
- Báo cáo Pine Logs có thể gồm thoát khung nhỏ theo dữ liệu TradingView có sẵn. Chi phí 10 điểm cơ bản khứ hồi là giả định nghiên cứu. Sụt vốn tính theo R của lệnh đã đóng. MFE/MAE bỏ biên độ nến vào và thoát.

## Quyền và nguồn

© 2026 @phucduckhanh. Quyền đối với mã nguồn sản phẩm được giữ theo thông tin trong từng tệp. Dữ liệu và nhãn hiệu TradingView, sàn và nhà cung cấp thuộc chủ sở hữu tương ứng. Quyền sử dụng dữ liệu phụ thuộc điều khoản của từng nguồn. Báo cáo lưu số liệu tổng hợp và mã băm, không phân phối nhật ký OHLC thô. Báo cáo lịch sử ghép tín hiệu có thời điểm sự kiện, cần kiểm tra quyền phân phối trước khi chia sẻ ra ngoài kho.

## Danh mục

| Nguồn | Khung | Phạm vi | Báo cáo |
|---|---|---|---|
| BINANCE:BTCUSDT | 45 | forPhan 1.0.1 và secPhan 2.1.2, ba chế độ cảnh báo | [Báo cáo native](doi-chieu/forphan-native-btcusdt-45m-20261218.json) |
| FX_IDC:XAUUSD | 45 | Ghép thời điểm lịch sử | [tv-pair-xauusd-45m-20261218.json](doi-chieu/tv-pair-xauusd-45m-20261218.json) |
| BATS:AAPL | 1D | Tín hiệu Pine cùng nến | [tv-pine-aapl-1d-20261218.json](doi-chieu/tv-pine-aapl-1d-20261218.json) |
| BATS:AAPL | 240 | Tín hiệu Pine cùng nến | [tv-pine-aapl-4h-20261218.json](doi-chieu/tv-pine-aapl-4h-20261218.json) |
| BINANCE:BTCUSDT | 45 | Tín hiệu Pine cùng nến | [tv-pine-btcusdt-20261218.json](doi-chieu/tv-pine-btcusdt-20261218.json) |
| BINANCE:BTCUSDT | 45 | Ba chế độ | [tv-pine-btcusdt-modes-20261218.json](doi-chieu/tv-pine-btcusdt-modes-20261218.json) |
| BINANCE:ETHUSDT | 45 | Tín hiệu Pine cùng nến | [tv-pine-ethusdt-20261218.json](doi-chieu/tv-pine-ethusdt-20261218.json) |
| BATS:NVDA | 1D | Tín hiệu Pine cùng nến | [tv-pine-nvda-1d-20261218.json](doi-chieu/tv-pine-nvda-1d-20261218.json) |
| BATS:NVDA | 240 | Tín hiệu Pine cùng nến | [tv-pine-nvda-4h-20261218.json](doi-chieu/tv-pine-nvda-4h-20261218.json) |
| OANDA:XAUUSD | 45 | Tín hiệu Pine cùng nến | [tv-pine-xauusd-20261218.json](doi-chieu/tv-pine-xauusd-20261218.json) |
| BINANCE:BTCUSDT | 45 | Walk-forward cảnh báo ba chế độ | [tv-walk-forward-modes-btcusdt-20261218.json](doi-chieu/tv-walk-forward-modes-btcusdt-20261218.json) |
| Nhiều nguồn | 45/240/1D | Đối chiếu Python tham chiếu | [robphan-pine-reference-20261218.json](doi-chieu/robphan-pine-reference-20261218.json) |
| BINANCE_SPOT | 1m–1W | Walk-forward Supertrend nghiên cứu | [Báo cáo](doi-chieu/binance-chart-walk-forward-20261218.json) |

### Kiểm tra ghép nến và lõi MT5

[Đối chiếu OHLC Binance](doi-chieu/binance-aggregation-20261218.json) và [kết quả lõi MQL](doi-chieu/robphan-native-core-20261218.json) phục vụ cả ba sản phẩm. Phép thử MQL chỉ bao gồm ghép nến và Supertrend. Chưa đủ bằng chứng cho thực thi lệnh hoặc chọn mặc định giao dịch.

### Đối chiếu forPhan với secPhan

[Báo cáo tổng hợp](doi-chieu/forphan-paired-oos-20261218.json) dùng các cặp Pine cùng nguồn đã lưu. Cửa sổ được xem trước, chỉ phục vụ nghiên cứu. Chưa chọn mặc định.

### Mở rộng kiểm chứng forPhan 1.0.1

Các báo cáo native ETHUSDT, XAUUSD, AAPL và NVDA trong danh mục dùng Pine Logs cùng OHLC với secPhan. Công cụ [ghép và chấm](../forPhan/scripts/audit_native_pair.py) yêu cầu nhật ký secPhan và forPhan Cân bằng, cùng nguồn và khung. Chỉ các số liệu tổng hợp và mã băm được đưa vào kho.

[Walk-forward thử lõi](doi-chieu/forphan-core-proxy-walk-forward-20261218.json) là mô phỏng nghiên cứu trên Binance Spot. Công cụ [tái tạo](../forPhan/scripts/core_research_walk_forward.py) dùng các kho lưu trữ 1m đã xác minh theo manifest. Chưa có kiểm chứng Pine cho hai biến thể breakout, chưa có tập kiểm tra cuối chưa từng xem. Kết quả không mở cổng phát hành.

### Biên nhận đầu vào Pine

[Báo cáo](doi-chieu/forphan-settings-native-20261218.json) xác nhận đầu vào mặc định trên BTCUSDT, ETHUSDT và XAUUSD 45m. Dữ liệu lịch sử chỉ dùng nghiên cứu. Cổng kiểm tra tương lai vẫn chờ log sau mốc đăng ký.

### Kiểm tra holdout native

[Báo cáo 18/12](doi-chieu/forphan-settings-holdout-20261218.json) bao phủ 7 cặp đã đăng ký. Log thô được lưu cục bộ trong `forPhan/kiem-thu/native-captures-local/`, tên tệp chứa SHA-256. Thư mục được Git bỏ qua. Kiểm tra điều khoản nhà cung cấp trước khi chia sẻ dữ liệu.

Khi có thêm log, tạo báo cáo bằng `forPhan/scripts/native_settings_report.py`. Truyền `--plan forPhan/kiem-thu/native-holdout-plan-20261218.json`, lặp `--pair SEC_LOG FOR_LOG` cho từng lần thu, thêm `--captured-at` với múi giờ và `--out` với đường dẫn báo cáo. Có thể thêm `--archive-dir forPhan/kiem-thu/native-captures-local` để lưu bản đã xác minh theo mã băm. Các nến trùng được ghép một lần và OHLC xung đột bị từ chối. Báo cáo chỉ cho xét duyệt khi đủ cả 7 cặp và từng cặp đạt tiêu chí. Phát hành vẫn cần kiểm tra riêng.

### Đối chiếu mở rộng 18/12/2026

[Tổng hợp 24 cặp](doi-chieu/forphan-paired-expanded-20261218.json) dùng nguồn Pine hiện hành. [Ma trận](MA-TRAN.md) ghi 7 cặp có biên nhận toàn mẫu và 17 cặp có biên nhận phần trùng trong 24 cặp đã đối chiếu. Mẫu đã xem chỉ dùng nghiên cứu. [Kế hoạch trước](../forPhan/kiem-thu/native-expanded-plan-20261218.json) đã được thay thế bằng [kế hoạch hiện hành](../forPhan/kiem-thu/native-current-plan-20261218.json), yêu cầu log mới sau mốc đăng ký và biên nhận thông số hai bản. Các bản dùng chung có thể đọc báo cáo theo danh mục và kiểm tra SHA-256 bằng `python3 nghien-cuu-chung/verify.py`.

### Biên nhận bổ sung 18/12/2026

[Biên nhận phần trùng](doi-chieu/forphan-settings-overlap-20261218.json) xác minh 17 cặp trên cửa sổ trùng, không xác minh toàn bộ 1.199 nến của báo cáo cũ. [Kế hoạch mới](../forPhan/kiem-thu/native-current-plan-20261218.json) đặt lại mốc sau dữ liệu đã xem.

### Ma trận đầy đủ 18/12/2026

[Tổng hợp 96 cặp](doi-chieu/forphan-paired-all-20261218.json) và [ma trận](MA-TRAN.md) ghi đối chiếu lịch sử với biên nhận thông số. [Kế hoạch hiện hành](../forPhan/kiem-thu/native-all-plan-20261218.json) thay thế các mốc trước vì dữ liệu bổ sung đã được xem. Không dùng kết quả hồi cứu để tự chọn mặc định.

# forPhan v1.0.0 — giao thức so sánh

## Mục tiêu

So sánh `secPhan` và `forPhan` trên cùng dữ liệu để đo độ nhạy, độ chuẩn,
khả năng bắt nhịp mạnh và hiệu quả sau chi phí. Không kết luận chỉ từ một mã,
một khung hoặc một giai đoạn.

## Điều kiện phải giống nhau

- Cùng provider/feed, mã, múi giờ và session.
- Cùng timeframe, giai đoạn kiểm tra và số nến warm-up.
- Cùng quy tắc xác nhận: chỉ dùng nến đã đóng, không lookahead.
- Cùng giá vào giả định, phí, spread/slippage và quy mô vốn.
- Cùng quy tắc không vào lệnh trùng và cùng cách xử lý nến chạm cả SL/TP.
- Không tối ưu tham số trên tập đánh giá cuối.

## Ba tập dữ liệu

1. `in-sample`: dùng để phát hiện lỗi và chọn ít cấu hình hợp lý.
2. `validation`: dùng để loại cấu hình quá khớp.
3. `out-of-sample`: chỉ dùng một lần để báo cáo kết quả cuối.

Sau đó chạy walk-forward: cuộn cửa sổ huấn luyện/kiểm tra theo thời gian,
không xáo trộn nến.

## Chỉ số bắt buộc

- Precision: tỷ lệ tín hiệu có hướng đúng theo quy tắc đã định.
- Recall nhịp mạnh: tỷ lệ nhịp mạnh được bắt.
- Missed strong moves: số nhịp mạnh bỏ sót.
- Lợi nhuận ròng sau phí và expectancy theo R.
- Profit factor, win rate và số lệnh.
- MFE/MAE, drawdown lớn nhất và thời gian hồi drawdown.
- Độ trễ tín hiệu và số cảnh báo lặp.
- Số lần repaint/lookahead hoặc dữ liệu thiếu.

## Quy tắc nhịp mạnh

Phải định nghĩa trước khi xem kết quả: một nhịp mạnh là chuyển động một chiều
đạt tối thiểu `N × ATR` trong `K` nến kể từ vùng bắt đầu, không tính các nến đã
dùng để tạo tín hiệu. `N` và `K` được cố định theo khung, không chỉnh sau khi
thấy kết quả.

## Báo cáo

Mỗi dòng phải ghi: phiên bản, commit, feed, mã, khung, thời gian, cấu hình,
phí/slippage, số tín hiệu, số lệnh, các chỉ số chính và lý do loại cấu hình.

Không chọn bản có lợi nhuận cao nhất nếu nó làm tăng mạnh drawdown, false signal,
độ trễ hoặc số nhịp mạnh bỏ sót. Quyết định cuối dùng bảng cân bằng giữa recall,
precision, expectancy và rủi ro.

## Ma trận mã × khung

Danh mục tại `forphan_research_catalog.py` khóa nguồn và mã. Chạy từ gốc kho

```sh
python3 forPhan/scripts/research_matrix.py
```

Có thể dùng `--out <đường-dẫn.json>` để lưu ma trận và kiểm tra dữ liệu cục bộ.
Khung theo thứ tự 1m, 5m, 15m, 45m, 1h, 4h, 1D, 1W. Đây là khung xem hoặc nghiên cứu độc lập. 1W chủ yếu dùng xem bối cảnh. Khung nhỏ cần kiểm riêng phí và nhiễu.

| Nguồn và mã | ST khởi đầu 45m | ST khởi đầu 4h | Điểm cần kiểm |
|---|---:|---:|---|
| OANDA:XAUUSD | 14/2 | 10/3 | Spread lúc tin Mỹ |
| OANDA:XAGUSD | 7/3 | 10/3 | Biên độ và spread |
| BINANCE:BTCUSDT | 10/2,5 | 10/3 | Cuối tuần, chi phí |
| BINANCE:ETHUSDT | 14/2 | 10/3 | Nhiễu và độ trễ |
| BINANCE:SOLUSDT | 10/2,5 | 10/3 | Biến động và trượt giá |
| OANDA:EURUSD | 10/3 | 10/3 | Spread theo phiên |
| OANDA:GBPUSD | 10/3 | 10/3 | Nến giãn biên |
| OANDA:USDJPY | 10/3 | 10/3 | Phiên Tokyo |
| OANDA:SPX500USD | 10/3 | 20/5 | Mở cửa Mỹ |
| OANDA:NAS100USD | 10/3 | 20/5 | Biến động mở cửa |
| BATS:AAPL | 10/3 | 20/5 | Gap và phiên chính |
| BATS:NVDA | 10/3 | 20/5 | Gap, chia tách và phiên chính |

Các số là **tham số khởi đầu nghiên cứu** theo độ dài ATR/hệ số Supertrend. Với các khung còn lại dùng 10/3 làm đối chứng ban đầu. Riêng OANDA:XAUUSD 45m, OANDA:XAGUSD 45m và BINANCE:ETHUSDT 45m đã có hồ sơ khảo sát trong mã hiện tại, chưa đủ kiểm chứng ngoài mẫu. Các điểm khởi đầu khác là giả thuyết hoặc tham số cơ sở. Không tự chuyển hồ sơ từ nguồn này sang nguồn khác. Chỉ số CFD, chỉ số tiền mặt và cổ phiếu cơ sở cần dữ liệu riêng.

### Chỉ báo và đánh giá

- Supertrend theo nến đóng là tín hiệu lõi. ATR14 đo biến động. EMA50/200 và động lượng 20 dùng để mô tả bối cảnh. Khối lượng so với SMA20 chỉ dùng khi có dữ liệu phù hợp. Volume tick của forex có ý nghĩa khác volume giao dịch. Thiếu volume phải ghi thiếu.
- Ba chế độ breakout 10/20/30 hiện chỉ thay cảnh báo tham khảo. Khi đo, bật cảnh báo tương ứng và chấm riêng với BUY/SELL xác nhận. Không suy ra lợi nhuận của lệnh từ cảnh báo.
- Đề xuất nhịp mạnh đạt 2 ATR thuận trước 1 ATR ngược trong số nến quy định ở từng khung. Xác định điểm bắt đầu độc lập với tín hiệu, gộp các nhịp trùng nhau theo quy tắc khóa trước. Loại nến chạm cả hai mức khi không có dữ liệu trong nến. ATR lấy tại điểm bắt đầu. Horizon trong ma trận là giả thuyết nghiên cứu.
- Ghép tín hiệu và nhịp cùng chiều một lần. Tính precision, recall, nhịp bỏ sót và độ trễ theo nến. Đo expectancy sau phí, PF, MFE/MAE, drawdown R và thời gian hồi phục. Ghi spread, phí, trượt giá và dữ liệu thiếu theo nguồn. Dùng nến đóng, kiểm tra dữ liệu khung trên và khung dưới.
- Chia theo thời gian thành in-sample, validation và OOS. Khóa ứng viên và tiêu chí trước khi xem OOS. Cuộn nhiều cửa sổ và so với secPhan trên cùng dữ liệu. Cổng đề xuất yêu cầu ít nhất 30 lệnh OOS, 3 cửa sổ OOS, expectancy dương và cao hơn đối chứng, drawdown tối đa 110% đối chứng, precision/recall giảm không quá 5 điểm phần trăm. Các ngưỡng này cần kiểm tra độ nhạy và không bảo đảm lợi nhuận.
- Chỉ tổng hợp theo nhóm sau đánh giá từng mã và từng khung. Báo số mã đạt trên tổng số mã, trung vị mức cải thiện và các mã không đạt. Không áp kết quả nhóm lên mã chưa kiểm chứng.

### Giới hạn hiện tại

Ma trận chỉ ghi độ phủ dữ liệu và tham số đề xuất. Nguồn Binance 15m cho phép ghép nến UTC đủ thành 45m, 1h, 4h, 1D và 1W khi đủ nhóm. Không chia nến 15m thành 1m/5m. Dữ liệu hiện tại chưa đủ 200 nến khởi động cho 1D/1W. Các nguồn khác chưa có OHLC thô khớp trong kho. Chưa chạy walk-forward cho ma trận này và chưa thay mặc định Pine.

Tham khảo [Supertrend](https://www.tradingview.com/support/solutions/43000634738-supertrend/), [dữ liệu đa khung](https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes/) và [đặc điểm volume](https://www.tradingview.com/support/solutions/43000481397-the-volume-indicator-on-my-chart-looks-odd-or-displays-zero-or-n-a-values/).

### Dữ liệu ưu tiên và phép đo thử

Kho `du-lieu/binance/forphan-priority/` giữ nến 1m Binance Spot nguyên bản dạng ZIP. Manifest ghi SHA-256, nguồn và thời gian. Các khung lớn ghép từ đủ nến 1m UTC, bỏ nhóm thiếu. Có thể tái tạo báo cáo từ gốc kho

```sh
python3 forPhan/scripts/collect_priority_binance.py
python3 forPhan/scripts/priority_coverage.py --out /tmp/coverage.json
python3 forPhan/scripts/pilot_priority_st.py --out /tmp/pilot.json
```

Phép đo thử dùng Supertrend tính bằng Python trên nến đóng, đảo chiều theo khung xem, chi phí giả định 5 điểm cơ bản khứ hồi. Có bốn cửa sổ kiểm tra nối tiếp với tập xác nhận đứng trước. Đây là mô phỏng thăm dò, chưa đối soát Pine, không có thoát khung nhỏ, chưa đo cảnh báo sớm, precision/recall hay chi phí thực. Giao dịch hai chiều trong mô phỏng Spot không xác nhận khả năng bán khống. Không chọn mặc định từ kết quả này.

Yahoo AAPL/NVDA 1D được lưu cục bộ bằng `collect_priority_yahoo.py --output <thư-mục-ngoài-kho> --manifest <tệp>` và có manifest riêng. Nguồn này không phải BATS. Kiểm tra điều chỉnh doanh nghiệp và điều khoản nguồn trước khi dùng hoặc phân phối. OANDA và BATS cần dữ liệu đúng nguồn trước khi kiểm chứng hồ sơ tương ứng.

Các ô màu trên bảng Xu hướng là hướng Supertrend theo từng khung. Khác màu giữa các khung có thể xuất hiện khi giá điều chỉnh. Rê ô để xem thời điểm đóng và tham số. Nếu khung nhỏ thiếu dữ liệu, mã hiện có thể giữ giá trị gần nhất, vì vậy cần kiểm thời điểm trước khi diễn giải màu. Các ô không tự bỏ phiếu BUY/SELL khi bộ lọc tham chiếu tắt.

### Đo nhịp thăm dò trên Binance

Chạy `python3 forPhan/scripts/measure_priority_moves.py --out /tmp/priority-moves.json` từ gốc kho. Báo cáo dùng nến đóng, các khối không chồng nhau và nhãn 2 ATR thuận trước 1 ATR ngược. Khối có thứ tự chạm trong nến không xác định được sẽ bị loại. Độ trễ tính từ đầu khối. Mỗi khối ghép tối đa một tín hiệu trước nến chạm mục tiêu.

Đây là phép đo PROXY Supertrend trên khung biểu đồ, có thiên lệch do điểm neo cố định. Bốn cửa sổ dùng tập xác nhận để chọn tham số. Chi phí khứ hồi giả định 5 điểm cơ bản. Chưa tái hiện đầy đủ hai mã Pine, cảnh báo, thoát khung nhỏ hay chi phí thực. Khung thiếu 250 nến hoặc không đủ dữ liệu tạo cửa sổ không có kết quả OOS. Không dùng báo cáo để mở cổng phát hành.

### Kiểm tra chọn mặc định

`forphan_promotion.py` kiểm tra chế độ đang đặt trong Pine, bằng chứng cùng nguồn, chi phí, dữ liệu thô, đối chiếu native và OOS đã rà soát. Các cửa sổ OOS phải theo thứ tự, không chồng nhau và tổng số lệnh, expectancy phải khớp kết quả gộp. Áp dụng ngưỡng đã ghi trong danh mục nghiên cứu cho từng mã trong phạm vi cổng hiện tại (BTCUSDT và ETHUSDT 45m). Cổng này chưa xác nhận cho toàn bộ 12 mã × 8 khung.

Chạy `python3 forPhan/scripts/audit_paired_reports.py --out <báo-cáo.json>` để tổng hợp các cặp Pine đã lưu. Kết quả dùng cho nghiên cứu, không tạo biên nhận phát hành. OOS trong báo cáo cố định đã được xem trước, cần dữ liệu ngoài mẫu chưa sử dụng và xác nhận độc lập. Ba chế độ hiện chỉ đổi cảnh báo sớm, các lệnh xác nhận giữ nguyên.

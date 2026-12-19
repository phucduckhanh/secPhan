# forPhan

[Kết quả đối chiếu chung](../nghien-cuu-chung/) dùng cho secPhan, forPhan và robPhan.

[forPhan v1.0.1](tradingview/forPhan.pine) phát hành theo quyết định hoãn đối chiếu và walk-forward. Hai cổng nghiên cứu chưa đạt. Xem [biên bản](kiem-thu/release-waiver-1.0.1.json). [Nhật ký chung](../NHAT-KY.md#forphan) · [Lịch sử](docs/LICH-SU.md).

## TradingView

Dán toàn bộ Pine vào chỉ báo mới trên chart nến chuẩn. Kiểm tra đúng nguồn, mã, khung và phiên. Bảng mặc định có 1m, 5m, 15m, 45m, 4h, 1D, 1W. Dùng cùng thang giá với nến. Khi thay khai báo hiển thị, thêm lại chỉ báo.

Nếu kéo dọc mà đường Supertrend hoặc EMA không đi cùng nến, mở menu của forPhan trên chart, chọn **Pin to Scale** rồi chọn đúng thang của mã giá, thường là **Scale A**. Kiểm tra lại bằng cách kéo thang giá. [Hướng dẫn TradingView](https://www.tradingview.com/support/solutions/43000775579-indicator-moves-separately-or-is-not-attached-to-the-price/). Nguồn Pine hiện dùng thang mặc định của pane theo [tài liệu Pine](https://www.tradingview.com/pine-script-docs/language/declaration-statements/#overlay-scale-and-behind_chart). Thiết lập đã lưu trên chart có thể khác mặc định của nguồn.

Chọn Bắt nhịp mạnh (10 nến), Cân bằng (20) hoặc Bảo toàn (30). Bật riêng cảnh báo sớm, tiếp diễn và vào lại khi cần. Ba chế độ chỉ thay đổi cảnh báo tham khảo, giữ nguyên BUY/SELL xác nhận. Chọn Any alert() function call để nhận nội dung động. Tạo lại cảnh báo khi đổi thông số.

Mã sự kiện cộng các cờ BUY 1, SELL 2, thoát 4, TP 8, sớm 16/32, tiếp diễn 64/128, vào lại 256/512 (BUY/SELL). Cột giá và giờ ưu tiên vào → thoát → TP → cảnh báo. Một nến có nhiều cờ hoặc nhiều sự kiện 1m cần đối chiếu chi tiết trước khi so sánh. Không dùng bộ giải mã của nhánh cũ.

## Bản Lab

[forPhan Lab](tradingview/thu-nghiem/forPhan-filter-lab.pine) thử bộ lọc ADX và hiệu quả đường giá. Bộ lọc mặc định tắt. Bản chính giữ nguyên. [Biên bản biên dịch](kiem-thu/native-filter-lab.json) chỉ xác nhận thiết lập mặc định trên BTCUSDT 45m.

Chạy `python3 forPhan/scripts/build_filter_lab.py --check` từ gốc kho để kiểm tra bản tạo tự động. Chạy cùng lệnh không có `--check` để tạo lại sau khi sửa nguồn. [Báo cáo nghiên cứu](../nghien-cuu-chung/doi-chieu/forphan-entry-filter-research-20261218.json) chưa đủ để chọn bộ lọc mặc định.

## Kiểm tra từ gốc kho

Đóng gói ứng viên bằng `python3 forPhan/scripts/build.py --output out/forphan-1.0.1-candidate`. Manifest ghi `candidate_only` khi cổng còn đóng. Thêm `--require-release` để từ chối đóng gói nếu chưa đủ bằng chứng phát hành. Bản đóng gói dùng biên bản compile đúng phiên bản Pine.

- `python3 -m unittest discover -s forPhan/kiem-thu/chi-bao`
- `python3 forPhan/scripts/check.py` kiểm mã băm Pine, metadata, nến đóng và đối chiếu từng nhóm 3 nến 15m. Thêm `--require-release` để trả mã lỗi khi còn thiếu bằng chứng.
- `python3 forPhan/nghien-cuu/forphan_proxy_backtest.py du-lieu/binance/BTCUSDT_45m.csv du-lieu/binance/ETHUSDT_45m.csv` chạy mô phỏng ba chế độ và bốn cửa sổ cuốn chiếu. Mỗi cửa sổ chia 60/20/20. Mô phỏng dùng SL/TP giả định, chưa trừ phí, chưa tái hiện đầy đủ Pine.
- `scripts/compare_signal_exports.py` nhận hai CSV đã chuẩn hóa, bar_time là số thứ tự nến trên trục thời gian chung. Chỉ đo độ lệch tín hiệu. [Giao thức](nghien-cuu/forphan_backtest_protocol.md) quy định bộ đo đầy đủ.
- Biên bản comparison.json và walk_forward.json trong kiem-thu/ cần kết quả Pine đã duyệt, cùng scope do check.py in ra. Phạm vi hiện có chỉ gồm Binance Spot BTCUSDT và ETHUSDT. Phải mở rộng phạm vi trước khi kết luận về BTCUSD, vàng và mã Mỹ. CI chỉ đọc, không tạo tag.

## Đối chiếu BUY/SELL từ TradingView

Tạo bản thăm dò tạm từ secPhan 2.1.2, không sửa Pine gốc:

```sh
python3 forPhan/scripts/tv_signal_audit.py probe secPhan/tradingview/secPhan.pine /tmp/secPhan-audit.pine
```

Dán bản thăm dò vào một chỉ báo chưa lưu trong Pine Editor. Thêm forPhan từ `tradingview/forPhan.pine` lên cùng chart. Dùng nến chuẩn, cùng nguồn, mã, khung và phiên. Ghi lại thiết lập của cả hai; khi đo mặc định, tắt các tùy chọn tín hiệu/thoát 1m và dùng cấu hình mặc định. Xuất dữ liệu chart CSV nếu tài khoản có quyền, gồm cả các plot nghiên cứu của hai chỉ báo.

```sh
python3 forPhan/scripts/tv_signal_audit.py compare chart.csv --feed FX_IDC:XAUUSD --timeframe 45
```

Kết quả ghép một lần các BUY/SELL xác nhận cùng chiều trong phạm vi mặc định 1 nến. `lag_bars` dương nghĩa là forPhan muộn hơn. Công cụ từ chối cột thiếu, thời gian không rõ múi giờ và nến có cả BUY lẫn SELL. Nguồn và thiết lập cần kiểm tra riêng. Đây là phép đo thời điểm, chưa đo lợi nhuận hoặc mở cổng phát hành. Khi dùng chế độ 1m, nhiều sự kiện trong một nến có thể bị gộp, cần đối chiếu riêng.

Nếu không xuất được CSV, có thể dùng nhật ký Pine để đối chiếu sơ bộ 500 nến gần nhất. Tạo hai bản thăm dò chưa lưu bằng các lệnh sau, rồi dán lần lượt vào Pine Editor trên cùng chart và sao chép các dòng `PAIR sec|` và `PAIR for|` vào hai tệp văn bản. Không lưu đè chỉ báo gốc.

```sh
python3 forPhan/scripts/tv_pair_log_probe.py probe sec secPhan/tradingview/secPhan.pine /tmp/sec-pair.pine
python3 forPhan/scripts/tv_pair_log_probe.py probe for forPhan/tradingview/forPhan.pine /tmp/for-pair.pine
python3 forPhan/scripts/tv_pair_log_probe.py compare /tmp/sec-log.txt /tmp/for-log.txt
```

Giữ nguyên nguồn, khung, loại nến, phiên và thiết lập giữa hai lượt. Công cụ ghép theo cùng chỉ số nến và chiều, đồng thời đếm thời điểm trùng. Chỉ số nến phụ thuộc lịch sử được nạp. Đây là đối chiếu tín hiệu, không đo hiệu quả giao dịch hay thay thế OHLC và walk-forward.

## Đo từ Pine Logs

Có thể lấy OHLC và sự kiện xác nhận bằng bản thăm dò chưa lưu. Giữ chart nến chuẩn, cùng nguồn, khung, phiên và thiết lập mặc định. Tắt ba tùy chọn 1m. Trong Pine Editor mở Nhật ký Pine, chọn đúng bản thăm dò và tải nhật ký CSV. Mỗi bản ghi chứa mã băm nguồn gốc. Giữ bản sao nhật ký cục bộ theo điều khoản dữ liệu của TradingView.

```sh
python3 forPhan/scripts/tv_audit_capture.py probe sec /tmp/sec.pine
python3 forPhan/scripts/tv_audit_capture.py probe for /tmp/for.pine
python3 forPhan/scripts/tv_audit_capture.py analyze /tmp/sec.csv /tmp/for.csv --cost-bps 10 --out /tmp/comparison.json
```

Đo ba chế độ cảnh báo bằng ba bản thăm dò riêng. Các bản này bật cả ba loại cảnh báo. Tải nhật ký của từng bản trên cùng chart rồi chạy

```sh
python3 forPhan/scripts/tv_audit_capture.py probe for /tmp/strong.pine --mode strong
python3 forPhan/scripts/tv_audit_capture.py probe for /tmp/balanced.pine --mode balanced
python3 forPhan/scripts/tv_audit_capture.py probe for /tmp/protect.pine --mode protect
python3 forPhan/scripts/tv_audit_capture.py modes --strong /tmp/strong.csv --balanced /tmp/balanced.csv --protect /tmp/protect.csv --out /tmp/modes.json
```

Hệ thống kiểm tra mã băm, thời gian và OHLC từng nến. Phép đo bỏ 200 nến đầu, dùng nhịp 2 ATR trước 1 ATR trong các khối 10 nến, bỏ trường hợp thứ tự chạm không rõ. Độ trễ tính từ đầu khối. Chi phí khứ hồi tính bằng điểm cơ bản theo giá vào. MFE/MAE bỏ biên độ nến vào và thoát vì chưa biết thứ tự trong nến. Lệnh đang mở ở biên cửa sổ bị loại khỏi kết quả lệnh đóng.

Ba đoạn cuối là kiểm tra ngoài mẫu với cấu hình cố định. Công cụ chưa chọn lại tham số theo từng cửa sổ và chưa tạo biên bản phát hành. Thoát khung nhỏ phụ thuộc dữ liệu TradingView cung cấp. Kiểm tra riêng phiên, thiết lập và khả năng gửi alert trước khi dùng kết quả.

### Walk-forward cảnh báo từ Pine Logs

Khi đã tải ba bản thăm dò chế độ trên cùng biểu đồ, có thể chọn chế độ bằng dữ liệu quá khứ và chấm trên cửa sổ tiếp theo.

```sh
python3 forPhan/scripts/native_mode_walk_forward.py \
  --strong /tmp/strong.csv --balanced /tmp/balanced.csv \
  --protect /tmp/protect.csv --cost-bps 10 --out /tmp/mode-wf.json
```

Công cụ dùng các cửa sổ huấn luyện mở rộng, validation liền trước và OOS không chồng lấn. Chỉ số cảnh báo dùng nhịp ATR độc lập. Lựa chọn ưu tiên recall, precision rồi độ trễ, với tối thiểu 3 tín hiệu và mức giảm precision/recall tối đa 0,05 trên validation. Khi thiếu mẫu, dùng Cân bằng. Các ngưỡng này là giả định nghiên cứu. Cảnh báo không thay đổi lệnh xác nhận trong bản hiện tại. Kết quả chưa đủ để chọn mặc định hay mở cổng phát hành.

### Xác minh bộ lọc Lab trên Pine

Tạo bản thăm dò tạm bằng `python3 forPhan/scripts/native_filter_lab_probe.py probe adx14 /tmp/adx.pine`. Các lựa chọn gồm `adx14`, `efficiency10`, `both` và `off`. Tạo bản đo chỉ số bằng lệnh `feature-probe /tmp/features.pine` của cùng công cụ. Chạy từng bản trên cùng biểu đồ, tải Pine Logs và giữ bản đối chứng cùng nguồn, khung, thời điểm và OHLC.

```sh
python3 forPhan/scripts/native_filter_lab_probe.py suite \
  --adx14 /tmp/adx.csv --efficiency10 /tmp/efficiency.csv --both /tmp/both.csv \
  --features /tmp/features.csv --baseline /tmp/baseline.csv --out /tmp/lab-report.json
```

Công cụ ghi mã băm, sai lệch tín hiệu và chỉ số nghiên cứu. Nhật ký Pine gốc giữ cục bộ. [Kết quả BTCUSDT 45m](../nghien-cuu-chung/doi-chieu/forphan-lab-native-btcusdt-45m-20261218.json) dùng 250 nến khởi động và phí giả định 10 bps. Mẫu này chưa đủ để đổi mặc định hay phát hành.

### Walk-forward bộ lọc đa mã

`python3 forPhan/scripts/multimarket_filter_walk_forward.py --pair /tmp/sec.csv /tmp/for.csv --out /tmp/wf.json`

Lặp `--pair` cho từng mã và khung. Hai nhật ký phải cùng nguồn, thời điểm, OHLC và thiết lập mặc định. Công cụ dùng 250 nến khởi động, hai cửa sổ OOS 20% và chọn trên validation trước mỗi cửa sổ. Phí mặc định 10 bps khứ hồi. [Kết quả 7 cặp](../nghien-cuu-chung/doi-chieu/forphan-multimarket-filter-wf-20261218.json) là thăm dò trên mẫu đã xem. Bộ lọc mô phỏng giữ điểm thoát gốc, cần chạy Lab native riêng cho từng nguồn và khung trước khi cân nhắc thay mặc định.

### Kiểm tra dữ liệu tương lai đã đăng ký trước

[Biên bản đăng ký](kiem-thu/native-holdout-plan-20261218.json) khóa mã nguồn, tiêu chí và thời điểm UTC cho 7 cặp mã/khung đã khảo sát. Chỉ nến mở sau mốc này được tính. Không sửa biên bản sau khi xem kết quả.

Tạo hai bản thăm dò bằng `python3 forPhan/scripts/native_settings_probe.py probe sec /tmp/sec.pine` và cùng lệnh với `for` để tạo bản forPhan. Dán từng bản vào Pine Editor, dùng nến chuẩn cùng nguồn, khung và phiên. Tải Pine Logs của mỗi bản. Bản thăm dò ghi thêm biên bản xác nhận các input mặc định. Chưa xác nhận biên dịch native cho bộ thăm dò mới. Chạy từ gốc kho

```sh
python3 forPhan/scripts/native_settings_probe.py evaluate \
  --plan forPhan/kiem-thu/native-holdout-plan-20261218.json \
  --symbol BINANCE:BTCUSDT --timeframe 45 \
  --pair /tmp/sec.csv /tmp/for.csv --out /tmp/holdout.json
```

Có thể lặp `--pair` để ghép các đợt thu. Công cụ yêu cầu biên bản input mặc định, từ chối nến không khớp OHLC hoặc bản ghi chồng nhau mâu thuẫn. Giữ file gốc và kiểm tra độ liên tục của phiên trước khi đánh giá. Lệnh `native_holdout_gate.py evaluate` riêng chỉ dùng để khảo sát vì không kiểm tra biên bản input.

Tiêu chí nghiên cứu gồm 30 lệnh đóng mỗi bên, 3 cửa sổ có lệnh, expectancy cao hơn secPhan, drawdown tối đa 1,10 lần và precision/recall giảm không quá 0,05. Phí 10 bps là giả định. Kết quả đạt chỉ đủ đưa ra xem xét, chưa tự mở cổng phát hành. Bộ lọc Lab cần đăng ký và kiểm chứng riêng.

## Đối chiếu native mở rộng (lịch sử)

Kế hoạch và lệnh đánh giá trong mục này đã được thay thế. Dùng mục Biên nhận trên phần nến trùng ở cuối tài liệu cho kiểm tra mới.

[Ma trận chung](../nghien-cuu-chung/MA-TRAN.md) phân biệt cặp có đối chiếu Pine và biên nhận thông số. Kết quả lịch sử chưa đủ để chọn mặc định. Bộ thu chỉ nhận sự kiện theo nến chart, với tùy chọn vào/thoát 1m tắt.

Tạo probe có biên nhận bằng `python3 forPhan/scripts/native_settings_probe.py probe for /tmp/for.pine` và tương tự cho `sec`. Dán vào Pine Editor, chạy trên cùng nguồn, mã, khung và phiên, tải Pine Logs riêng cho từng bản. Khi có log mới sau mốc đăng ký, dùng `python3 forPhan/scripts/native_expanded_holdout.py evaluate --plan forPhan/kiem-thu/native-expanded-plan-20261218.json --symbol BINANCE:BTCUSDT --timeframe 45 --pair /path/sec.csv /path/for.csv --out /tmp/review.json`. Có thể truyền nhiều `--pair`. Công cụ yêu cầu biên nhận hai bản và chỉ chấm nến sau mốc. Kết quả chỉ cho phép xem xét thủ công, không tự phát hành.

Để lập báo cáo lịch sử từ log đã tải, dùng `expand_native_pairs.py` với manifest JSON gồm các phần tử có `symbol`, `timeframe`, `sec`, `for`. Truyền `--manifest`, `--out-dir`, `--archive-dir`, `--date YYYYMMDD`. Chỉ lưu báo cáo tổng hợp được phép chia sẻ vào kho chung.

### Biên nhận trên phần nến trùng

[Báo cáo biên nhận](../nghien-cuu-chung/doi-chieu/forphan-settings-overlap-20261218.json) xác minh 17 cặp trên 598–599 nến trùng với báo cáo lịch sử. Chỉ 7 cặp còn lại có biên nhận toàn mẫu. Probe nhẹ tạo bằng `python3 forPhan/scripts/native_settings_fast_probe.py for /tmp/for.pine` và tương tự cho `sec`. Probe dùng 600 nến để giảm chi phí ghi log, giữ nguyên lịch sử tính tín hiệu.

Dùng [kế hoạch hiện hành](kiem-thu/native-current-plan-20261218.json) cho dữ liệu sau mốc mới. Kế hoạch trước đã được thay thế vì có thêm dữ liệu được xem. Lệnh đánh giá là `python3 forPhan/scripts/native_review_current.py evaluate --plan forPhan/kiem-thu/native-current-plan-20261218.json --symbol BINANCE:BTCUSDT --timeframe 45 --pair /path/sec.csv /path/for.csv --out /tmp/review.json`. Công cụ không tự phát hành.

### Ma trận native đầy đủ

[96 cặp](../nghien-cuu-chung/MA-TRAN.md) có đối chiếu lịch sử và biên nhận thông số. [Báo cáo tổng hợp](../nghien-cuu-chung/doi-chieu/forphan-paired-all-20261218.json) chưa chứng minh hiệu quả ngoài mẫu. Với log lệch vài nến ở hai đầu, `native_window_pairs.py` chỉ dùng đoạn chung liên tục và ghi số nến bỏ. Mọi OHLC trong đoạn chung phải khớp.

Dùng [kế hoạch mới](kiem-thu/native-all-plan-20261218.json) và lệnh `python3 forPhan/scripts/native_review_all.py evaluate --plan forPhan/kiem-thu/native-all-plan-20261218.json --symbol BINANCE:BTCUSDT --timeframe 45 --pair /path/sec.csv /path/for.csv --out /tmp/review.json` khi có dữ liệu mới sau mốc. Các kế hoạch trước chỉ lưu lịch sử.

### Xác minh ba chế độ trên Pine hiện hành

[Đối chiếu sơ bộ BTCUSDT 45m](../nghien-cuu-chung/doi-chieu/forphan-btc45-modes-unattested-20261218.json) dùng ba log lịch sử ghi mã băm Pine hiện hành. Các log thiếu biên nhận thiết lập nên chỉ dùng tham khảo. Công cụ `review_unattested_modes.py` ghi mã băm từng log, điểm ba chế độ và cửa sổ tuần tự. Log không đủ mở cổng phát hành.

### So sánh secPhan và forPhan

[BTCUSDT 45m](../nghien-cuu-chung/doi-chieu/forphan-secphan-btc45-paired-events-20261218.json) và [ma trận 96 tổ hợp](../nghien-cuu-chung/doi-chieu/forphan-secphan-native-events-matrix-20261218.json) đối chiếu điểm vào, thoát, giá và thời gian đã ghi trên OHLC khớp nhau. Mã lệnh đảo chiều có thể ghi giờ thoát trong trường thời gian sự kiện. Độ lệch thời gian trường này không luôn là độ trễ vào lệnh.

Chạy lại bằng `python3 forPhan/scripts/compare_native_matrix.py --out /tmp/paired-events.json` khi có log gốc cục bộ. Đoạn khởi động 200 nến được bỏ. 17 tổ hợp chỉ có biên nhận thiết lập trên đoạn chồng lấp. Kết quả lịch sử chưa xác nhận hiệu quả ngoài mẫu.

[Kiểm kê](../nghien-cuu-chung/doi-chieu/forphan-native-mode-status-20261218.json) cho thấy báo cáo ba chế độ BTCUSDT 45m dùng mã băm Pine cũ. Chưa có bộ ba có biên nhận cho nguồn hiện hành.

Tạo ba probe tạm bằng `python3 forPhan/scripts/native_mode_verified.py probe strong --out /tmp/strong.pine`, lặp với `balanced` và `protect`. Chạy từng probe trên cùng nguồn, mã, khung và phiên rồi tải Pine Logs. Probe bật ba loại cảnh báo và kiểm tra thông số. Đánh giá bằng `python3 forPhan/scripts/native_mode_verified.py evaluate --strong /tmp/strong.csv --balanced /tmp/balanced.csv --protect /tmp/protect.csv --cost-bps 10 --out /tmp/forphan-mode-verified.json`. Công cụ chỉ dùng nến chung liên tục, kiểm tra lệnh xác nhận giống nhau, chọn chế độ trên validation và chấm cửa sổ kế tiếp. Các cảnh báo không tạo lợi nhuận lệnh riêng. Probe mới chưa được biên dịch trên TradingView.

### Chấm hàng loạt sau mốc đăng ký

`native_review_batch.py` tổng hợp 96 cặp đã đăng ký. Manifest là danh sách JSON, mỗi phần tử có `symbol`, `timeframe`, `pairs` và `modes`. Mỗi phần tử `pairs` chứa đường dẫn `sec`, `for`. `modes` chứa đường dẫn `strong`, `balanced`, `protect` từ probe có biên nhận. Giữ log thô cục bộ theo điều khoản nguồn giá.

```sh
python3 forPhan/scripts/native_review_batch.py --manifest /path/manifest.json --out /tmp/batch.json --require-complete
```

Công cụ chỉ chấm nến sau mốc trong `native-all-plan-20261218.json`, đối chiếu OHLC và lệnh xác nhận giữa các probe. Cần ít nhất 335 nến chung để tạo ba cửa sổ chế độ, cùng đủ lệnh và tín hiệu theo tiêu chí. Với khung tuần, thời gian thu thập có thể kéo dài nhiều năm. Thiếu dữ liệu, tín hiệu hoặc biên nhận sẽ chặn xét duyệt. Không truyền manifest sẽ hiển thị toàn bộ cặp chưa nộp. Kết quả không tự mở phát hành.

Bộ xét duyệt cũng chặn nếu lệnh có SL sai phía giá vào hoặc điểm rủi ro không hợp lệ. Lệnh cắt qua ranh giới cửa sổ có thể không được tính vào cửa sổ đó.

Sau khi người có trách nhiệm đã rà soát bằng chứng, lưu báo cáo đầy đủ tại `kiem-thu/native-batch-review.json`. Biên bản duyệt riêng `kiem-thu/native-batch-approval.json` phải ghi `reviewed`, `reviewer`, `reviewed_at` có múi giờ, `plan_sha256` và `report_sha256` đúng mã băm. Không tạo biên bản duyệt khi chưa rà soát. Cổng cũ vẫn yêu cầu đủ native compile, OHLC, comparison và walk-forward. Bộ hàng loạt bổ sung kiểm tra phạm vi 96 cặp.

### Nhận log TradingView tự động

```sh
python3 forPhan/scripts/native_inbox.py --inbox /path/logs --out /tmp/inventory.json --manifest-out /tmp/manifest.json
python3 forPhan/scripts/native_review_batch.py --manifest /tmp/manifest.json --out /tmp/batch.json --require-complete
```

Thư mục đầu vào chứa log `.csv`, `.log` hoặc `.txt`. Công cụ kiểm tra biên nhận, nguồn, mã, khung và mốc thời gian. Mỗi tổ hợp cần log secPhan, forPhan và ba probe chế độ. Công cụ chọn bản mới nhất theo thời gian nến, chặn trường hợp cùng thời điểm nhưng khác nội dung và kiểm tra các log đã chọn khớp nhau. Manifest chỉ chứa tổ hợp đủ log khớp; báo cáo kiểm kê ghi các tổ hợp còn thiếu. Giữ log và manifest có đường dẫn cục bộ ngoài Git theo điều khoản nguồn dữ liệu.

### Walk-forward hồi cứu

[Báo cáo](../nghien-cuu-chung/doi-chieu/forphan-native-retrospective-wf-20261218.json) ghi từng cửa sổ huấn luyện, xác thực và kiểm tra của 96 tổ hợp. Quy tắc chọn giữa hai luồng xác nhận cố định trên dữ liệu huấn luyện và xác thực. Điểm kiểm tra chỉ được tính sau bước chọn. Có 79 tổ hợp có biên nhận cho toàn bộ đoạn và 17 chỉ có biên nhận trên đoạn chồng lấp.

Chạy lại từ gốc kho khi có log gốc trong `forPhan/kiem-thu/native-captures-local` bằng `python3 forPhan/scripts/native_retrospective_walk_forward.py --out /tmp/forphan-wf.json`. Báo cáo ghi chi phí giả định 10 điểm cơ bản mỗi vòng, bỏ lệnh cắt ranh giới cửa sổ. Dữ liệu đã được xem trước nên kết quả chỉ dùng nghiên cứu, chưa xác nhận ba chế độ hoặc mở phát hành.

### Thử bộ lọc trên ma trận

[Báo cáo bộ lọc](../nghien-cuu-chung/doi-chieu/forphan-native-filter-matrix-20261218.json) thử ADX/DMI 14, hiệu quả đường giá 10 nến và kết hợp hai bộ lọc. Bộ lọc chỉ loại lệnh vào đã ghi và giữ lối thoát gốc. Chưa có xác nhận Pine cho các biến thể này. Chạy lại bằng `python3 forPhan/scripts/native_filter_matrix_research.py --out /tmp/forphan-filter-matrix.json` khi có log cục bộ.

### OHLC spot Binance

[Ảnh chụp dữ liệu](../du-lieu/binance/forphan-snapshot-20261218/manifest.json) chứa phản hồi API gốc nén cho BTCUSDT, ETHUSDT, SOLUSDT. Các nến chưa đóng bị loại khỏi thống kê. Binance không cung cấp 45m trong danh sách khung này. [Tài liệu API](https://developers.binance.com/en/docs/products/spot/rest-api).

Kiểm tra lại bằng `python3 forPhan/scripts/collect_binance_snapshot.py --verify du-lieu/binance/forphan-snapshot-20261218`. Thu đợt mới bằng `--out /path/new-snapshot`. Dữ liệu Binance dùng cho nghiên cứu OHLC và chưa xác nhận tín hiệu Pine hoặc khớp phiên TradingView.

[Đối chiếu nến trùng thời gian](../nghien-cuu-chung/doi-chieu/forphan-binance-tv-overlap-20261218.json) ghi riêng từng sai khác giữa API Binance và log TradingView. Có thể chạy lại bằng `python3 forPhan/scripts/audit_binance_tv_overlap.py --snapshot du-lieu/binance/forphan-snapshot-20261218 --out /tmp/binance-tv.json` khi có log TV cục bộ. Không sử dụng đoạn có sai khác làm bằng chứng khớp giá.

[Kiểm tra mô hình Supertrend](../nghien-cuu-chung/doi-chieu/forphan-binance-st-proxy-20261218.json) so điểm vào của mô hình 10/3 với log forPhan trên đoạn lịch sử khớp giá, sau 200 nến khởi động. Mô hình chỉ xét nến chart, chưa tái hiện thoát khung nhỏ, cảnh báo hoặc lệnh thực tế. Tín hiệu sau mốc trong báo cáo là tín hiệu mô hình, chưa được TradingView xác nhận.

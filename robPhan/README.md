# robPhan

Robot MT5 phát triển độc lập. [Kết quả đối chiếu chung](../nghien-cuu-chung/) và [nhật ký chung](../NHAT-KY.md#robphan) lưu bối cảnh nghiên cứu.

## Bản phát triển 1.0.1

[EA MT5](mt5/robPhan.mq5) lấy forPhan v1.0.1 làm đặc tả mục tiêu. [Biên bản nguồn](kiem-thu/forphan-target-1.0.1.json) ghi phạm vi đã triển khai. Hiện có Supertrend xác nhận 45m, ghép từ M15 đã đóng theo UTC, và ánh xạ 12 mã. Chưa có đầy đủ thoát khung nhỏ, TP động và trạng thái Pine. SL tại broker có thể khớp trong nến. Tắt trailing broker mặc định.

- Thứ tự `BrokerSymbols` là XAUUSD, XAGUSD, BTCUSDT, ETHUSDT, SOLUSDT, EURUSD, GBPUSD, USDJPY, SPX500USD, NAS100USD, AAPL, NVDA. Thay bằng đúng 12 tên mã của tài khoản Exness, xác minh nguồn và phiên. Tên mặc định chỉ là gợi ý.
- `SignalProfiles` cho phép nhập hồ sơ đã xác minh theo từng mã, ví dụ `XAUUSD=14/2;ETHUSDT=14/2`. Mặc định trống dùng ATR 10/3. Không tự áp hồ sơ TradingView sang feed Exness.
- `MaxAccountLeverage=100` giới hạn tài khoản tối đa 1:100 cho lệnh mới. MT5 tính ký quỹ từng mã qua `OrderCalcMargin`. Khối lượng dùng `OrderCalcProfit` tại SL, làm tròn xuống bước lot và giảm khi thiếu ký quỹ.
- Mặc định demo tối đa 2 vị thế, mỗi nhóm tối đa 1 vị thế. Rủi ro mỗi lệnh tối đa 0,5%, tổng theo SL 1%, mỗi nhóm 0,5%, ký quỹ 20% equity. Nhóm gồm kim loại, crypto, ngoại hối USD và cổ phiếu/chỉ số Mỹ. Giới hạn nhóm tính cả vị thế khác trên các mã đã ánh xạ. `RiskCostPerLot` là chi phí khứ hồi ước tính theo tiền tài khoản mỗi lot, mặc định 0 do chưa có số liệu thực. Gap, trượt giá và phí có thể làm lỗ vượt mức dự kiến.
- Chỉ ghi tín hiệu mặc định. Lệnh demo cần bật cả ba xác nhận. Tài khoản thật bị khóa. Kiểm tra lệch giờ máy chủ và quy tắc DST trước khi chạy.

[Biên nhận MetaEditor](kiem-thu/native-1.0.1.json) ghi 0 lỗi, 0 cảnh báo. Chưa kiểm thử thực thi MQL 1.0.1, Strategy Tester hoặc khớp lệnh Exness.

### Nghiên cứu số mã đồng thời ngày 19/12

[Báo cáo](../nghien-cuu-chung/doi-chieu/robphan-concurrency-20261219.json) so sánh 1/2/3/4/6/12 vị thế, rủi ro 0,5% và 1%, phí giả định 10/20 bps và đòn bẩy 1:20/1:100. Năm cửa sổ kiểm tra liên tiếp bắt đầu không có vị thế. Dữ liệu 12 mã lịch sử 45m có kỳ kiểm tra 03–18/12. Binance BTC/ETH/SOL có kỳ kiểm tra 27/09–18/12. Binance dùng Supertrend 10/3 làm mô hình thay thế, nguồn và khớp lệnh khác Exness.

Với hai vị thế, rủi ro 0,5% mỗi lệnh, tổng 1%, đòn bẩy giả định 1:100 và trần một vị thế mỗi nhóm, 12 mã đạt +2,01% ở phí 10 bps và +0,59% ở phí 20 bps. Sụt giảm lớn nhất trong một cửa sổ lần lượt 2,14% và 2,20%. Bỏ trần số vị thế nhóm cho +1,13% và −0,04%. Trên ba mã crypto, trần nhóm chỉ cho một vị thế và đạt +3,59% ở 10 bps, so với +8,48% khi cho hai vị thế cùng nhóm. Sụt giảm lớn nhất lần lượt 2,73% và 5,18%.

Mô phỏng đánh dấu theo giá đóng nến và thời điểm sự kiện, dùng SL giả định với giá mở cửa bất lợi khi có gap. Chưa có dữ liệu tick, phí Exness, bước lot hay swap thực. Mô hình giữ rủi ro ban đầu của vị thế, EA tính rủi ro từ giá hiện tại tới SL. Các cửa sổ đã được xem và mẫu 12 mã ngắn. Kết quả mang tính thăm dò, chưa chứng minh cấu hình tối ưu. EA xét tín hiệu đồng thời theo thứ tự `BrokerSymbols`.

Tái tạo bằng `python3 robPhan/scripts/research_concurrency.py --out <tệp-mới.json>` từ gốc kho. Cần log TradingView cục bộ khớp mã băm và các archive Binance trong kho.

### Nghiên cứu khối lượng

[Bảng kịch bản](../nghien-cuu-chung/doi-chieu/robphan-sizing-scenarios-20261219.json) thử 1:100, 1:50, 1:20, SL 0,25–4%, rủi ro 0,25–1%, 1–12 cơ hội và chi phí giả định 0/10 bps. Vốn giả định 10.000, hợp đồng giả định 10.000/lot, bước 0,01 lot. Tại 1:100, SL 1%, rủi ro 1%, phí 0, bốn vị thế dùng 4% rủi ro và 4% ký quỹ. Có phí giả định 10 bps, mô hình có thể mở thêm một vị thế rất nhỏ trước khi chạm trần. Số vị thế thực phụ thuộc lot tối thiểu, ký quỹ và phí từng mã.

`python3 robPhan/nghien-cuu/sizing.py --out <tệp-mới.json>` tái tạo bảng. Mô hình dùng ký quỹ tuyến tính giả định, chưa tính tương quan, gap hoặc điều kiện Exness thực.

### Phân bổ đồng thời, nghiên cứu ban đầu

[Nghiên cứu danh mục 45m](../nghien-cuu-chung/doi-chieu/robphan-portfolio-45m-20261219.json) dùng 12 nguồn TradingView lịch sử, chia theo thời gian 50% huấn luyện, 25% xác thực và 25% kiểm tra. Mô phỏng so sánh 1/2/4/6/8/12 vị thế, chọn mã theo huấn luyện hoặc theo dõi toàn bộ. Với chi phí giả định 10 bps và đòn bẩy 1:100, theo dõi cả 12 và tối đa 4 vị thế cho kết quả xác thực +4,62%, kiểm tra +0,54%. Với thứ tự mặc định EA và trần nhóm 2%, kết quả là +0,05% và −0,32%, sụt giảm đo được ở kỳ kiểm tra 4,77%. Với 20 bps, phương án 4 vị thế chưa có trần nhóm đạt −2,31% kỳ kiểm tra.

Với thứ tự mã mặc định của EA, phép thử 4 vị thế cho +5,02% xác thực và +1,11% kiểm tra khi chưa có trần nhóm. Thêm trần nhóm 2% cho +0,05% và −0,32%, sụt giảm đo được kỳ kiểm tra 4,77% so với 5,99%. Trần nhóm được chọn làm giới hạn rủi ro demo, chưa chứng minh cải thiện lợi nhuận.

Chưa xác định số mã tối ưu hay lợi nhuận Exness. Các kỳ bắt đầu không có vị thế, mô hình chỉ đo sụt giảm theo vốn đã chốt và đánh dấu cuối kỳ. Chưa tính sụt giảm trong lệnh, lot, spread theo thời điểm, swap và trượt giá thực. Nguồn Pine lịch sử có trước thay đổi trình bày. Bảng xếp hạng dùng dữ liệu huấn luyện, còn EA xét theo thứ tự `BrokerSymbols` khi nhiều mã cùng có tín hiệu. Trần nhóm chỉ là giới hạn theo danh mục quy ước, chưa đo tương quan thực.

Tái tạo bằng `python3 robPhan/scripts/research_portfolio.py --captures <thư-mục-log-gốc> --out <tệp-mới.json>`. Cần log TradingView cục bộ khớp mã băm trong báo cáo.

[Pilot so với forPhan](../nghien-cuu-chung/doi-chieu/robphan-forphan-pilot-btc45-20261219.json) có 12/12 đảo chiều thô trùng trên BTCUSDT 45m sau khởi động. Đây là phép đối chiếu bản Python, chưa xác nhận EA MQL5 đầy đủ.

### Đối chiếu tham chiếu Pine

[Báo cáo chung](../nghien-cuu-chung/doi-chieu/robphan-pine-reference-20261218.json) so sánh đảo chiều Supertrend Python với BUY/SELL xác nhận của secPhan trên OHLC Pine Logs đã thu. Dữ liệu gốc giữ cục bộ. Có thể chạy lại từng mã bằng `python3 robPhan/scripts/audit_pine_reference.py <log> --feed <nguồn:mã> --timeframe <khung> --length <ATR> --factor <hệ số> --side both --out <báo-cáo>`. Dùng `--side buy` cho mẫu cổ phiếu chỉ BUY.

Phép đo bỏ 200 nến đầu và dùng tham số đúng hồ sơ Pine của từng mẫu. Bộ tham chiếu chỉ đo đảo chiều thô. Chưa kiểm tra mã MQL chạy trong Strategy Tester, nến M15 ghép 45 phút hoặc quy tắc vị thế và thoát của secPhan.

### Walk-forward Supertrend trên Binance

Chạy `python3 robPhan/scripts/walk_forward_binance.py --out <tệp.json>` từ gốc kho. Báo cáo dùng nến Spot 1m đã kiểm mã băm, ghép theo UTC và chọn tham số trên validation trước mỗi cửa sổ ngoài mẫu. So sánh với Supertrend dùng tham số hồ sơ secPhan theo mã và khung. Phí khứ hồi giả định 10 điểm cơ bản.

[Báo cáo chung](../nghien-cuu-chung/doi-chieu/binance-chart-walk-forward-20261218.json) có kết quả từng cửa sổ. Mô phỏng đảo chiều theo giá đóng nến, chưa mô phỏng stop tại broker, spread, swap, trượt giá hoặc danh mục. Lệnh bán trên Spot chỉ là mô phỏng. Khung 1D và 1W chưa đủ nến khởi động. Không dùng để chọn mặc định giao dịch.

### Kiểm thử lõi MQL

[Báo cáo ghép nến](../nghien-cuu-chung/doi-chieu/binance-aggregation-20261218.json) đối chiếu OHLC Binance 1m, 15m và 45m. Tái tạo bằng \`python3 robPhan/scripts/audit_bar_aggregation.py --out <báo-cáo.json>\`.

[Báo cáo lịch sử lõi MQL](../nghien-cuu-chung/doi-chieu/robphan-native-core-20261218.json) ghi kết quả chạy script chỉ đọc trên MT5 và so sánh với Python. Để tái lập từ gốc kho

1. Chạy \`python3 robPhan/scripts/native_parity_v101.py prepare <thư-mục-tạm>\`.
2. Biên dịch \`PhanParity.mq5\` trong MetaEditor. Chép EX5 vào MQL5/Scripts và hai tệp CSV đầu vào vào MQL5/Files của MT5 thử nghiệm tách riêng. Tắt giao dịch và kết nối mạng khi chạy script.
3. Chép hai tệp \`*_result.csv\` từ MQL5/Files về thư mục tạm, giữ nguyên các tệp đã tạo.
4. Chạy \`python3 robPhan/scripts/native_parity_v101.py compare <thư-mục-tạm> --out <báo-cáo.json>\`.

Script chỉ gọi hàm ghép nến và Supertrend trích từ EA, không gửi lệnh. Phép đo dùng tối đa 1.800 nến M15 đã đóng mỗi mã và bốn độ lệch giờ cố định. Chưa kiểm tra vòng đời lệnh, phiên broker, chuyển giờ mùa hè hoặc toàn bộ Strategy Tester.

### So sánh 2, 3 và 4 vị thế

[Báo cáo](../nghien-cuu-chung/doi-chieu/robphan-three-four-20261219.json) thử 0,5%/0,75%/1% mỗi lệnh và một phương án giữ tổng rủi ro 1%. Mỗi nhóm tối đa một vị thế. Với phí giả định 10 bps, rủi ro 0,5% mỗi lệnh, 2/3/4 vị thế đạt +2,01%/+0,17%/+0,75% lợi nhuận ghép qua năm kỳ. Sụt giảm lớn nhất mỗi kỳ lần lượt 2,14%/3,93%/3,89%. Với phí 20 bps, lợi nhuận lần lượt +0,59%/−1,73%/−1,51%.

Giữ tổng rủi ro 1% ở phí 10 bps, 2/3/4 vị thế đạt +2,01%/+0,13%/+0,40%. Mẫu 12 mã ngắn, đã được xem trước và phí chỉ là giả định. Giữ hai vị thế làm mặc định demo. Chạy lại bằng `python3 robPhan/scripts/compare_three_four.py --out <tệp-mới.json>` với log TradingView cục bộ.

### Xếp hạng mã để theo dõi

[Báo cáo ưu tiên](../nghien-cuu-chung/doi-chieu/robphan-symbol-priority-20261219.json) xếp theo điểm xác thực sau phí giả định 20 bps, có phạt drawdown và giảm trọng số mẫu nhỏ. Cần ít nhất 3 lệnh huấn luyện và 2 lệnh xác thực. Thứ tự thăm dò là EURUSD, ETHUSDT, BTCUSDT, XAUUSD, SPX500USD, XAGUSD, SOLUSDT, NAS100USD, GBPUSD, USDJPY. AAPL và NVDA thiếu mẫu để xếp hạng. Chỉ ba mã đầu có điểm dương ở 20 bps. ETH và BTC cùng nhóm crypto.

Trong năm kỳ lịch sử, chính sách chọn tối đa sáu mã theo điểm quá khứ đạt +2,65% ở 10 bps và +1,28% ở 20 bps. Thứ tự cố định đạt +2,01% và +0,59%. Sụt giảm lớn nhất mỗi kỳ tại 20 bps lần lượt 2,58% và 2,20%. Chính sách chỉ lấy mã có điểm dương cho −0,98% ở 20 bps. Chưa đủ bằng chứng để đổi thứ tự EA. Kết quả thay đổi theo chi phí và đã thử nhiều chính sách trên lịch sử từng xem.

Tái tạo bằng `python3 robPhan/scripts/rank_symbols.py --out <tệp-mới.json>` với log cục bộ. Thứ hạng chỉ áp dụng cho nguồn và khung 45m trong báo cáo, chưa xác minh trên Exness.

### M15, bộ lọc M45 và thoát theo M1/M5

[Báo cáo thử](../nghien-cuu-chung/doi-chieu/robphan-m15-micro-20261219.json) dùng OHLC Binance Spot 1m của BTC/ETH/SOL, kiểm tra năm cửa sổ 27/09–18/12/2026. M15 Supertrend 10/3 tạo điểm vào khi đảo hướng. So sánh lọc hướng M45 đã đóng với không lọc, rồi thử thoát theo M15 hoặc hướng M1/M5 đã đóng. Lệnh khớp giả định tại mở cửa phút kế tiếp, SL cố định theo M15 và xử lý gap bất lợi. Không vào lại trước lần đảo M15 tiếp theo.

Ở phí giả định 20 bps, M15 không lọc có 516 lệnh, −19,60R và PF 0,93. Lọc M45 còn 180 lệnh, −1,16R và PF 0,99. Với lọc M45, thoát M1 một nến đối hướng đạt −37,50R, M5 một nến đạt −42,15R. Ở 10 bps, M15 không lọc đạt +30,40R và có lọc +16,97R. Chưa có bằng chứng đủ để đổi mặc định.

R là rủi ro giá ban đầu của từng lệnh. Tổng R gộp không phải lợi nhuận danh mục. Các lệnh cắt qua ranh giới cửa sổ bị loại theo thời điểm thoát của phương án M15 để so sánh cùng điểm vào. Dữ liệu đã được xem, thiếu tick, phí và khớp Exness. Bán khống Spot chỉ là giả lập. Kết quả chưa áp dụng cho vàng, ngoại hối hoặc cổ phiếu.

Tái tạo bằng `python3 robPhan/scripts/research_m15_micro.py --out <tệp-mới.json>` với archive Binance trong kho. EA hiện vẫn dùng M45.

### Thử chốt một phần theo M1/M5

[Báo cáo](../nghien-cuu-chung/doi-chieu/robphan-partial-exit-20261219.json) so sánh chốt 25/50/75% khi Supertrend M1/M5 đã đóng báo ngược hướng. Thử chốt ngay theo tín hiệu hoặc khi lãi chưa thực hiện đạt 0,5R/1R. Phần còn lại giữ lối thoát M15 và SL ban đầu. So sánh trên cùng lệnh vào với M45 lọc hướng và không lọc.

Với lọc M45, 180 lệnh, phí giả định 20 bps cộng 2 bps trên phần chốt sớm, M15 không chốt sớm đạt −1,16R. Chốt 50% khi lãi ít nhất 1R và M1 đối hướng 5 nến đạt +2,72R, M5 đối hướng một nến đạt +3,34R. Cả hai vượt mốc M15 ở 3/5 kỳ. Kết quả theo mã còn khác nhau, phần lớn cải thiện ở ETH.

Đây là kết quả thăm dò trên dữ liệu đã xem, có nhiều cấu hình được thử. Chưa xác nhận trên dữ liệu Exness mới. Phí chia theo khối lượng, chưa tính lot tối thiểu, spread biến động, swap hoặc trượt giá thực. EA chưa triển khai chốt một phần.

Tái tạo bằng `python3 robPhan/scripts/research_partial_exit.py --out <tệp-mới.json>`.

### Thử tự động tối đa bốn mã

[So sánh bốn mã](../nghien-cuu-chung/doi-chieu/robphan-four-symbols-20261219.json) dùng tín hiệu Pine 45m lịch sử cho EURUSD, ETHUSDT, BTCUSDT, XAUUSD. Năm kỳ kiểm tra 03–18/12, phí giả định 20 bps mỗi vòng, ký quỹ tuyến tính 1:100. Giữ tổng rủi ro 1%, hai vị thế tối đa 0,5% mỗi lệnh đạt +3,38%, sụt giảm lớn nhất mỗi kỳ 1,61%. Bốn vị thế tối đa 0,25% đạt +2,16%, sụt giảm 1,37%. Mô hình từng có bốn vị thế cùng mở nhưng tối đa hai lệnh mở đúng cùng dấu thời gian.

Khi cho phép tổng rủi ro 2% và 0,5% mỗi lệnh, bốn vị thế đạt +4,31% và sụt giảm 2,72% ở 20 bps. Mẫu ngắn và đã xem trước. Nguồn khác Exness, SL và giá đánh dấu theo nến 45m, chưa có phí, bước lot hoặc khớp lệnh thực. Rủi ro giữ chỗ theo SL ban đầu có thể khác EA.

[Preset bốn mã](mt5/presets/robPhan-four-demo.set) dành cho thử demo, mặc định khóa gửi lệnh. `EnabledCanonicalSymbols` chọn mã và thứ tự xử lý tín hiệu cùng lúc. Preset cho tối đa 4 vị thế, 0,25% mỗi lệnh, tổng 1%, nhóm tối đa 0,5%, tối đa 2 vị thế mỗi nhóm. BTC và ETH cùng nhóm. Tên broker, lệch UTC, chi phí và lot cần xác minh trong MT5 trước khi bật demo. EA xét từng lệnh theo thứ tự và điều kiện hiện có. EA vẫn dùng M45, chưa triển khai M15 hoặc chốt một phần. Tài khoản thật bị khóa.

Chạy lại bằng `python3 robPhan/scripts/research_four_symbols.py --out <tệp-mới.json>` với log TradingView cục bộ.

### Khối lượng và lợi nhuận tối đa trong mô phỏng

[Báo cáo](../nghien-cuu-chung/doi-chieu/robphan-profit-risk-20261219.json) thử 2/3/4 vị thế, rủi ro 0,25–1% mỗi lệnh, trần tổng và nhóm khác nhau, phí giả định 10/20/40/80 bps. Dùng tín hiệu M45 của bốn mã, năm kỳ 03–18/12. Có thêm phương án giữ tổng rủi ro 1% và nhóm 0,5%.

Ở 20 bps, trong các kịch bản mở trần rủi ro theo số lệnh, hai vị thế 1% mỗi lệnh đạt +9,12% với sụt giảm lớn nhất mỗi kỳ 3,48%. Bốn vị thế 1% đạt +8,60% với sụt giảm 5,34%. Tại 10 bps, bốn vị thế đạt +13,68%. Tại 80 bps, mọi kịch bản đều lỗ. Những phương án rủi ro cao có thể mất vốn lớn hơn khi khớp thực.

Với tổng 1% và trần nhóm 0,5%, hai vị thế đạt +3,38%, bốn vị thế +2,16% ở 20 bps. Số lệnh và vòng quay được ghi theo kỳ. Không tăng mặc định hoặc bật lệnh thật dựa trên mẫu ngắn đã xem. Chưa tính lot tối thiểu, phí Exness hoặc trượt giá thực.

Tái tạo bằng `python3 robPhan/scripts/research_profit_risk.py --out <tệp-mới.json>`.

### Pilot demo 1.000 USD

[Preset 1.000 USD](mt5/presets/robPhan-1000-demo.set) theo dõi EURUSD, ETHUSD, BTCUSD, XAUUSD. Tối đa hai vị thế, mỗi lệnh 0,25%, tổng 0,5%, tối đa một vị thế mỗi nhóm và ký quỹ tối đa 20% equity. Trần vốn tính rủi ro là 1.000 USD. SL có thể trượt giá nên mức lỗ thực tế có thể cao hơn.

Preset khóa gửi lệnh. Trong MT5, gắn một EA robPhan lên một chart và tải preset. Kiểm tra tên 12 mã theo đúng thứ tự trong BrokerSymbols, xác minh độ lệch giờ máy chủ so với UTC và việc tài khoản là demo. Điền RiskCostPerLot theo chi phí khứ hồi ước tính bằng tiền tệ tài khoản trên một lot; giá trị 0 ban đầu chưa tính phí. Sau khi xác minh mới bật các cờ xác nhận và EnableDemoOrders. EA từ chối tài khoản thật. Kiểm tra thông số lot thực trong MT5, đặc biệt ETHUSD có thể yêu cầu tối thiểu 0,1 lot theo Exness. Bỏ qua lệnh nếu lot tối thiểu vượt ngân sách.

Trần 1:100 áp dụng cho đòn bẩy tài khoản; ký quỹ từng mã do broker tính. Nếu tài khoản có đòn bẩy cao hơn, EA không mở lệnh. Theo dõi nhật ký khớp lệnh, spread, phí, trượt giá và lệnh bị từ chối trước khi cân nhắc thay đổi cấu hình. Không gắn thêm bản EA có cùng Magic trên tài khoản.

# Kế hoạch nghiên cứu TV lần tiếp theo

Ngày ghi: **13/12/2026, giờ Việt Nam**. Trạng thái: **CHƯA BẮT ĐẦU — ghi để triển khai lần sau**.

Yêu cầu người dùng: “Tiếp tục kiểm chứng trên dữ liệu TV, thống kê và tối ưu tham số riêng từng nhóm, từng mã, lưu đầy đủ kết quả và ghi chú vào repo.” Trong lần ghi kế hoạch này không mở phép thử, thu dữ liệu mới, thay tham số hoặc phát hành. Chỉ bắt đầu khi người dùng yêu cầu tiếp tục nghiên cứu. Không tạo lịch chạy tự động.

## 1. Mục tiêu và phạm vi

Tìm cấu hình bám sát nhịp giá, giảm nhiễu/độ trễ và cơ hội bỏ lỡ, giữ được phần biến động thuận tốt hơn. Tối ưu theo **loại thị trường → ngành/nhóm → từng mã → nhà cung cấp TV/khung/phiên/cơ sở giá**. Không dùng một bộ cho mọi tài sản hoặc suy kết quả một mã thành cả ngành. Không khẳng định tối đa lợi nhuận tương lai.

Chỉ lấy nến/giá/hoạt động hoặc khối lượng trên TradingView. Giữ năm nhóm tài sản đã thống nhất; dùng danh mục31 cổ phiếu/15 nhóm để chọn đại diện, không thay năm nhóm gốc. Ưu tiên EURUSD → XAUUSD → XAGUSD → ETH → BTC, sau đó các nhóm cổ phiếu Mỹ. VN để sau cùng, không lấy mới intraday nhằm tiết kiệm usage. Không nghiên cứu tích hợp sàn/tài khoản.

## 2. Điểm xuất phát đã lưu — không thu lại từ đầu

- Bản cơ sở: [secPhan1.4.0](https://github.com/phucduckhanh/secPhan/releases/tag/secPhan-1.4.0), merge `aeac99c02bb97d9d057b2224b734b02c84460663`.
- [Kết quả TV](KET-QUA-TV.md):51 ngữ cảnh ×9 ST ×3 đoạn =1.377 dòng, và20 ngữ cảnh ×9 ý tưởng vào sớm =180 dòng.
- [Danh mục cổ phiếu](DANH-MUC-TV.md):31 mã/15 nhóm, nguồn thực, AVG30 và các đặc thù60 phiên đã ghi.
- [Bằng chứng gốc, CSV và hash](kiem-chung-1.4.0/), [tiêu chí và bốn hồ sơ khảo sát](../cau-hinh/ho-so-tham-so-tv.json), [biên bản Pine](../kiem-thu/chi-bao/native-1.4.0.json).
- Công cụ: `nghien-cuu/tradingview_profiles.pine`, `nghien-cuu/tradingview_research.pine`; báo cáo tái tạo bằng `scripts/analyze_tv_profiles.py`. Đọc mã/biên bản và dùng lại số liệu trước khi yêu cầu chart tính lại.

Các đoạn cũ đã được xem; không dùng lại rồi gọi là ngoài mẫu chưa xem. Bốn hồ sơ là hiệu chỉnh khảo sát, chưa có kiểm chứng mạnh cho mọi nhóm/mã. Các phép thử ST/vào sớm chưa mô phỏng đầy đủ cách vào close, TP động, nguồn1m và thoátLTF của sản phẩm.

## 3. Thứ tự công việc khi được tiếp tục

| Bước | Việc làm | Đầu ra bắt buộc |
|---|---|---|
|1|Khoá phiên bản mã, nguồn, cửa sổ và tiêu chí trước khi xem kết quả mới|Biên bản thiết kế phép thử có ngày/hash, giả thuyết và giới hạn số bộ sẽ thử|
|2|Đối chiếu bộ tính nghiên cứu với tín hiệu thực của1.4.0|Danh sách điểm khớp/lệch, nguyên nhân và giới hạn; không lấy mô hình thoát khác làm bằng chứng toàn sản phẩm|
|3|Kiểm độ bền mốc ST10/3 và bốn hồ sơ hiện có trên giai đoạn mới|Kết quả cùng điều kiện, mẫu/exclusion theo từng nguồn/mã/khung; giữ cả hồ sơ thất bại|
|4|Thử riêng ATR/hệ sốST, RSI, WaveTrend, EMA, Squeeze/hoạt động và cách TP/thoát|Mỗi lần thay một yếu tố, có cấu hình cơ sở đối chứng; ghi tất cả tham số đã thử|
|5|Thử phối hợp vào sớm, nến khung nhỏ, MA co và break|Đo phần bắt sớm đổi lấy đảo sai/nhịp bỏ lỡ; không tự thêm mọi yếu tố thành cửa lọc bắt buộc|
|6|Kiểm cuốn chiếu và khái quát ngành/nhóm|Cửa sổ cùng lịch, nhiều mã, tách mã chưa dùng để chọn nếu muốn áp hồ sơ nhóm|
|7|Đề xuất chọn/giữ/loại cấu hình và phạm vi|Bảng đối chiếu cơ sở, lý do, trạng thái mức bằng chứng và ghi chú tiếp nối|

Làm nhóm nhỏ theo thứ tự trên, lưu ngay sau mỗi lượt. Không quét lưới lớn hoặc chạy lại toàn bộ danh mục chỉ để lấy kết quả đã có. Hình thức giao diện để sau phần kiểm chứng và logic.

## 4. Thiết kế phép thử và tiêu chí chọn

Trước mỗi lượt phải ghi: giả thuyết; tham số cơ sở; tập ứng viên hữu hạn và tham số lân cận; khoảng chọn/xác nhận/giữ lại mới; cách vào/thoát; xử lý gap, nến cùng chạm hai mức, lệnh cắt ranh giới và lệnh còn mở. Kiểm nến chuẩn, cùng nguồn/phiên/cơ sở điều chỉnh; chỉ quyết định bằng dữ liệu đã biết tại lúc tín hiệu.

Không chọn bộ thắng sau khi xem mọi đoạn rồi gọi là kiểm ngoài mẫu. Khi kết quả đã bị dùng để chọn, đánh dấu đoạn đó là đã xem; phép kiểm tiếp phải dùng đoạn mới. Thay tiêu chí sau khi xem phải tạo phiên bản thiết kế mới và lưu lý do, không ghi đè quy tắc cũ để hợp thức hoá bộ thắng.

Đối chiếu ít nhất:

- Số tín hiệu, số lệnh hoàn tất, số thiếu dữ liệu/bị loại/còn mở và mẫu của từng giai đoạn.
- Biến động thuận/nghịch chuẩn hoá ATR, kỳ vọng biến động và PF; phân biệt kết quả giá với lợi nhuận tài khoản.
- Sụt giảm chuỗi lệnh đóng; ghi riêng nếu chưa đo sụt giảm trong lệnh.
- Đảo sai/nhiễu, độ trễ, phần nhịp giữ được, cơ hội bỏ lỡ và chốt non. Khoá định nghĩa, cửa sổ so khớp và mẫu số trước khi đo; Noise3 cũ chỉ là một thước đo hẹp.
- Độ ổn định qua giai đoạn/xu hướng/đi ngang/biến động và tham số lân cận, với tiêu chí phân trạng thái dùng thông tin quá khứ.
- Khả năng chạy trên gói Basic, độ bao phủ1m, sai lệch Pine/bộ tính và các giới hạn chưa kiểm.

Ngưỡng cũ30 lệnh mỗi đoạn gần nhất là mức sàng tối thiểu, không tự chứng minh ý nghĩa thống kê. Mẫu thiếu: giữ “chưa đủ dữ liệu”, không hạ ngưỡng sau khi xem để gắn nhãn tối ưu. Ghi bất định/cỡ mẫu khi so sánh; không chọn chỉ theo tổng biến động cao nhất hoặc tỷ lệ thắng.

Hồ sơ nhóm cần nhiều mã và cửa sổ cùng lịch; hồ sơ từng mã cần đúng nguồn/khung/phiên đã đo. Không cộng các cửa sổ chồng nhau thành mẫu độc lập. Nếu chỉ một mã đạt, giữ phạm vi mã đó; chưa có hồ sơ đủ bằng chứng thì giữ cơ sở có ghi rõ, không mượn bộ thắng của mã khác.

## 5. Hồ sơ phải lưu sau mỗi lượt

Khi bắt đầu lượt mới, tạo thư mục riêng, ví dụ `docs/kiem-chung-tv/<run-id>/`; tên gồm ngày và mã lượt. Giữ nguyên thư mục bằng chứng1.4.0.

| Tệp/nội dung | Phải ghi |
|---|---|
|`README.md`|Mục tiêu, trạng thái planned/running/partial/completed, việc đã làm và bước tiếp|
|`manifest.json`|Ngày giờ UTC/VN, commit/hash Pine và công cụ phân tích, nguồn bằng chứng, hash các tệp|
|`experiment.json`|Nhóm/mã, provider:ticker, khung, phiên, múi giờ, loại chart, cơ sở giá, cửa sổ, toàn bộ ứng viên và tiêu chí khoá trước|
|Bằng chứng TV|Số liệu tổng hợp/tooltip hoặc ảnh cần thiết, khoảng nến và số nến thực, quyền/nhãn dữ liệu; không gọi là OHLC thô nếu không có xuất OHLC|
|`results.csv` hoặc JSON|Mọi cấu hình/giai đoạn, thước đo, mẫu số, loại trừ, dữ liệu thiếu và lý do; không chỉ giữ bộ thắng|
|`decision.md`|So với cơ sở, chọn/giữ/loại/chưa đủ mẫu, phạm vi áp dụng, giới hạn và việc kiểm tiếp|

Nếu lấy được sự kiện từng lệnh qua UI, lưu thêm giá/giờ/nguồn và cách đối chiếu; nếu chưa có, ghi rõ thiếu và không tự dựng kết quả như đã quan sát. Lượt gián đoạn hoặc lỗi phải giữ trạng thái partial/failed cùng lý do, không đánh dấu đạt. Không lưu mật khẩu, số dư hoặc dữ liệu tài khoản.

Cập nhật liên kết vào `KET-QUA-TV.md` hoặc báo cáo lượt tương ứng, `NGHIEN-CUU-TV.md`, `NHAT-KY.md` và `TIEP-NOI.md`. Chỉ thay hồ sơ tham số/mặc định sản phẩm sau khi có kết quả, quyết định và bước triển khai được yêu cầu; không thay trong lần ghi kế hoạch này. Các lệnh tái tạo/check phải được ghi để lần sau dùng lại và tiết kiệm usage.

## 6. Những điểm cần kiểm trước khi tăng mức bằng chứng

- Nguồn TV thực tế có thể khác tên niêm yết: cổ phiếu Mỹ đã được cấp BATS/Cboe One. Ghi nhãn Indicative/quyền dữ liệu, không tự chứng nhận feed hợp nhất hoặc realtime đủ quyền.
- Hồ sơ COST đo As traded/TRD; Pine hiện chưa tự nhận biết đổi cơ sở điều chỉnh cổ tức. Phải kiểm và ghi cơ sở giá trước khi so sánh.
- Kiểm cả hồ sơ bật/tắt/ngoài phạm vi và nguồn1m, thiếu nến con, khử lặp alert/rollback. Không lấy kiểm giao diện hoặc kiểm mã thay cho kết quả chiến lược.
- Cập nhật tham số, xây bản Pine mới và phát hành là bước sau nghiên cứu; phải có biên bản native/hash đúng mã cuối. Giữ release cũ bất biến.

**Việc đầu tiên của lần sau:** đọc bằng chứng cũ và chọn một nhóm phép thử nhỏ theo thứ tự ưu tiên; ghi thiết kế/tiêu chí trước khi mở kết quả mới. Chưa làm bước này trong lần ghi kế hoạch.

## 7. Ý tưởng bổ sung 14/12/2026: RSI + CCI + Stochastic + khối lượng

**Trạng thái: CHƯA LÀM.** Ghi để nghiên cứu và thêm một phép thử khi triển khai bản mới; không thay mã Pine, mặc định hoặc bản1.4.0 hiện tại.

Giả thuyết người dùng: ba chỉ số có các khoảng giá trị gợi ý hướng BUY/SELL; phối hợp hoặc cùng thoả điều kiện, kết hợp khối lượng, có thể đưa ra định hướng chuẩn hơn. Đây là câu hỏi cần kiểm bằng số liệu, chưa phải kết luận hiệu quả.

Thiết kế phép thử khi được triển khai:

1. Định nghĩa rõ vùng chỉ số và sự kiện: nằm trong vùng, cắt ngưỡng, thoát vùng, hoặc đổi độ dốc. Phân biệt vùng quá mua/quá bán với xác nhận đảo chiều; không coi cứ vào cực trị là phải bán/mua. Ghi chính xác RSI period; CCI period/nguồn giá; Stochastic period, làm mượt %K/%D, ngưỡng và quy tắc cắt. Chưa chốt bộ số nào ở bước ghi chú này.
2. So sánh cùng nguồn/cửa sổ: cơ sở secPhan không có bộ phối hợp; từng chỉ số riêng; từng cặp; cả ba đồng thời; từng biến thể có/không xác nhận khối lượng. Tách thử cảnh báo bối cảnh khỏi thử làm điều kiện vào bắt buộc để đo ảnh hưởng thực.
3. “Đồng thời” phải ghi cụ thể là cùng một nến nguồn đã đóng. Nếu thử các sự kiện xảy ra trong một khoảng nến gần nhau, coi đó là biến thể riêng, khoá số nến trước khi xem kết quả; không tuỳ ý nới cửa sổ để khớp tín hiệu đẹp.
4. Khối lượng phải cùng nguồn TV và phiên. Thử thước đo tương đối như volume/đường trung bình hoặc biến đổi hoạt động; ghi ngưỡng/chu kỳ trước khi thử. Tách volume giao dịch với tick/hoạt động ở Forex/CFD. Thiếu volume phải có trạng thái riêng, không tự xem là điều kiện đạt hoặc xu hướng yếu.
5. Đo theo loại thị trường → nhóm/ngành → từng mã/nguồn/khung/phiên: chất lượng hướng sau các chân trời đã khoá, đảo sai, số tín hiệu, độ trễ, cơ hội bỏ lỡ, chốt non, MFE/MAE, kỳ vọng ATR và sụt giảm. Lưu mẫu số và mức thay đổi so với cơ sở. Ba chỉ số đều dựa trên giá nên đồng thuận không tự là ba bằng chứng độc lập hay xác suất thắng.
6. Kiểm nhiều trạng thái thị trường và giai đoạn mới chưa xem; kiểm tham số lân cận và giới hạn số biến thể để tránh chọn quá khớp. Bộ lọc chặt có thể bớt nhiễu nhưng trễ hoặc bỏ nhịp; chỉ đề xuất dùng khi có cải thiện đủ bền trong phạm vi rõ ràng. Mẫu thiếu hoặc kết quả xấu phải giữ nguyên và ghi lý do loại.
7. Lưu đầy đủ thiết kế, mã/hash, toàn bộ ngưỡng/chu kỳ/biến thể đã thử, nguồn/cửa sổ, kết quả CSV/JSON, bằng chứng TV và quyết định theo mục5. Không chỉ giữ bộ thắng. Nếu sau này có kết quả phù hợp, mới đề xuất lựa chọn trong Cá nhân hoá; việc bật mặc định cần bằng chứng riêng, chưa quyết định ở ghi chú này.

Đầu ra mong đợi: một báo cáo so sánh **RSI–CCI–Stochastic có/không khối lượng** với cơ sở, kết luận rõ giúp ở nhóm/mã/khung nào, đánh đổi gì, phần nào chưa đủ mẫu và có nên đưa vào bản mới hay không.

## 8. Mở rộng so sánh nhiều bộ chỉ báo — bổ sung14/12/2026

**CHƯA TRIỂN KHAI.** Người dùng đề nghị nghiên cứu thêm nhiều bộ chỉ báo chuẩn, thử nghiệm, so sánh và điều chỉnh tham số phù hợp từng loại thị trường/nhóm/từng mã. Không giới hạn nghiên cứu ở bộ RSI–CCI–Stochastic; không thêm tất cả vào sản phẩm trước khi có bằng chứng.

“Chuẩn” ở đây là công thức, nguồn giá/khối lượng, cách khởi tạo và điều kiện tín hiệu xác định rõ, đối chiếu được với tài liệu chính thức hoặc chỉ báo gốc trên TV. Không đồng nghĩa chính xác tuyệt đối hoặc đảm bảo lợi nhuận. Khi bắt đầu phải xác minh định nghĩa/phiên bản, không chọn chỉ vì tên phổ biến.

Các họ ứng viên để lập danh sách ngắn khi triển khai:

| Vai trò | Ví dụ để nghiên cứu, chưa phải cấu hình được chọn |
|---|---|
|Xu hướng|EMA/SMA, Supertrend, DMI/ADX, Aroon, Ichimoku|
|Động lượng/cực trị|RSI, CCI, Stochastic, MACD, WaveTrend|
|Biến động/co giãn|ATR, Bollinger Bands, Keltner Channels, Squeeze|
|Khối lượng/giá theo khối lượng|Volume tương đối, OBV, MFI, VWAP khi nguồn/phiên phù hợp|
|Cấu trúc/phá vỡ|Đỉnh đáy xác nhận, Donchian, hỗ trợ/kháng cự, phá vỡ và kiểm lại theo quy tắc cụ thể|

Quy trình: chọn giả thuyết theo đặc tính loại/nhóm/mã → lập danh sách ứng viên hữu hạn → thử từng thành phần so với cơ sở → ghép các vai trò bổ sung → bỏ thử từng thành phần để đo đóng góp → kiểm tham số lân cận, nhiều giai đoạn và đoạn mới chưa xem. Tách cảnh báo bối cảnh, điều kiện vào, điều kiện thoát và bộ chọn trạng thái thị trường. Không coi nhiều chỉ báo tương tự cùng đồng thuận là nhiều bằng chứng độc lập.

Mỗi phép thử giữ cùng nguồn TV/phiên/cơ sở giá/cửa sổ và quy tắc vào–thoát đối chứng. Ghi đủ độ chính xác hướng theo định nghĩa đã khoá, nhiễu/đảo sai, độ trễ, bỏ nhịp, phần biến động giữ được, MFE/MAE, kỳ vọng ATR, sụt giảm, cỡ mẫu, độ bền và tải tính Basic. Đối chiếu cả kết quả kém, không chỉ xếp bộ thắng theo một tổng điểm hoặc một cửa sổ đẹp.

Tối ưu theo loại thị trường → ngành/nhóm → mã → nguồn/khung/phiên; chỉ kế thừa bộ nhóm khi nhóm đã có bằng chứng, tham số riêng khi mã đủ mẫu. Không chuyển bộ thắng của một mã sang mọi mã. Lựa chọn bộ và chu kỳ/ngưỡng riêng phải có lý do, phạm vi, mức bằng chứng và kiểm ngoài mẫu; thiếu mẫu giữ cơ sở hoặc ghi chưa kết luận.

Lưu toàn bộ cấu hình/tham số đã thử, công thức/phiên bản/hash, dữ liệu/bằng chứng TV, kết quả và quyết định theo mục5; tạo bảng so sánh các bộ theo từng nhóm/mã, ghi giới hạn và việc tiếp theo. Chọn một số ít ứng viên mỗi lượt để tiết kiệm usage và giảm chọn quá khớp. Chỉ đề xuất đưa vào bản mới sau khi có kết quả; lần bổ sung ghi chú này không thu dữ liệu, chạy thử hoặc đổi mã/mặc định.

## 9. Cảnh báo/thoát sớm đa khung và diễn giải “Giữ, còn khoẻ” — 14/12/2026

**CHƯA LÀM — ghi cho bản sau.** Người dùng yêu cầu nghiên cứu cảnh báo và thoát sớm khi các khung nhỏ cùng giảm mà4h chưa đảo, nhằm hạn chế tiếp tục giữ tín hiệu đang lỗ; dòng “Giữ, còn khoẻ” cần rõ hơn để tránh hiểu nhầm. Lần này chỉ ghi chú, không thay Pine, tham số, cảnh báo hoặc bản phát hành.

Bối cảnh ảnh BTCUSDT/Binance ngày14/12 khoảng11:18VN: chart4h ghi ST tăng45.803,14 và BUY50.577,87 trong khi giá khoảng47.281; các khung1m/5m/15m/45m giảm, tham chiếu4h trên chart nhỏ vẫn tăng. Trên chart4h, ô tham chiếu cuối chuyển sang1D giảm. Đây là mô tả ảnh người dùng, chưa phải kết quả mô phỏng hoặc xác nhận giá khớp.

Nội dung cần nghiên cứu khi triển khai:

1. Khoá định nghĩa “khung nhỏ cùng giảm”: những khung nào, số khung tối thiểu, ST/thước đo nào, số nến xác nhận và thời gian giữ đồng thuận. Chỉ dùng nến từng khung đã đóng, ghi thời điểm của từng ô; không cộng các khung chồng nhau thành các bằng chứng độc lập. Các ngưỡng chưa được chọn trong ghi chú này.
2. Tách ba biến thể để so sánh: chỉ cảnh báo suy yếu/xung đột đa khung; cảnh báo kèm điều kiện thoát sớm; giữ cách thoátST4h làm đối chứng. Phân biệt thoát một trạng thái BUY với mở SELL mới. Kiểm chiều đối xứng cho SELL khi khung nhỏ cùng tăng, nếu sản phẩm cho phép.
3. Đánh giá riêng tín hiệu đang lỗ, đang lời hoặc vừa mất phần biến động thuận; ghi chính xác giá vào, giá nguồn hiện tại và cách xác định lời/lỗ theo biến động giá. Bộ LTF cũ yêu cầu nến xác nhận vẫn còn lời nên không tự giải quyết trường hợp thoát sớm khi đang lỗ; không gọi thay đổi mới là tính năng đã có.
4. Thử tác dụng của động lượng, hoạt động/khối lượng, biến độngATR và mức đi ngược; so sánh với trường hợp nhịp hồi nhỏ rồi4h tiếp tục tăng. Đo mức lỗ tránh được, độ trễ thoát, thoát nhầm/chốt non, cơ hội phục hồi bị bỏ lỡ, số lần vào lại và nhiễu. Không tối ưu chỉ theo mục tiêu hết lệnh lỗ; phải đo đánh đổi mất nhịp thuận.
5. Thử riêng theo loại/nhóm/mã/nguồn/khung/phiên trên TV, nhiều trạng thái và đoạn mới chưa xem. So cùng quy tắc vào/thoát và cơ sở dữ liệu. Không suy từ một ảnh BTC thành bộ mặc định cho mọi mã; không cam kết tránh mọi khoản lỗ.
6. Rà soát diễn giải bảng: tách **hướng ST khung nguồn**, **động lượng/hoạt động**, **biến động giá từ điểm vào**, **xung đột khung nhỏ** và **trạng thái điều kiện thoát**. “Khoẻ” chỉ mô tả tiêu chí động lượng/hoạt động, không xác nhận đang có lời hoặc nên tiếp tục giữ giao dịch thực. Đề xuất câu chữ có điều kiện, ví dụ “ST4h còn tăng; khung nhỏ giảm; tín hiệu đang âm theo giá” khi đủ dữ liệu; đây là ý tưởng, chưa triển khai hoặc chốt nhãn.
7. Khi có kết quả mới đề xuất công tắc/chế độ và mặc định phù hợp; nêu rõ nguồn1m, LTF riêng và bộ lọc mới có tương tác gì. Kiểm cảnh báo không lặp/rollback và không dùng nến tương lai. Không tự tạo alert trên tài khoản ở bước ghi chú.

Lưu thiết kế, toàn bộ biến thể/ngưỡng, số liệu TV, mã/hash, kết quả tốt/xấu, cỡ mẫu/loại trừ và quyết định theo mục5. Đầu ra là báo cáo so với cơ sở và đề xuất diễn giải bảng, chỉ đưa vào bản mới sau khi có bằng chứng và yêu cầu triển khai.

### Bổ sung yêu cầu lựa chọn thoát khi đang lỗ — 14/12/2026

**CHƯA LÀM, dành cho bản sau.** Người dùng chốt thêm: bổ sung một lựa chọn cho phép thoát sớm cả khi tín hiệu/lệnh đang lỗ nếu các khung nhỏ cùng giảm, không phải chờ ST4h đảo; phải thử nghiệm theo từng nhóm và từng mã để tránh thoát nhầm, bỏ lỡ nhịp hồi.

Phạm vi đề xuất: công tắc/chế độ riêng, phân biệt rõ với Lọc vào theo khung tham chiếu và bộ thoátLTF cũ chỉ xét khi còn lời. Khi triển khai nghiên cứu, so sánh bật/tắt với cách thoát cơ sở; khoá danh sách khung nhỏ, số khung đồng thuận, số nến xác nhận, điều kiện dữ liệu thiếu, điều kiện huỷ cảnh báo và xử lý vào lại trước khi đo. Chưa chọn ngưỡng hoặc trạng thái mặc định cho lựa chọn mới.

Kiểm riêng trường hợp đang lỗ và đang lời; đo mức đi ngược/lỗ giảm được, thoát nhầm, nhịp hồi bị bỏ lỡ, chất lượng vào lại, nhiễu và độ trễ trên cùng nguồn TV/khung/phiên/cửa sổ. Phân tích theo loại thị trường → nhóm → từng mã, nhiều trạng thái và đoạn mới chưa xem; giữ cả cấu hình không đạt. Với SELL có thể nghiên cứu điều kiện đối xứng khi khung nhỏ cùng tăng nếu sản phẩm cho phép. Lưu đầy đủ thiết kế, tham số, kết quả, giới hạn và quyết định theo mục5. Không tự bỏ yêu cầu còn lời của LTF cũ hoặc thay logic/mặc định hiện tại trong lần ghi chú này.

## 10. Bố cục Xu hướng và Tham chiếu — ghi14/12/2026, CHƯA LÀM

Người dùng chốt chỉ ghi chú, thực hiện sau:

- Chuyển ô khung tham chiếu (ví dụ4hR) khỏi hàng Xu hướng xuống dòng Tham chiếu. Chia riêng ô khung/mũi tên và ô chế độ Chỉ xem/Lọc; thể hiện màu tăng/giảm theo hướng nến đã đóng, thiếu dữ liệu dùng trạng thái trung tính.
- Cho phép thêm/chọn các khung khác trong hàng Xu hướng, gồm ví dụ1h/2h/3h/4h. Chưa chốt số ô, danh sách mặc định hoặc cách bật/tắt; nghiên cứu bố cục dễ đọc, giới hạn tính toán và việc tránh trùng khung khi thực hiện.
- Khung tham chiếu có thể thay đổi theo nhóm/khung nguồn hoặc lựa chọn tay; không ghi cứng4h. Phân biệt thêm ô để xem với đổi nguồn quyết định và bật lọc điểm vào. Chỉ thay bố cục không tự đổi logic vào/thoát.

Đã hoàn lại mã bố cục từng sửa thử theo chỉ dẫn “Chưa làm, bổ sung ghi chú làm sau”; mã Pine và bài kiểm trở về bản trước. Chỉ lưu yêu cầu, chưa đưa vào chỉ báo, chưa kiểm native hoặc phát hành bố cục mới. Khi thực hiện sau phải cập nhật hướng dẫn/tooltip cho khớp bố cục và kiểm trên TV.

### Chốt lựa chọn từng khung — bổ sung14/12/2026, CHƯA LÀM

Người dùng xác định thêm: cho phép **chọn khung và bật/tắt riêng từng khung** trong hàng Xu hướng. **Mặc định giữ bốn khung1m,5m,15m,45m**. Khung tham chiếu hiển thị riêng ở dòng bên dưới, không chiếm một ô của hàng Xu hướng. Yêu cầu này thay phần chưa chốt danh sách mặc định ở mục10; số ô tối đa/cách trình bày các khung bổ sung vẫn cần xác định khi triển khai. Chỉ ghi chú cho bản sau, chưa đổi Pine, input, mặc định hiện tại, bảng hoặc bản phát hành.

### Thứ tự khung và màu hướng — bổ sung14/12/2026, CHƯA LÀM

Người dùng yêu cầu cho bản sau:

- Các khung được chọn/bật trong hàng Xu hướng phải tự xếp **từ thời lượng nhỏ đến lớn**, không theo thứ tự nhập hoặc so sánh chuỗi tên khung.
- Khung đang xem có **nền khác** để nhận biết vị trí; nền đánh dấu khung và màu mũi tên là hai thông tin riêng.
- Mũi tên **tăng xanh, giảm đỏ**, áp dụng cả các ô Xu hướng và **ô Tham chiếu riêng bên dưới**. Nếu Tham chiếu trùng khung đang xem thì cũng cần nhận biết nền khung đang xem; trường hợp bật lọc với khung không hợp lệ vẫn phải báo rõ theo quy tắc lọc.
- Thiếu dữ liệu dùng ký hiệu/màu trung tính, không giả định tăng/giảm. Khi triển khai cần kiểm nhiều lựa chọn khung, thứ tự phút/giờ/ngày, trạng thái bật/tắt và khả năng đọc khi màu nền đánh dấu kết hợp màu hướng.

Giữ mặc định1m/5m/15m/45m và lựa chọn bật/tắt từng khung đã chốt ở trên. Chỉ cập nhật ghi chú, chưa sửa Pine, màu/bố cục đang dùng hoặc phát hành mới.

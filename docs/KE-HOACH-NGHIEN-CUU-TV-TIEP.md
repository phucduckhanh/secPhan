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

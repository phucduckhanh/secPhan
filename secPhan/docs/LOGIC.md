# Đặc tả logic secPhan

Phiên bản: v2.1.2 (18/12/2026). 2.1.2 [hiển thị]: ô hàng Xu hướng tự co theo cỡ chữ khi «Độ rộng các bảng» = 0 (Nhỏ 0,75×, Vừa 1×, Lớn 1,4× của 5,5%); dòng EMA50/200 (Đầy đủ tiêu chí) thêm ADX14 khung xem làm bối cảnh, không chặn tín hiệu; đo TV đợt 10 (docs/KET-QUA-TV-DOT10.md) xác nhận 2 ô Supertrend theo loại thoát theo khung xem tốt hơn quy tắc đợt 7. 2.1.1 [hiển thị]: tooltip Cá nhân hoá nêu 2 ô theo loại; tài liệu cập nhật. 2.1.0: khi bật Cá nhân hoá, Supertrend theo loại × khung đo TV đợt 9 (docs/KET-QUA-TV-DOT9.md, chọn ở nửa đầu, kiểm ở nửa sau): Mỹ + Chỉ số 4h 20/5, Crypto 45m 10/2,5; hồ sơ theo mã ưu tiên trước; ô có Supertrend theo loại thoát theo khung xem như hồ sơ riêng; mọi ô khác giữ 10/3. 2.0.0: đánh số theo SemVer (tag vX.Y.Z); «Thoát theo khung nhỏ» mặc định Theo mã → loại (đợt 7, docs/KET-QUA-TV-DOT7.md: 56 cặp mã × khung đo đủ mẫu dùng kết quả riêng, còn lại theo loại × khung; dòng Tín hiệu ghi theo mã/theo loại kèm số đo); Supertrend ghi đủ tên; ô khung Tham chiếu hiện lại (lỗi 1.10.0); «nhóm» đổi thành «loại» (5 loại như 3.5.0); hướng dẫn đầy đủ docs/HUONG-DAN.md phát hành kèm PDF. 1.10.0: 27 mô hình phổ biến (11 mô hình giá, 5 harmonic, 11 mô hình nến), mặc định tắt; «Mô hình hiện» mặc định Theo nhóm (khuyến nghị) = bộ mô hình vượt nền đo trên TradingView đợt 5 (docs/KET-QUA-TV-DOT5.md), hoặc Tất cả / Chỉ mô hình giá / Chỉ mô hình nến; mỗi mô hình chấm 2 cách trên chart đang xem (hướng sau N nến; mục tiêu/huỷ trong 3N nến, R), dòng «Mô hình» ghi % đúng và TB R; không đổi BUY/SELL/SL/TP. 1.9.0: mô hình giá tham khảo (cờ/cờ đuôi nheo; harmonic Bướm, Cua theo X-A-B-C-D Fibonacci), mặc định tắt; tỉ lệ đúng đo trên chart (giá sau N nến đi đúng chiều), dòng «Mô hình» trong bảng; không đổi BUY/SELL/SL/TP. 1.8.0: «Thoát theo khung nhỏ» mặc định Theo nhóm (Ngoại tệ/CFD/khác và Crypto: nhỏ hơn 1 bậc; Vàng/bạc, Mỹ + Chỉ số, CP VN và mã có hồ sơ riêng TV: khung xem); Trạng thái thêm «đang âm x%», «khung nhỏ ngược (…)». 1.7.1: bảng hướng dẫn nền trong như bảng thông tin. 1.7.0: hàng Xu hướng chọn/bật 5 ô khung (mặc định 1m/5m/15m/45m bật, ô 5 = 1h tắt), tự xếp nhỏ→lớn, bỏ trùng, ô tắt không nạp dữ liệu; khung tham chiếu ở dòng Tham chiếu riêng (ô khung + mũi tên màu, ô Chỉ xem/Lọc); lựa chọn «Khung nhỏ cùng đảo ngược lệnh» (Tắt / Chỉ cảnh báo / Thoát sớm cả khi lỗ: ≥ 2 ô bật nhỏ hơn khung tín hiệu, có dữ liệu, tất cả ngược chiều lệnh, xét ở nến đã đóng); «SL / TP tạm theo giá trong nến» nét đứt (tắt mặc định, chỉ nến đang chạy); nến con LTF/1m nạp 5000 chỉ khi bật Hiện lịch sử, tắt thì 2000. 1.6.1: vùng SL/TP hiện tại dừng ở giữa nến cuối (điểm cuối = giờ mở nến hiện tại), không vẽ dài thêm 1 nến. 1.6.0: áp dụng nghiên cứu TV đợt 3 (docs/KET-QUA-TV-DOT3.md): dòng «Giờ biến động» trong bảng theo nhóm mã (giờ VN đỉnh và mức giờ hiện tại so trung bình ngày; VN/CFD chưa đo); tooltip ★ ghi là số xác nhận, không phải xác suất; «Điểm RSI / WaveTrend tham khảo» thành Tự động/Bật/Tắt, Tự động tắt cho Cổ phiếu VN. Không đổi điều kiện BUY/SELL/SL/TP. 1.5.1: vùng SL/TP dừng ở nến hiện tại; mũi tên SL/TP dừng cách nến cuối 1 nến. 1.5.0: ô tích 1m riêng cho BUY, SELL, thoát (vào 1m chỉ khi cùng chiều ST khung xem); thoát «Tự động: nhỏ hơn 1 bậc» (1m→5m→15m→45m→1h→4h→1D); ★ 1–5 theo số xác nhận (động lượng, khối lượng ≥ MA20, giá cùng phía EMA50/200, khung tham chiếu), chưa kiểm chứng tỉ lệ đúng; ô Xu hướng khung nhỏ nạp 600 nến, LTF tắt không nạp 5000 nến. 1.4.1: vùng SL/TP vẽ từ đúng nến tín hiệu (giờ mở nến), SL/TP kèm % so với giá vào, tooltip bản quyền; không đổi điều kiện BUY/SELL/SL/TP.

Chỉ báo TradingView Pine v6 độc lập. Thông tin giá tín hiệu và biến động giá, không xác nhận khớp lệnh hoặc tính lợi nhuận tài khoản. Bản 1.2.1 được giữ tại tag `secPhan-1.2.1` (docs/LOGIC.md).

## 1. Nhóm mã và mặc định

| Nhóm tham khảo 3.5.0 | Ví dụ | Tham chiếu khi khung xem ≤1h | Chiều theo sản phẩm |
|---|---|---|---|
| Vàng/bạc | XAUUSD, XAGUSD, COMEX GC/SI | 3h | Hai chiều |
| Crypto | BTCUSDT, ETHUSD | 4h | Hai chiều |
| Cổ phiếu Mỹ + Chỉ số | NASDAQ:AAPL, SPX | 1D | Cổ phiếu cơ sở BUY/THOÁT; chỉ số hai chiều |
| Cổ phiếu VN | HOSE:FPT, VNINDEX | 1D | Cổ phiếu cơ sở BUY/THOÁT; chỉ số/phái sinh hai chiều |
| Ngoại tệ/CFD/khác | OANDA:EURUSD | 3h | Hai chiều |

Bộ chỉ báo cơ sở dùng chung; từ 1.4.0 có **Cá nhân hoá (khảo sát TV), mặc định bật** để chọn Supertrend riêng cho bốn ngữ cảnh đã đo bên dưới. Chưa có tham số ngành được kiểm chứng để áp cho toàn ngành. Input chỉnh tay giữ khi đổi mã, không tự lưu theo từng ticker. Năm nhóm còn quyết định nhận diện/tham chiếu/diễn giải dữ liệu và T+2; chiều tự động theo sản phẩm, cổ phiếu/quỹ cơ sở mặc định BUY/THOÁT.

| Nguồn và mã chính xác | Khung | ST ATR / hệ số khảo sát |
|---|---|---|
| OANDA:XAUUSD | 45m | 14 / 2 |
| OANDA:XAGUSD | 45m | 7 / 3 |
| BINANCE:ETHUSDT | 45m | 14 / 2 |
| BATS:COST | 1D | 14 / 2 |

Chỉ chọn hồ sơ trên biểu đồ chuẩn, phiên `regular`, đúng chiều đã đo (cổ phiếu BUY/THOÁT; các mã khác hai chiều), lọc tham chiếu và thoát LTF riêng đều tắt. Ngoài phạm vi hoặc tắt Cá nhân hoá dùng ST chỉnh tay, mặc định 10/3. Mỗi ngữ cảnh request chọn theo khung của chính nó; bộ 45m không áp cho nguồn tín hiệu 1m. Bảng/tooltip ghi tham số đang chạy và trạng thái khảo sát/cơ sở/tay. Đổi tham số phải tạo lại alert.

Bằng chứng: [kết quả TV](KET-QUA-TV.md), [hồ sơ và tiêu chí máy đọc](../cau-hinh/ho-so-tham-so-tv.json). Bốn hồ sơ qua sàng lọc ba đoạn đã xem; tiêu chí được xây sau khảo sát. Chưa đủ 30 lệnh mỗi đoạn gần nhất, chưa có giai đoạn mới chưa xem. Lịch sử tính lại với hồ sơ là mô phỏng lại trên tập đã xem; không phải kết quả ngoài mẫu. Phép thử ST thoát ở mở nến sau và không mô phỏng toàn bộ TP động/thoát 1m của sản phẩm, nên không chứng minh hiệu quả toàn bộ secPhan. RSI, WaveTrend, EMA và TP chưa được tối ưu riêng bởi khảo sát ST này.

Nhận tài sản gốc trước loại sản phẩm: XAUUSD vẫn là vàng dù metadata là forex. Mã cổ phiếu SOL không phải crypto. Cho phép sửa nhóm, chiều và khung tham chiếu bằng tay vì metadata của các nhà cung cấp khác nhau. Khung xem >1h dùng 1D; khung từ 1D dùng 1W. Đây là mặc định tham khảo, chưa phải tham số tối ưu được kiểm chứng. Supertrend chung 10/3 giữ làm mốc đối chiếu; không nhập ma trận tối ưu của robot cũ.

## 2. Tín hiệu và đa khung

Khi công tắc1m tắt (mặc định), BUY/SELL khi Supertrend khung chính đảo hướng **ở nến đã đóng**, có đủ ATR14 và BB20. Giá vào là close của nến tín hiệu. Mỗi lúc một trạng thái; cho phép thoát rồi vào chiều ngược tại cùng đóng nến nếu sản phẩm/chiều cho phép. Không thêm điều kiện bắt buộc chờ hồi hoặc nến đẹp gây bỏ nhịp. ★ là động lượng cùng chiều; RSI/WaveTrend chỉ là điểm tham khảo.

Bảng cố định năm ô **1m, 5m, 15m, 45m, khung tham chiếu theo mã**; ↑/↓ theo Supertrend gần nhất đã đóng, nền cùng màu mờ. Nền xanh dương đánh dấu khung đang xem, R là tham chiếu. Tên kiểu TradingView: 1m, 45m, 3h, 4h, 1D, 1W. Pine không đọc màu nến tuỳ chỉnh; chọn màu tăng/giảm trong cài đặt cho trùng chart.

Khung trên dùng giá trị `[1]` với lookahead_on; khung bằng dùng nến đã xác nhận; khung nhỏ đọc mảng nến con theo thời gian đóng, bỏ nến chưa đóng, giữ hướng gần nhất của nến cha trước khi nến cha mới chưa có nến con đóng. Bên trái dòng bảng ghi **Xu hướng**, bên phải chia năm ô theo thời gian; khung đang xem dùng nền xanh dương khác các ô còn lại, mũi tên vẫn xanh/đỏ theo hướng. Mặc định thứ tự1m→5m→15m→45m→tham chiếu; khung tham chiếu chọn tay ngắn hơn được xếp theo thời lượng. Năm ô mặc định **chỉ để xem**. Bật “Lọc vào theo khung tham chiếu” mới chặn tín hiệu khác hướng; khung tham chiếu phải lớn hơn khung chính. Không có dữ liệu thì hiện —, không giả lập hướng.

### Nguồn tín hiệu1m — công tắc riêng, mặc định tắt

Theo lựa chọn mới của người dùng, bật “Dùng nến1m quyết định BUY/SELL/thoát” sẽ chuyển **cả vào mới, thoát và đảo chiều** sang Supertrend nến1m đã đóng. ATR, TP, EMA, RSI/WaveTrend và động lượng/volume dùng cùng nguồn1m; năm ô hướng vẫn mô tả các khung được ghi trên từng ô. Bộ thoát LTF riêng không được dùng đồng thời. SL chính lúc này là ST1m, không còn ST của nến lớn.

Khi xem5m/15m/45m, bộ tính thuần chạy trong ngữ cảnh1m qua security_lower_tf; đọc các nến con đóng theo thời gian, ghi đủ các sự kiện, kể cả nhiều vào/thoát trong một nến lớn. Không đợi nến cha đóng. Giá và giờ lấy từ1m; nhãn trên chart lớn quy về vị trí nến cha, tooltip giữ giờ thật. Thiếu1m thì báo thiếu và không âm thầm tạo tín hiệu bằng nến cha. Trên chart1m dùng trực tiếp bộ tính của chart. Dùng alert() theo ID từng sự kiện, không chỉ giữ ID cuối, để không gửi lại nhiều sự kiện cũ mỗi lần nến cha cập nhật. Tham chiếu tự động tính theo nguồn tín hiệu; khi bật1m không đổi chỉ vì chuyển khung hiển thị.

Đây là lựa chọn kỹ thuật, chưa phải kết luận1m giữ nhịp/tối đa lợi nhuận tốt hơn. Cần kiểm Pine realtime và dữ liệu từng nhóm.

## 3. SL và thoát

SL là Supertrend, dời thuận chiều trong một xu hướng. Chạm trong nến là cảnh báo; thoát chính khi Supertrend khung xem xác nhận đảo tại đóng nến. Giá ST đã đóng hiện riêng ở trục phải; đường ST đang hình thành vẫn có thể thay đổi. Đây không phải stop order tại broker.

LTF mặc định «Theo nhóm» (1.8.0, đo TV đợt 4): Ngoại tệ/CFD/khác và Crypto dùng khung nhỏ hơn 1 bậc, nhóm khác tắt. Khi chọn 1/2/3/5/15 nhỏ hơn khung xem: chỉ duyệt nến con đã đóng sau giờ vào. Nến con thứ nhất đảo và còn lời → chờ; nến kế vẫn ngược và **vẫn còn lời** → thoát, trừ khi hoãn vì động lượng + hoạt động còn khoẻ. Quay lại/không còn lời huỷ chờ. Hoãn dùng trạng thái nến cha trước, không dùng tương lai của nến cha đang chạy. Sau thoát dừng đọc cực trị của các nến con tiếp theo. Thiếu mảng nến con quay về ST khung chính và báo trên bảng. Đây là chế độ thử nghiệm, không tự chọn khung nhỏ theo ma trận chưa kiểm chứng.

## 4. TP và dấu mốc

Mỗi nến đóng tính ứng viên từ pivot 5/5 đã xác nhận (12 gần nhất), Bollinger20/2, đỉnh/đáy52 nến, Fibonacci1.272/1.618. Hội tụ phải thuộc **hai họ công cụ khác nhau**, cách nhau ≤0.5ATR. Hai mức Fibonacci hoặc hai pivot cùng họ không tự thành hai xác nhận. Không có hội tụ: mức đơn cách ít nhất1ATR; hết ứng viên: 3ATR từ mốc thuận nhất/close. Làm tròn bước giá.

Chỉ nhận mục tiêu mới dời **thuận chiều** và phía trước giá thuận nhất. Ghi nhận chạm mục tiêu đang có hiệu lực **trước khi dời**. TP gốc cố định cho cả lệnh; `reached`, thời điểm chạm và phần cao nhất đạt k/5 không lùi khi TP động thay đổi. Cực trị nến vào trước giờ vào không được tính thành thành tích. Mục tiêu động và TP gốc đã chạm là hai thông tin riêng.

“Tiếp cận TP” trong khoảng mặc định0.1ATR chỉ là thông tin, không tính chạm. Chạm TP không tự thoát. Nếu động lượng + hoạt động còn khoẻ hiển thị giữ; yếu đi hiển thị cân nhắc chốt. Thiếu volume ghi rõ thiếu, không tự coi là suy yếu. Chưa đặt tỷ lệ chốt một phần tự động.

## 5. Hiển thị và cảnh báo

BUY xanh dương, SELL hồng đậm, SL cam, TP tím chàm; nhãn THOÁT xám xanh trung tính. Supertrend tăng xanh/giảm đỏ theo màu nến đã chọn. Trục phải: **Giá BUY/SELL/SL/TP mặc định tắt**, có công tắc; **Giá Supertrend mặc định bật**, công tắc riêng. Bật thì hiện các mức ở giá thật. Giá ST dùng một plot đổi màu, chỉ hiện giá hướng hiện tại, không giữ nhãn cuối của hướng trước. Bảng/nhãn ST ghi theo độ lẻ của trục, không làm tròn sang bước giao dịch (ví dụ ST49879 không ghi thành49900 khi bước giá50). ST là mức kỹ thuật liên tục, không phải xác nhận giá đặt lệnh hợp lệ. Đường xác định hướng tăng/giảm chính là Supertrend; khi SL trùng ST, hai giá trị có cùng mức nhưng khác tên/màu nếu cùng bật. Nhãn khuyến nghị: xem mục7 về bố cục5 nến, giãn dọc và góc vuông. Nhãn quanh nến có đường đứng chấm + mũi tên ngang; dời khi 20 nến tiếp chạm. Vùng SL/TP vẽ bậc thang theo các mức có hiệu lực sau đóng nến; TP chia5 dải mờ dần. Mặc định chỉ lệnh hiện tại, bật Hiện lịch sử để xem lệnh đã qua; nút này không đổi tín hiệu hoặc sự kiện.

Có **Bảng hướng dẫn** mặc định tắt trong Hiển thị; nằm cuối các lựa chọn hiện/ẩn; **Độ rộng các bảng (%, 0 = tự động)** và **Cỡ chữ các bảng** dùng chung cho bảng thông tin/hướng dẫn, chữ mặc định cùng cỡ; độ rộng0 tự vừa nội dung, tránh cắt chữ, hoặc chọn% khi cần cố định; chọn trang Tổng quan hoặc Nhóm mã và tham số. Bảng hướng dẫn đặt giữa bên đối diện bảng trạng thái để tránh tiêu đề/legend của chart. Nội dung tóm tắt công cụ, vai trò, chế độ1m, những khác biệt theo nhóm, phần dùng chung/chưa có tối ưu từng mã và các giới hạn sử dụng.

Từ 2.0.0 (cập nhật 17/12 chiều) không còn dòng Nguồn: `prefix:ticker` đang mở (kèm ghi chú feed nếu đã xác minh) nằm trong tooltip tiêu đề và dòng Loại. Giờ sàn, Lịch phiên ghi theo giờ VN; hàng Xu hướng 7 ô rộng đều (mặc định 1m/5m/15m/45m/4h/1D, 1W tắt). Không tự đổi nguồn chart. Bản quyền là bảng riêng, mặc định trên phải, đổi vị trí/ẩn được: **secPhan ver 1.4.0**, màu tím trần; tooltip có ©2026 @phucduckhanh, Email phucduckhanh@gmail.com, Telegram te.me/phucduckhanh. Không dựng logo PNG bằng pixel.

Nhãn, lịch sử và alert dùng chung sự kiện BUY/SELL/THOÁT/CHẠM TP. `alert()` khử lặp bằng tập ID lệnh + loại sự kiện + thời điểm/mức TP; varip chỉ phục vụ khử lặp, không quyết định giao dịch. Chọn “Any alert() function call” để nhận giá/giờ chính xác; alertcondition thông thường không chứa giá thoát LTF chính xác. Chưa tự tạo alert cho tài khoản người dùng.

## 6. VN T+2 và giới hạn

Chỉ ước tính T0/T1/T+2 theo ngày **có dữ liệu của mã**, không phải lịch thanh toán pháp lý/quyền bán tại CTCK. Hàng chờ theo dõi độc lập với tín hiệu, không bị xoá khi đảo hướng hoặc tắt dòng hiển thị. Khung >1D không ước tính. Không khẳng định tự bán được vào13h.

Chỉ tính2500 nến khung chính, tối đa5000 nến nhỏ mỗi yêu cầu; lưu tối đa12 lệnh lịch sử và150 nến vùng chi tiết mặc định. Lịch sử sâu có thể thiếu nến con. Biểu đồ chuẩn thời gian/OHLC là mốc kiểm tra; Renko/Heikin Ashi có giá tổng hợp. Pine không biết kích thước pixel vùng nến: chỉnh “Tỉ lệ vùng biểu đồ (rộng/cao)” để năm ô vuông theo cửa sổ thực tế.

Kiểm tra Python gồm biểu thức thuần/điều kiện nguồn và công thức nghiên cứu. Không thay cho biên dịch Pine, rollback thời gian thực, kiểm thử alert hoặc quan sát bố cục trên TradingView. Các kết quả nghiên cứu cũ chưa được chạy lại toàn bộ sau sửa RMA/Supertrend; không dùng để tuyên bố tối ưu hay độ chính xác mới.

## 7. Cập nhật hiển thị1.3.1

Nhãn kế hoạch cùng cột cách nến cuối5 nến mặc định; gần nhau mới giãn dọc và nối góc vuông về đúng mức, không chéo. Bảng thông tin mặc định dưới trái để không che nhãn bên phải, có lựa chọn vị trí. EMA50/200 nét2, màu đậm khác nhau; cùng series cho đường và trục giá. Có công tắc giá EMA riêng; tắt EMA ẩn cả đường và giá.

[Lịch phiên và nguồn](PHIEN-GIAO-DICH.md) nhận diện feed/sản phẩm độc lập nhóm chọn tay. Giờ theo `timenow` và múi giờ IANA; lịch chuẩn tuần, không phải xác nhận sàn mở, lịch lễ/đóng sớm hoặc quyền đặt lệnh. Mã chưa xác minh báo rõ. VN tiếp tục dữ liệu ngày, chưa lấy intraday mới.

Phần này mô tả bản 1.3.1. Từ 1.4.0, lựa chọn Cá nhân hoá thực sự thay bộ ST khi khớp hồ sơ ở mục 1; chưa đưa thuật toán hồi RSI/WT hoặc MA co vào làm cửa vào bắt buộc.

## 8. Bảng và vùng hỗ trợ/kháng cự 1.4.0

Nền bảng thông tin trong 90% mặc định, có lựa chọn 0–100%. Tooltip cột trái giải thích ý nghĩa/công thức; cột phải đối chiếu giá trị nguồn đã đóng, ngưỡng và kịch bản có điều kiện. Chế độ đầy đủ bổ sung EMA, động lượng, khoảng còn lại và kịch bản. Kịch bản không phải xác suất thắng. Mặc định bảng dưới phải; có vị trí, độ rộng, độ cao dòng và cỡ chữ. Bốn trang hướng dẫn: Tổng quan, Công thức và tiêu chí, Nhóm mã và tham số, Quy tắc sử dụng. Hướng dẫn mặc định tắt, cuối các công tắc hiện/ẩn; kích thước dùng chung hoặc chỉnh riêng.

Vùng hỗ trợ/kháng cự mặc định tắt, chỉ hiển thị. Ngắn hạn dùng khung chart; trung hạn dùng tham chiếu lớn hơn; dài hạn thêm bậc ngày/tuần/tháng. Pivot 5/5 chỉ được đưa vào sau xác nhận, giữ tối đa 40 mức và chọn hỗ trợ gần nhất dưới giá/kháng cự gần nhất trên giá. Dải màu xanh dương/vàng cam rất mờ, độ rộng dựa 0,2 ATR và giới hạn theo khoảng cách hai mức. Khung trên chỉ đọc nến trước đã đóng. Vùng hiện tại bắt đầu từ mốc nến nguồn đã đóng đang được dùng; không vẽ lùi về thời điểm pivot để gợi cảm giác đã biết trước. Tắt vùng không yêu cầu thêm dữ liệu khung trên cho vùng.

Pine không ép được nến cuối ở giữa màn hình hoặc cho nhãn/MA vượt table trong cùng script; cần bố cục chart và độ trong bảng. [Tài liệu TradingView](https://www.tradingview.com/pine-script-docs/visuals/tables/) là căn cứ phạm vi hiển thị; [loại biểu đồ](https://www.tradingview.com/pine-script-docs/concepts/chart-information/) là căn cứ giới hạn hồ sơ trên biểu đồ chuẩn.

## 9. Ưu tiên cài đặt và hiệu năng

Thứ tự cài đặt: Tín hiệu và cấu hình → Thoát và mục tiêu → Tham số cơ sở → Hiển thị. Cá nhân hoá đứng đầu, các lựa chọn tác động tín hiệu ở trước; hướng dẫn ở cuối công tắc hiện/ẩn. Các lựa chọn chưa có kết quả so sánh không được coi thứ tự hiển thị là thứ hạng lợi nhuận. Mặc định khảo sát chỉ có nghĩa tốt hơn mốc trong phạm vi tiêu chí/tập đã xem.

Tiêu đề bảng chia hai vùng: secPhan version đậm bên trái, tên mã/khung căn phải; nhãn cột trái đậm và màu chữ chính. Mỗi ngữ cảnh chỉ tính một Supertrend theo hồ sơ đủ điều kiện. Tìm TP theo thứ tự giá có thể dừng ngay khi có cặp hội tụ đầu tiên; cặp cách nhau quá0,5ATR thì bỏ phần sau vì giá đã sắp tăng/giảm. Không đổi tiêu chí hội tụ hoặc TP chỉ dời thuận.

Hồ sơ cổ phiếu được đo ở As traded, không điều chỉnh cổ tức. Pine hiện chưa tự phát hiện thay đổi cơ sở giá này; cần giữ TRD trên chart hoặc tắt Cá nhân hoá khi dùng cơ sở khác. Đây là điểm cần hoàn thiện tiếp, chưa được coi đã chặn tự động.

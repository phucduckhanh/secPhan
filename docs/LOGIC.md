# Đặc tả logic secPhan

Phiên bản: v1.4.0 (13/12/2026).

Chỉ báo TradingView Pine v6 độc lập. Thông tin giá tín hiệu và biến động giá, không xác nhận khớp lệnh hoặc tính lợi nhuận tài khoản. Bản 1.2.1 được giữ tại [luu-tru/LOGIC-v1.2.1.md](luu-tru/LOGIC-v1.2.1.md).

## 1. Nhóm mã và mặc định

| Nhóm tham khảo 3.5.0 | Ví dụ | Tham chiếu khi khung xem ≤1h | Chiều theo sản phẩm |
|---|---|---|---|
| Vàng/bạc | XAUUSD, XAGUSD, COMEX GC/SI | 3h | Hai chiều |
| Crypto | BTCUSDT, ETHUSD | 4h | Hai chiều |
| Cổ phiếu Mỹ + Chỉ số | NASDAQ:AAPL, SPX | 1D | Cổ phiếu cơ sở BUY/THOÁT; chỉ số hai chiều |
| Cổ phiếu VN | HOSE:FPT, VNINDEX | 1D | Cổ phiếu cơ sở BUY/THOÁT; chỉ số/phái sinh hai chiều |
| Ngoại tệ/CFD/khác | OANDA:EURUSD | 3h | Hai chiều |

Bộ chỉ báo/tham số cơ sở hiện dùng chung, chưa tự chọn theo ngành, vốn hoá, thanh khoản hoặc từng cổ phiếu. Input chỉnh tay thuộc bản chỉ báo trên chart và giữ khi đổi mã, không tự lưu theo từng ticker. Khác theo nhóm hiện ở nhận diện/tham chiếu/diễn giải dữ liệu và T+2; chiều tự động theo loại sản phẩm, mọi cổ phiếu/quỹ cơ sở mặc định BUY/THOÁT dù thuộc nhóm khác.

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

LTF mặc định tắt. Khi chọn 1/2/3/5/15 nhỏ hơn khung xem: chỉ duyệt nến con đã đóng sau giờ vào. Nến con thứ nhất đảo và còn lời → chờ; nến kế vẫn ngược và **vẫn còn lời** → thoát, trừ khi hoãn vì động lượng + hoạt động còn khoẻ. Quay lại/không còn lời huỷ chờ. Hoãn dùng trạng thái nến cha trước, không dùng tương lai của nến cha đang chạy. Sau thoát dừng đọc cực trị của các nến con tiếp theo. Thiếu mảng nến con quay về ST khung chính và báo trên bảng. Đây là chế độ thử nghiệm, không tự chọn khung nhỏ theo ma trận chưa kiểm chứng.

## 4. TP và dấu mốc

Mỗi nến đóng tính ứng viên từ pivot 5/5 đã xác nhận (12 gần nhất), Bollinger20/2, đỉnh/đáy52 nến, Fibonacci1.272/1.618. Hội tụ phải thuộc **hai họ công cụ khác nhau**, cách nhau ≤0.5ATR. Hai mức Fibonacci hoặc hai pivot cùng họ không tự thành hai xác nhận. Không có hội tụ: mức đơn cách ít nhất1ATR; hết ứng viên: 3ATR từ mốc thuận nhất/close. Làm tròn bước giá.

Chỉ nhận mục tiêu mới dời **thuận chiều** và phía trước giá thuận nhất. Ghi nhận chạm mục tiêu đang có hiệu lực **trước khi dời**. TP gốc cố định cho cả lệnh; `reached`, thời điểm chạm và phần cao nhất đạt k/5 không lùi khi TP động thay đổi. Cực trị nến vào trước giờ vào không được tính thành thành tích. Mục tiêu động và TP gốc đã chạm là hai thông tin riêng.

“Tiếp cận TP” trong khoảng mặc định0.1ATR chỉ là thông tin, không tính chạm. Chạm TP không tự thoát. Nếu động lượng + hoạt động còn khoẻ hiển thị giữ; yếu đi hiển thị cân nhắc chốt. Thiếu volume ghi rõ thiếu, không tự coi là suy yếu. Chưa đặt tỷ lệ chốt một phần tự động.

## 5. Hiển thị và cảnh báo

BUY xanh dương, SELL hồng đậm, SL cam, TP tím chàm; nhãn THOÁT xám xanh trung tính. Supertrend tăng xanh/giảm đỏ theo màu nến đã chọn. Trục phải: **Giá BUY/SELL/SL/TP mặc định tắt**, có công tắc; **Giá Supertrend mặc định bật**, công tắc riêng. Bật thì hiện các mức ở giá thật. Giá ST dùng một plot đổi màu, chỉ hiện giá hướng hiện tại, không giữ nhãn cuối của hướng trước. Bảng/nhãn ST ghi theo độ lẻ của trục, không làm tròn sang bước giao dịch (ví dụ ST49879 không ghi thành49900 khi bước giá50). ST là mức kỹ thuật liên tục, không phải xác nhận giá đặt lệnh hợp lệ. Đường xác định hướng tăng/giảm chính là Supertrend; khi SL trùng ST, hai giá trị có cùng mức nhưng khác tên/màu nếu cùng bật. Nhãn khuyến nghị: xem mục7 về bố cục5 nến, giãn dọc và góc vuông. Nhãn quanh nến có đường đứng chấm + mũi tên ngang; dời khi 20 nến tiếp chạm. Vùng SL/TP vẽ bậc thang theo các mức có hiệu lực sau đóng nến; TP chia5 dải mờ dần. Mặc định chỉ lệnh hiện tại, bật Hiện lịch sử để xem lệnh đã qua; nút này không đổi tín hiệu hoặc sự kiện.

Có **Bảng hướng dẫn** mặc định tắt trong Hiển thị; nằm cuối các lựa chọn hiện/ẩn; **Độ rộng các bảng (%, 0 = tự động)** và **Cỡ chữ các bảng** dùng chung cho bảng thông tin/hướng dẫn, chữ mặc định cùng cỡ; độ rộng0 tự vừa nội dung, tránh cắt chữ, hoặc chọn% khi cần cố định; chọn trang Tổng quan hoặc Nhóm mã và tham số. Bảng hướng dẫn đặt giữa bên đối diện bảng trạng thái để tránh tiêu đề/legend của chart. Nội dung tóm tắt công cụ, vai trò, chế độ1m, những khác biệt theo nhóm, phần dùng chung/chưa có tối ưu từng mã và các giới hạn sử dụng.

Dòng Nguồn dùng chính `prefix:ticker` đang mở, kèm ghi chú feed nếu người dùng đã xác minh. Không tự đổi nguồn chart. Bản quyền là bảng riêng, mặc định trên phải, đổi vị trí/ẩn được: **secPhan ver 1.4.0**, màu tím trần; tooltip có ©2026 @phucduckhanh, Email phucduckhanh@gmail.com, Telegram te.me/phucduckhanh. Không dựng logo PNG bằng pixel.

Nhãn, lịch sử và alert dùng chung sự kiện BUY/SELL/THOÁT/CHẠM TP. `alert()` khử lặp bằng tập ID lệnh + loại sự kiện + thời điểm/mức TP; varip chỉ phục vụ khử lặp, không quyết định giao dịch. Chọn “Any alert() function call” để nhận giá/giờ chính xác; alertcondition thông thường không chứa giá thoát LTF chính xác. Chưa tự tạo alert cho tài khoản người dùng.

## 6. VN T+2 và giới hạn

Chỉ ước tính T0/T1/T+2 theo ngày **có dữ liệu của mã**, không phải lịch thanh toán pháp lý/quyền bán tại CTCK. Hàng chờ theo dõi độc lập với tín hiệu, không bị xoá khi đảo hướng hoặc tắt dòng hiển thị. Khung >1D không ước tính. Không khẳng định tự bán được vào13h.

Chỉ tính2500 nến khung chính, tối đa5000 nến nhỏ mỗi yêu cầu; lưu tối đa12 lệnh lịch sử và150 nến vùng chi tiết mặc định. Lịch sử sâu có thể thiếu nến con. Biểu đồ chuẩn thời gian/OHLC là mốc kiểm tra; Renko/Heikin Ashi có giá tổng hợp. Pine không biết kích thước pixel vùng nến: chỉnh “Tỉ lệ vùng biểu đồ (rộng/cao)” để năm ô vuông theo cửa sổ thực tế.

Kiểm tra Python gồm biểu thức thuần/điều kiện nguồn và công thức nghiên cứu. Không thay cho biên dịch Pine, rollback thời gian thực, kiểm thử alert hoặc quan sát bố cục trên TradingView. Các kết quả nghiên cứu cũ chưa được chạy lại toàn bộ sau sửa RMA/Supertrend; không dùng để tuyên bố tối ưu hay độ chính xác mới.

## 7. Cập nhật hiển thị1.3.1

Nhãn kế hoạch cùng cột cách nến cuối5 nến mặc định; gần nhau mới giãn dọc và nối góc vuông về đúng mức, không chéo. Bảng thông tin mặc định dưới trái để không che nhãn bên phải, có lựa chọn vị trí. EMA50/200 nét2, màu đậm khác nhau; cùng series cho đường và trục giá. Có công tắc giá EMA riêng; tắt EMA ẩn cả đường và giá.

[Lịch phiên và nguồn](PHIEN-GIAO-DICH.md) nhận diện feed/sản phẩm độc lập nhóm chọn tay. Giờ theo `timenow` và múi giờ IANA; lịch chuẩn tuần, không phải xác nhận sàn mở, lịch lễ/đóng sớm hoặc quyền đặt lệnh. Mã chưa xác minh báo rõ. VN tiếp tục dữ liệu ngày, chưa lấy intraday mới.

Lõi tín hiệu1.3.0 giữ nguyên. Nghiên cứu vào sớm, khung nhỏ và Cá nhân hoá cần bằng chứng riêng; chưa thay bằng công tắc không có tác dụng. Nếu đưa vào sản phẩm thì theo yêu cầu: Cá nhân hoá mặc định bật, tắt về cách chuẩn.

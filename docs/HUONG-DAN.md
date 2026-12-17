# Hướng dẫn sử dụng secPhan 1.4.0

Cập nhật ngày **13/12/2026**. Dành cho người dùng TradingView; đối chiếu với mã1.4.0 đã phát hành. Phần nghiên cứu mới hiện **chưa triển khai**, xem [kế hoạch lần tiếp theo](NHAT-KY.md#phan-b-ke-hoach).

secPhan giúp theo dõi hướng giá, tín hiệu BUY/SELL/THOÁT, ngưỡng Supertrend/SL, TP động và bối cảnh nhiều khung. Chỉ báo không tự đặt lệnh. Giá trên nhãn là giá tín hiệu kỹ thuật; giá khớp thực tế có thể khác.

**Cách dùng phù hợp hiện tại:** bắt đầu bằng cấu hình mặc định, kiểm đúng nguồn/mã/khung và tham số thực đang chạy, rồi mới thử từng lựa chọn theo mục đích. Bốn hồ sơ riêng là kết quả khảo sát trên dữ liệu đã xem, chưa chứng minh tối ưu tương lai hoặc tối đa lợi nhuận cho mọi mã. Bật thêm bộ lọc có thể giảm một số tín hiệu và đồng thời bỏ nhịp.

## 1. Bắt đầu nhanh

1. Dùng biểu đồ nến chuẩn **Candles**, kiểm đúng sản phẩm và nhà cung cấp ở dòng **Nguồn**. Ví dụ OANDA:XAUUSD khác hợp đồng vàng futures; BINANCE:ETHUSDT khác ETHUSD hoặc perpetual.
2. Giữ **Nhóm mã = Tự động**, **Chiều tín hiệu = Theo sản phẩm**, **Khung tham chiếu = Theo mã**. Chỉ sửa tay khi nhận diện hoặc mục đích phân tích thực sự khác.
3. Giữ **Cá nhân hoá (khảo sát TV) bật**. Giữ **nguồn1m tắt**, **Lọc vào theo khung tham chiếu tắt**, **Thoát theo khung nhỏ = Theo nhóm (khuyến nghị, mặc định 1.8.0)** để bắt đầu với cấu hình đang được đối chiếu.
4. Đọc lần lượt: **Nguồn → Nhóm/tham số → Tín hiệu → ST nguồn → Lệnh/SL/TP → Trạng thái**. Rê chuột cột trái để xem ý nghĩa/công thức, cột phải để xem giá trị và tiêu chí.
5. Xem hàng **Xu hướng** (mặc định 1m/5m/15m/45m; mục cài đặt «3. Hàng Xu hướng» cho tích bật/tắt và chọn từng khung, tự xếp nhỏ→lớn) và dòng **Tham chiếu** riêng bên dưới. BUY/SELL chính do khung nguồn tín hiệu quyết định; các ô khác mặc định là bối cảnh.
6. Bật **Đầy đủ tiêu chí** khi muốn xem EMA, động lượng, biên còn và kịch bản. Bật **Bảng hướng dẫn** khi cần tra cứu, có thể tắt sau khi đọc.

Để cài mới: tải mã từ [release1.4.0](https://github.com/phucduckhanh/secPhan/releases/tag/secPhan-1.4.0), tạo indicator riêng trong Pine Editor, dán toàn bộ mã và **Add to chart**. Không ghi đè script khác; không Publish. Khi cập nhật, kiểm lại các input vì bản indicator/template cũ có thể giữ lựa chọn của người dùng.

## 2. Chọn nguồn, nhóm mã và chiều tín hiệu

| Nhóm tài sản | Ví dụ | Tham chiếu cơ sở khi nguồn tín hiệu ≤1h | Chiều tự động |
|---|---|---|---|
|Vàng/bạc|OANDA:XAUUSD, OANDA:XAGUSD|3h|Hai chiều|
|Crypto|BINANCE:ETHUSDT, BINANCE:BTCUSDT|4h|Hai chiều|
|Cổ phiếu Mỹ + Chỉ số|Cổ phiếu Mỹ, chỉ số|1D|Cổ phiếu cơ sở BUY/THOÁT; chỉ số hai chiều|
|Cổ phiếu VN|Cổ phiếu/chỉ số VN|1D|Cổ phiếu cơ sở BUY/THOÁT; sản phẩm khác theo loại|
|Ngoại tệ/CFD/khác|OANDA:EURUSD|3h|Hai chiều|

Khung nguồn lớn hơn1h và nhỏ hơn1D dùng tham chiếu1D; từ1D dùng1W. Bật nguồn1m thì khung tham chiếu tự động dựa trên nguồn1m, không đổi chỉ vì đổi khung hiển thị. Có lựa chọn tham chiếu tay.

**EUR/USD thuộc Forex; XAU/USD thuộc vàng.** Năm nhóm này giúp chọn bối cảnh/tham chiếu và cách diễn giải. Danh mục [31 cổ phiếu/15 nhóm](DANH-MUC-TV.md) dùng để nghiên cứu sâu hơn theo ngành; bản hiện tại chưa có bộ tham số được xác nhận cho toàn bộ từng ngành hoặc mọi cổ phiếu.

Với cổ phiếu cơ sở, chế độ tự động không tạo SELL để giả định mở vị thế bán khống. Tín hiệu THOÁT là kết thúc trạng thái BUY đang theo dõi. Chọn tay hai chiều là thay đổi chế độ phân tích, không xác nhận quyền giao dịch thực tế.

Cổ phiếu Mỹ có thể hiện niêm yết NASDAQ/NYSE nhưng dòng Nguồn là BATS/Cboe One theo quyền dữ liệu. TV xác nhận dữ liệu cổ phiếu Mỹ mặc định có thể đến từ Cboe và khác feed sàn chính, nhất là khung nhỏ hoặc ít giao dịch. [Tài liệu TradingView](https://www.tradingview.com/support/solutions/43000473924-is-us-stock-market-data-free-by-default/).

## 3. Cá nhân hoá đang chọn tham số gì?

Trong tài liệu này, **ST14/2** nghĩa là Supertrend dùng **ATR14, hệ số2**. Bốn hồ sơ hiện có:

| Đúng nguồn/mã | Khung nguồn | ATR / hệ số ST khảo sát |
|---|---|---|
|OANDA:XAUUSD|45m|14 / 2|
|OANDA:XAGUSD|45m|7 / 3|
|BINANCE:ETHUSDT|45m|14 / 2|
|BATS:COST|1D|14 / 2|

Hồ sơ chỉ được chọn trên biểu đồ chuẩn, đúng khung/nguồn, phiên `regular`, chiều đã đo; **Lọc tham chiếu và thoátLTF riêng đều tắt**. Cổ phiếu được đo BUY/THOÁT; ba mã còn lại đo hai chiều. Bật các chế độ khác có thể đưa cấu hình trở về tham số cơ sở.

- **Cá nhân hoá bật + khớp hồ sơ:** bảng/tooltip ghi **riêng TV · khảo sát**, sử dụng bộ riêng.
- **Cá nhân hoá bật + chưa khớp hồ sơ:** dùng thông số cơ sở/tay, mặc định ST10/3; tooltip ghi chưa có hồ sơ phù hợp.
- **Cá nhân hoá tắt:** dùng hai input **Supertrend: ATR** và **Supertrend: hệ số**. Muốn thử tham số tay trên mã đã có hồ sơ, tắt Cá nhân hoá trước.

Ví dụ ETHUSDT/Binance45m dùng14/2 khi đủ điều kiện; chuyển sang5m sẽ dùng cơ sở nếu chưa có hồ sơ5m. EURUSD và BTC hiện chưa có bộ riêng được chọn trong1.4.0. Mỗi ô hướng tự tính theo khung của ô đó; không mang bộ45m áp sang1m.

Với COST, kết quả được đo trên **As traded/TRD**, không điều chỉnh cổ tức. Pine hiện chưa tự nhận biết thay đổi cơ sở này: giữ cùng cơ sở giá khi so sánh, hoặc tắt Cá nhân hoá khi dùng cơ sở khác.

Các input tay của một indicator giữ khi đổi mã. Vì vậy phải kiểm tooltip **ST nguồn** sau khi đổi mã/khung, thay vì chỉ nhìn công tắc Cá nhân hoá đang bật. Xem [kết quả và cỡ mẫu](KET-QUA-TV.md), [hồ sơ đầy đủ](../cau-hinh/ho-so-tham-so-tv.json).

## 4. Đọc BUY, SELL, SL và TP

| Nội dung | Cách hiểu |
|---|---|
|BUY, màu xanh dương|Tín hiệu tăng khi Supertrend nguồn xác nhận đổi hướng và đủ điều kiện chiều/lọc|
|SELL, màu hồng đậm|Tín hiệu giảm nếu sản phẩm/chế độ cho phép phân tích chiều SELL|
|THOÁT|Kết thúc trạng thái đang theo dõi theo ST hoặc lựa chọn thoát khung nhỏ|
|ST nguồn, xanh tăng/đỏ giảm|Supertrend nến nguồn đã đóng: hướng và ngưỡng làm mất hiệu lực trạng thái hiện tại|
|SL, màu cam|Ngưỡng theo ST nguồn; không tự gửi stop order|
|TP, màu tím|Mục tiêu kỹ thuật động, không tự đặt lệnh chốt|

Supertrend là chỉ báo theo xu hướng dựa trên ATR, có tham số độ dài ATR và hệ số dải. Nó có thể phát tín hiệu sai; đổi tham số làm thay đổi độ nhạy. [Mô tả chính thức của TradingView](https://www.tradingview.com/support/solutions/43000634738-supertrend/).

**Chạm ST trong nến khác với đóng nến làm ST đổi hướng.** Khi nguồn1m tắt, tín hiệu chính theo nến khung đang xem đã đóng; khi nguồn1m bật, theo nến1m đã đóng. Đường ST đang hình thành trên chart có thể thay đổi; giá ST trên bảng/trục dùng nến nguồn đã đóng.

Dòng ST đang TĂNG không đồng nghĩa vừa có BUY mới. BUY/SELL hình thành tại sự kiện đổi hướng và còn chịu điều kiện chiều/lọc; chỉ báo có thể đang chờ tín hiệu.

TP lấy ứng viên từ pivot đã xác nhận, Bollinger, đỉnh/đáy và Fibonacci; chỉ nhận mục tiêu mới theo hướng có lợi. Chạm mục tiêu đang có được ghi trước khi dời. TP gốc và dấu chạm được giữ riêng.

Ví dụ minh hoạ: BUY100, TP gốc106, sau đó TP động108. Dấu **✓** ghi TP gốc đã được chạm; không tự chứng minh giá đã tới108. **Đạt5/5 gốc** là tiến độ giá đối với TP gốc, không phải100% xác suất thắng.

**Tiếp cận TP** là còn trong vùng cảnh báo, mặc định0,1 ATR nguồn, khác đã chạm. Chạm TP không tự thoát; bảng dùng động lượng/hoạt động để diễn giải còn khoẻ hoặc cân nhắc chốt. Thiếu volume được ghi rõ, không tự coi là yếu.

## 5. Chọn khung và chế độ theo mục đích

| Mục đích | Lựa chọn phù hợp để bắt đầu | Điều cần kiểm |
|---|---|---|
|Dùng bản1.4.0 theo cấu hình đang có|Cá nhân hoá bật; nguồn1m/lọc tham chiếu/LTF riêng tắt|Khớp hồ sơ hay đang dùng cơ sở?|
|Xem nhịp45m trên vàng/bạc/ETH đã có hồ sơ|Chart45m, nguồn1m tắt, đúng nhà cung cấp|45m là phạm vi đã khảo sát riêng, chưa là khung tốt nhất cho mọi mã|
|Quan sát nhịp ngắn5m/15m|Chọn chart5m hoặc15m, giữ nguồn theo chart|Các khung này hiện chưa có hồ sơ mặc định riêng; độ nhạy và nhiễu cần đo|
|Cho nến1m quyết định toàn bộ|Bật Dùng nến1m quyết định BUY/SELL/thoát|Cả vào/thoát/đảo chiều và các chỉ số chuyển sang1m; cần đủ nến con|
|Chỉ thử thoát sớm bằng khung nhỏ|Nguồn1m tắt, chọn một LTF nhỏ hơn khung chart|Hai nến xác nhận, nến xác nhận còn lời; có thể chốt non|
|Chỉ nhận điểm vào cùng tham chiếu|Bật Lọc vào theo khung tham chiếu, chọn tham chiếu lớn hơn nguồn tín hiệu|Có thể bỏ nhịp đảo sớm; các hồ sơ khảo sát hiện tại không áp dụng bộ lọc này|
|Theo dõi cổ phiếu cơ sở|Chiều Theo sản phẩm; kiểm nguồn và cơ sở giá|Không lấy bộ COST gán cho mọi cổ phiếu; T+2 VN chỉ dự kiến|

Không có kết quả chứng minh1m,5m,15m hoặc45m luôn hiệu quả nhất. Để hiểu tác dụng, giữ một cấu hình cơ sở và thay từng lựa chọn; so cùng nguồn/cửa sổ thay vì đổi nhiều nút cùng lúc. Việc thống kê mới theo nhóm/mã nằm trong kế hoạch lần sau, hiện chưa chạy.

### Khung nhỏ cùng đảo ngược lệnh (1.7.0, thử nghiệm)

Mục «Thoát và mục tiêu» → **Khung nhỏ cùng đảo ngược lệnh**: Tắt (mặc định) / Chỉ cảnh báo / Thoát sớm (cả khi lỗ). Xét các ô đang bật ở hàng Xu hướng mà nhỏ hơn khung tín hiệu và có dữ liệu; cần ít nhất 2 ô và tất cả ngược chiều lệnh. Cảnh báo: dòng Trạng thái hiện «⚠ Khung nhỏ cùng đảo (…)» và gửi alert. Thoát sớm: thoát ở đóng nến khung xem, không cần còn lời, không chờ ST khung xem đảo; không tự vào lại cho tới tín hiệu ST mới. Khác «Thoát theo khung nhỏ» (một khung, 2 nến, phải còn lời).

### SL / TP tạm trong nến (1.7.0)

Mục Hiển thị → **SL / TP tạm theo giá trong nến (nét đứt)**, tắt mặc định. Chỉ vẽ ở nến đang chạy: SL = Supertrend đang hình thành, TP tính lại theo giá hiện tại; nhảy theo từng nhịp giá. Chỉ nến đã đóng mới quyết định SL/TP chính thức.

### Hai lựa chọn khung nhỏ có tác dụng khác nhau

**Nguồn1m:** đổi cả BUY/SELL mới, thoát, đảo chiều, ATR/TP/EMA/RSI/WaveTrend và động lượng sang nguồn1m. Trên chart lớn có thể có nhiều sự kiện1m trong một nến cha. Giá/giờ chi tiết xem tooltip/alert. Thiếu dữ liệu1m thì báo thiếu và không tự tạo tín hiệu bằng nến cha. Bộ1m có thể chỉ phủ một phần lịch sử chart.

**Thoát theo khung nhỏ:** chỉ dùng khi nguồn1m tắt và LTF được chọn nhỏ hơn chart. Sau nến nhỏ đảo ngược, cần nến kế vẫn ngược và vẫn còn lời so với giá vào. Lựa chọn **Hoãn thoát sớm khi động lượng + hoạt động còn khoẻ**, mặc định bật, có thể trì hoãn phần thoát LTF này; không chặn thoát do ST khung chính đã xác nhận đảo. Thiếu LTF thì phần thoát trở về ST khung xem và có thông báo.

Các chế độ thử nghiệm này chưa được xác nhận tốt hơn cho mọi mã. Nguồn1m bật thì không dùng thêm bộ thoátLTF riêng.

## 6. Đọc năm ô hướng, MA và động lượng

Năm ô cố định là **1m · 5m · 15m · 45m · khung tham chiếu R**, sắp theo thời lượng. Mũi tên ↑ xanh/↓ đỏ là ST gần nhất đã đóng của từng khung. Nền khác đánh dấu khung chart nếu khung đó có trong năm ô. Tên dùng kiểu TV:1m,45m,1h,3h,1D,1W.

Nếu khung nhỏ đã đổi hướng nhưng khung lớn chưa đổi, đó là thông tin khác biệt giữa các khung; chưa tự thành lệnh mới. Không cộng số ô xanh thành tỷ lệ thắng. Chỉ công tắc Lọc tham chiếu được bật mới dùng hướng tham chiếu để chặn điểm vào.

- **EMA50/200:** bối cảnh hướng và độ co/giãn; EMA50 xanh ngọc đậm, EMA200 nâu, nét2. MA co cho thấy khoảng cách thu hẹp, có thể xảy ra khi hồi hoặc đi ngang; không tự xác nhận đảo.
- **Squeeze/hoạt động:** diễn giải sức nhịp. “Khoẻ” cần động lượng cùng chiều, tăng lực, volume/MA20 đủ và thoả lọc tham chiếu nếu bật. Forex/CFD có thể chỉ có tick/hoạt động của feed.
- **RSI14/WaveTrend10/21:** điểm tham khảo hồi khỏi cực trị, không phải cửa bắt buộc cho BUY/SELL. Muốn xem các chấm lịch sử cần bật cả Hiện lịch sử và Điểm RSI/WaveTrend tham khảo.
- **Biên còn:** khoảng từ close nguồn đến TP và ST, chuẩn hoá ATR. Tỷ lệ TP/SL chỉ có nghĩa khi hai biên đều dương; không tự là bộ lọc vào hay cam kết thu được.

MA co và giá break ST có thể cùng xuất hiện nhưng vẫn sai, vì đều dựa trên giá. Bản hiện tại không bắt buộc chờ mọi chỉ báo cùng chiều hoặc chờ EMA cắt mới vào; cần thống kê trước khi thêm điều kiện để tránh bỏ nhịp.

## 7. Bảng thông tin và các lựa chọn hiển thị

Cài đặt theo thứ tự ảnh hưởng: **Tín hiệu và cấu hình → Thoát và mục tiêu → Tham số cơ sở → Hiển thị**.

| Lựa chọn | Mặc định | Công dụng |
|---|---|---|
|Khuyến nghị hiện tại|Bật|Nhãn BUY/SELL, SL, TP; cách nến cuối5 nến|
|Giá Supertrend ở trục phải|Bật|Xem ST nguồn đã đóng|
|EMA50/200 và giá EMA ở trục phải|Bật|Ẩn giá riêng được; tắt EMA ẩn cả đường và giá|
|Vùng SL/TP theo từng nến|Bật|Vùng kỹ thuật của trạng thái theo dõi|
|Giá BUY/SELL/SL/TP ở trục phải|Tắt|Bật khi cần các mức giá khuyến nghị trên trục|
|Hiện lịch sử|Tắt|Xem nhãn/lệnh cũ; không đổi tín hiệu|
|Vùng hỗ trợ/kháng cự|Tắt|Bật để xem vùng pivot tham khảo|
|Thông tin T+2 dự kiến|Bật|Chỉ hiện phù hợp với cổ phiếu VN; không xác nhận quyền bán|
|Dòng bản quyền|Bật|Mặc định trên phải, tím trần; tooltip liên hệ|
|Bảng hướng dẫn|Tắt, cuối các công tắc hiện/ẩn|Bốn trang tra cứu|

Bảng thông tin mặc định dưới phải, nền trong90%. Chọn **Gọn** hoặc **Đầy đủ tiêu chí**; cột trái giải thích ý nghĩa/công thức, cột phải là số liệu/ngưỡng/kịch bản có điều kiện. Kịch bản không phải xác suất. Tên mã căn phải; version và nhãn cột trái đậm.

Độ rộng0 và độ cao dòng0 là tự động; cỡ chữ mặc định Vừa. Hai bảng dùng chung kích thước/chữ; muốn khác, chọn **Kích thước bảng hướng dẫn = Chỉnh riêng**. Bốn trang: Tổng quan; Công thức và tiêu chí; Nhóm mã và tham số; Quy tắc sử dụng. Nếu chọn chiều rộng cố định quá nhỏ, nội dung có thể bị cắt; trở về0 hoặc giảm chữ.

Pine không đọc màu nến tuỳ chỉnh của người dùng; có thể chọn màu tăng/giảm của ô hướng để trùng chart. Vị trí nến cuối chỉnh bằng **Chart Settings → Canvas → Margins → Right** và lưu layout; giá trị200bars từng được dùng ở một mức zoom, cần canh lại theo cửa sổ. Pine không tự ép nến ở giữa màn hình. Nền bảng trong giúp nhìn qua các đường/nhãn phía sau.

## 8. Hỗ trợ và kháng cự

Bật **Vùng hỗ trợ/kháng cự**, rồi chọn hạn. Các hạn là lựa chọn khung tính; đọc khung thực trên nhãn **HT/KC**.

| Khung đang xem | Ngắn hạn | Trung hạn | Dài hạn |
|---|---|---|---|
|Vàng/Forex45m|45m|3h|1D|
|Crypto45m|45m|4h|1D|
|Cổ phiếu45m|45m|1D|1W|
|Chart1D|1D|1W|1M|

Vùng dùng pivot5/5 đã xác nhận và độ rộng theo ATR; có thể chậm vì phải đợi xác nhận. Chọn mức hỗ trợ gần nhất dưới hoặc bằng close nguồn và kháng cự gần nhất phía trên; không có mức thì không tự bịa vùng. Vùng hiện tại bắt đầu ở mốc nguồn đã đóng đang dùng, không vẽ lùi để gợi cảm giác đã biết pivot trước.

HT xanh dương, KC vàng cam, rất mờ. Giá có thể xuyên vùng. Các vùng này chỉ bổ sung bối cảnh, không thay điều kiện BUY/SELL hoặc SL/TP.

## 9. Cảnh báo và lịch sử

Khi cần alert, chọn secPhan và **Any alert() function call** để có giá/giờ chi tiết. Đổi mã, khung nguồn, tham số hoặc phiên bản thì tạo lại alert: alert cũ giữ bản chụp cấu hình lúc tạo. Chưa có kiểm chứng đầy đủ mọi tình huống alert realtime/rollback của sản phẩm.

Bật Hiện lịch sử để rà soát. Mặc định chỉ lưu tối đa10 lệnh trong bảng, có thể chỉnh tới12; TB thay đổi giá của số lệnh lưu không đại diện hiệu suất toàn lịch sử hoặc tài khoản. Dấu mục tiêu không phải tỷ lệ thắng.

## 10. “2,500”, dữ liệu và các trường hợp dễ hiểu nhầm

**2,500 cạnh tên secPhan** là số nến khung chart được cấu hình tính ban đầu (`Calculated bars`). Chart45m nghĩa là2.500 nến45m, không phải2.500 phút. Đây là lựa chọn giảm tải của script. Có thể chỉnh tại cài đặt chỉ báo → Calculation → Calculated bars; tăng lên có thể làm tính chậm/quá thời gian. Tính toán nến con có giới hạn riêng, tối đa5.000 nến cho mỗi yêu cầu của script; không suy rằng toàn bộ2.500 nến cha đều có đủ nguồn1m. [Giới hạn Pine của TradingView](https://www.tradingview.com/pine-script-docs/writing/limitations/).

**Open / Indicative data / Get real-time** là giao diện trạng thái dữ liệu của TV theo mã/nguồn/quyền gói, không dosecPhan tạo. Open là thị trường mở; Indicative không tự nghĩa trễ15 phút. Popup ETH/Binance trong lần kiểm13/12/2026 ghi cập nhật mỗi giây theo giới hạn Basic; không suy tốc độ đó cho mọi feed/gói. Xem [nguồn và phạm vi dữ liệu](NGUON-DU-LIEU.md).

**Giờ sàn/Lịch phiên** là lịch tuần theo feed, có múi giờ và khoảng nghỉ; chưa tự xác nhận lễ, đóng sớm, bảo trì hoặc tạm ngừng. Đồng hồ chỉ đổi khi Pine chạy.

**Không thấy giá trục phải:** kiểm các công tắc ST/EMA/giá khuyến nghị và nhãn giá indicator trong Chart Settings → Scales and lines. SL và ST có thể trùng mức, phân biệt bằng tên/màu.

**Không thấy dấu RSI/WT cũ:** kiểm Hiện lịch sử. **Thiếu nguồn1m:** đọc thông báo và phạm vi nến con, không coi im tín hiệu là chắc chắn không có đảo. **Giá thay đổi sau đổi nguồn/điều chỉnh cổ tức:** phải đánh giá lại tính tương đồng của dữ liệu và hồ sơ.

## 11. Cách lựa chọn để hướng tới tối ưu riêng

Ưu tiên **đúng nguồn → đúng khung nguồn tín hiệu → đúng chiều/phiên → đúng hồ sơ → đọc ST/SL/TP và bối cảnh**, rồi mới thay từng lựa chọn. Giữ cấu hình cơ sở để đối chiếu; ghi ngày, mã, nguồn, khung, input và lý do đổi. Không chọn bộ chỉ vì một vài lệnh đẹp hoặc tỷ lệ thắng cao.

Hiện có1.377 dòng khảo sát ST và180 dòng thử ý tưởng vào sớm, nhưng ba đoạn ST đã xem đều được dùng để sàng hồ sơ; chưa có đoạn mới chưa xem chứng minh tính tối ưu. RSI/WT/EMA/TP chưa được tối ưu riêng từ lưới ST. Thử nghiệm ST dùng giá mở nến sau/thoátST, khác một số cách vào/TP/thoát của sản phẩm.

Vì vậy cấu hình khởi đầu ở mục1 là lựa chọn dễ kiểm và nhất quán với bản hiện tại; không phải cam kết đem lại lợi nhuận cao nhất. Nghiên cứu tiếp sẽ kiểm đoạn mới và tham số riêng từng nhóm/mã, lưu cả kết quả không đạt, theo [kế hoạch chưa triển khai](NHAT-KY.md#phan-b-ke-hoach).

Tài liệu đối chiếu: [Logic đầy đủ](LOGIC.md), [kết quả TV](KET-QUA-TV.md), [nhật ký thống nhất](NHAT-KY.md), [ghi chú tiếp nối](NHAT-KY.md#phan-a-trang-thai). Hướng dẫn này chỉ cập nhật tài liệu; mã Pine, mặc định và bản phát hành1.4.0 giữ nguyên.

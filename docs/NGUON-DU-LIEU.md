# Nguồn dữ liệu secPhan

Đối chiếu tài liệu chính thức ngày12/12/2026. Script dùng feed của **mã trên chart** và ghi `prefix:ticker`; không tự lấy API ngoài hoặc tự chuyển nhà cung cấp. Một nhãn nguồn không chứng minh feed đủ quyền realtime hoặc giá giống broker đặt lệnh.

| Nhóm | Nguồn ưu tiên và mã đối chiếu | Điều kiện cần giữ |
|---|---|---|
| Crypto | Binance, ví dụ BINANCE:BTCUSDT; [API market data chính thức](https://github.com/binance/binance-spot-api-docs/blob/master/faqs/market_data_only.md), [kho công khai của Binance](https://github.com/binance/binance-public-data) | Tách spot/perpetual, USD/USDT; không thay tài sản khác để lấp thiếu dữ liệu |
| Forex, vàng giao ngay | OANDA:EURUSD, OANDA:XAUUSD; [OANDA v20](https://developer.oanda.com/rest-live-v20/introduction/) | Bid/ask/mid, giờ phiên, volume hoạt động phải phân biệt; API cần tài khoản/quyền truy cập |
| Vàng/bạc futures | COMEX GC/SI qua feed sàn; [CME market data](https://www.cmegroup.com/market-data.html) | Kỳ hạn, rollover và hợp đồng liên tục không giống spot |
| Cổ phiếu Mỹ/chỉ số | NASDAQ/NYSE và nguồn chỉ số tương ứng; [TradingView market data](https://www.tradingview.com/data-coverage/) | Feed sàn/chậm/realtime theo quyền; không coi CFD là cổ phiếu cơ sở |
| Cổ phiếu VN | HOSE/HNX/UPCOM trên chart; dữ liệu nghiên cứu ưu tiên [DNSE OpenAPI](https://developers.dnse.com.vn/docs/guide/faq/) | Quyền sử dụng, điều chỉnh giá, nghỉ trưa/ngày lễ và thiếu phiên cần kiểm trước nghiên cứu |

Đây là lựa chọn nguồn tham chiếu, chưa tích hợp hoặc tải mới tất cả API. Không thu thập khóa, đăng ký trả phí hay đổi quyền tài khoản. DNSE LightSpeed API hiện yêu cầu đăng ký và xác thực theo tài liệu chính thức; các endpoint công khai cũ trong script thu dữ liệu không đồng nghĩa API ổn định/cam kết dịch vụ. Chỉ lưu dữ liệu VN theo nguyên tắc repo; không tự tải ngoại hối/crypto mới vào kho.

Kho VN rà soát hiện có26 tệp m1, mỗi mã131 ngày quan sát, có khoảng trống dài; chưa đủ để chốt mặc định tối ưu cho5 nhóm. Các báo cáo cũ dùng nguồn khác chỉ là tư liệu; kiểm đúng sản phẩm, múi giờ, bước giá, phiên và độ bao phủ trước so sánh.

Công thức nghiên cứu Supertrend đối chiếu [mô tả của TradingView](https://www.tradingview.com/support/solutions/43000634738-supertrend/), RMA dùng SMA khởi tạo. Đây là đối chiếu công thức, chưa phải chứng nhận Python khớp từng sự kiện với Pine thời gian thực.

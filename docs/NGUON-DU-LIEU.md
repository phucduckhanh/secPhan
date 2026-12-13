# Nguồn dữ liệu secPhan

**Chốt mới nhất ngày13/12/2026: chỉ TradingView.** Dùng nến, giá và hoạt động/khối lượng của chính provider:ticker/khung/phiên trên chart. Không triển khai API lấy nến ngoài, đối chiếu Exness/Pepperstone hoặc hồ sơ tài khoản. VN nghiên cứu sau cùng; chưa lấy mới intraday.

| Phạm vi khảo sát hiện tại | Nguồn thực trên TV | Phân biệt bắt buộc |
|---|---|---|
| EURUSD, XAUUSD, XAGUSD | OANDA | Forex/kim loại spot, khối lượng có thể là tick/hoạt động của feed; khác futures |
| ETHUSDT, BTCUSDT | BINANCE | Spot, tiền báo giá USDT; khác USD, perpetual và nhà cung cấp khác |
|31 cổ phiếu Mỹ, khung1D | Yêu cầu NASDAQ/NYSE nhưng tài khoản được cấp BATS/Cboe One | Phiên regular, As traded không điều chỉnh cổ tức; không gọi là toàn bộ khối lượng thị trường hợp nhất |
| VN | Dữ liệu ngày sẵn có và chart đúng nguồn khi nghiên cứu sau | Dữ liệu VN cũ không chọn mặc định cho Forex/kim loại/crypto/Mỹ |

Script ghi nguồn thực trên bảng, không tự đổi feed. Năm nhóm tài sản tham khảo3.5.0 và15 nhóm cổ phiếu có vai trò khác nhau; cùng tên mã không chứng minh cùng sản phẩm, giá, volume hoặc quyền dữ liệu.

## Nhãn dữ liệu của TradingView

Người dùng hỏi ảnh **Open / Indicative data / Get real-time** lúc22:04 ngày13/12. Đây là phần giao diện TV, không dosecPhan tạo. Open là trạng thái thị trường; Indicative data không tự có nghĩa trễ15 phút. Popup trực tiếp ETH/Binance lúc22:05 ghi Data updates once per second, theo giới hạn Basic. Không suy số này sang mọi feed/gói.

Với cổ phiếu Mỹ, TV xác nhận [mặc định là dữ liệu tham khảo realtime từ Cboe](https://www.tradingview.com/support/solutions/43000473924-is-us-stock-market-data-free-by-default/). [Quyền thị trường và độ trễ](https://www.tradingview.com/data-coverage/) theo sàn/sản phẩm và gói; [tài liệu quyền dữ liệu](https://www.tradingview.com/support/solutions/43000479666-how-can-i-get-real-time-data-from-exchanges-that-i-have-already-purchased-with-my-broker/) cũng phân biệt tốc độ cập nhật gói miễn phí/trả phí. Một nhãn provider hoặc nhãn Indicative không chứng nhận đủ quyền feed sàn hợp nhất, không xác nhận giá khớp thực tế. Không tự đăng ký trả phí hoặc đổi quyền tài khoản.

## Tái sử dụng bằng chứng

[Thư mục nguồn và kết quả](kiem-chung-1.4.0/) lưu thời gian, cửa sổ, cỡ mẫu, source/script hash và dữ liệu tổng hợp đọc từ UI. [Kết quả TV](KET-QUA-TV.md) và [hồ sơ tham số](../cau-hinh/ho-so-tham-so-tv.json) được tái tạo bằng `python3 scripts/analyze_tv_profiles.py`; dùng `--check` để phát hiện báo cáo lệch dữ liệu. Không có OHLC thô xuất từ TV; Basic không cho xuất CSV trong lần kiểm.

Giữ cùng chế độ điều chỉnh giá, phiên và nguồn khi so sánh. Hồ sơ COST đo As traded; **Pine chưa tự phát hiện chế độ điều chỉnh cổ tức**, nên cần kiểm lựa chọn TRD trên chart và tắt Cá nhân hoá nếu đã đổi cơ sở giá. Dữ liệu điều chỉnh/sửa của nhà cung cấp có thể làm lịch sử tính lại khác; giữ bản bằng chứng cũ thay vì ghi đè rồi coi kết quả mới giống lần đo trước.

Công thức Supertrend đối chiếu [mô tả TradingView](https://www.tradingview.com/support/solutions/43000634738-supertrend/), RMA khởi tạo SMA. Đây không thay cho kiểm parity từng sự kiện, rollback và alert realtime. Mặc định khảo sát dùng các đoạn đã xem, chưa chứng minh tối ưu ngoài mẫu.

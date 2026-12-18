# Giờ sàn và lịch phiên — secPhan1.3.1

Kiểm nguồn13/12/2026. Dòng Giờ sàn hiển thị giờ địa phương tại lần Pine chạy gần nhất. Dòng Lịch phiên mô tả lịch chuẩn tuần; “Trong giờ chuẩn” không xác nhận sàn đang mở, có thanh khoản hoặc đang được phép đặt lệnh. Ngày lễ, đóng sớm, bảo trì, tạm ngừng từng mã chưa tự cập nhật. Pine không có đồng hồ chạy độc lập lúc ngừng nhận dữ liệu.

Nhãn giờ dùng ET (New York, tự đổi giờ hè), VN (Việt Nam) hoặc UTC cho gọn; tooltip có múi giờ IANA đầy đủ và thời điểm cập nhật.

| Phạm vi chính xác | Lịch chuẩn địa phương | Nguồn |
|---|---|---|
| BINANCE:BTCUSDT, ETHUSDT, SOLUSDT, BNBUSDT, spot |24/7, UTC; trừ bảo trì/tạm ngừng |[Binance Academy](https://www.binance.com/en/academy/articles/what-is-a-cryptocurrency) |
| OANDA:EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, USDCHF, EURJPY, GBPJPY, EURGBP | CN17:05 tới T6 16:59, nghỉ16:59–17:05 mỗi ngày, America/New_York |[OANDA BVI](https://www.oanda.com/bvi-vi/cfds/hours-of-operation/) |
| OANDA:XAUUSD, XAGUSD | CN18:05 tới T6 16:59, nghỉ16:59–18:05, America/New_York |[OANDA BVI](https://www.oanda.com/bvi-vi/cfds/hours-of-operation/) |
| Cổ phiếu/quỹ USD tại NASDAQ; NYSE/AMEX/BATS khi chart chọn regular | T2–T6 phiên chính09:30–16:00, America/New_York |[Nasdaq](https://www.nasdaq.com/market-activity/stock-market-holiday-schedule), [NYSE](https://www.nyse.com/trade/hours-calendars), [Cboe](https://www.cboe.com/about/hours/) |
| NASDAQ cổ phiếu/quỹ USD khi chart chọn extended | CN21:00 tới T6 20:00, nghỉ20:00–21:00, America/New_York |[Nasdaq Trading Schedule](https://www.nasdaq.com/market-activity/stock-market-holiday-schedule), kiểm13/12/2026; phiên chính09:30–16:00 |
| HOSE cổ phiếu/quỹ | T2–T6 09:00–11:30,13:00–14:45; gồm đấu giá, không phải toàn bộ đều khớp liên tục |[Quy định HOSE2026](https://staticfile.hsx.vn/Uploads/UploadDocuments/2453338/HTGD_Quy%20dinh%20can%20biet%20khi%20GDCK%20tren%20HOSE_T2.2026.pdf) |
| HNX cổ phiếu/quỹ | T2–T6 09:00–11:30,13:00–15:00; ATC14:30–14:45, PLO14:45–15:00 |[Hướng dẫn giao dịch SSI](https://www.ssi.com.vn/khach-hang-ca-nhan/quy-dinh-giao-dich-tai-hnx) |
| UPCoM cổ phiếu/quỹ | T2–T6 09:00–11:30,13:00–15:00 |[Hướng dẫn giao dịch SSI](https://www.ssi.com.vn/khach-hang-ca-nhan/quy-dinh-giao-dich-tai-upcom) |

Phạm vi không có trong bảng sẽ hiện **Chưa xác minh lịch feed**, vẫn có múi giờ từ metadata. Không suy24/7 từ tên BTC/ETH: CFD tại broker có thể nghỉ. Không suy lịch từ “Nhóm mã” chọn tay. Không coi chỉ số/phái sinh là cổ phiếu cơ sở.

`syminfo.session` là tên phiên chart (ví dụ regular/extended), không phải chuỗi giờ mở/đóng; với futures regular còn có nghĩa khác. [TradingView Sessions](https://www.tradingview.com/pine-script-docs/concepts/sessions/). Bộ lịch dùng `timenow` và múi giờ IANA để đổi DST; không lấy `session.ismarket` của nến cũ làm trạng thái hiện tại. Mốc mở được tính, mốc đóng không tính.

Danh sách22 mã để theo dõi và kiểm tra, không phải danh sách đảm bảo có lợi thế đầu tư: [tệp nhập](../tradingview/secPhan-watchlist.txt). Danh sách TV cũ được giữ nguyên; có thể còn nhiều feed cùng tên. Kiểm dòng Nguồn trước khi đối chiếu giá/tín hiệu. Gói Basic đang chặn tạo danh sách thứ hai/xuất CSV; không nâng gói tự động.

# Kiểm tra chất lượng secPhan1.3.0 — 12/12/2026

**Chưa đủ bằng chứng nói đã tối đa hoá lợi nhuận, tối ưu5 nhóm hoặc từng cổ phiếu.** Tách rõ tính đúng công thức/sự kiện, bố cục và lợi thế ngoài mẫu; không dùng kết quả một nhóm thay cho nhóm khác.

## Phần đã kiểm và phần chưa xác nhận

| Nội dung | Trạng thái |
|---|---|
| Phân loại5 nhóm, ca EURUSD/XAUUSD/SOL/VNINDEX | Biểu thức thực trong Pine được đánh giá với metadata mẫu |
| RMA/Supertrend nghiên cứu | SeedSMA, dải hiện tại, warm-up/causal-prefix có bài kiểm; tham chiếu công thức công bố |
| TP chỉ thuận, gốc cố định, chạm trước dời | Kiểm biểu thức và điều kiện/thứ tự mã; chưa thay cho replay Pine realtime |
| Tín hiệu1m và chỉ số cùng nguồn | Đã biên dịch gốc, so giá mẫu BTC trên1m/5m/15m/45m; chưa đối chiếu mọi sự kiện/từng feed |
| Cảnh báo nhiều đảo chiều trong một nến cha | Đã dùng tậpID chống lặp; cần quan sát alert realtime trong Pine |
| Bảng hướng dẫn/trend/bản quyền mới nhất | Đã quan sát chart: hai trang hướng dẫn, cỡNhỏ/Vừa chung, tooltip; kiểm màu và công tắc giá; xem hash biên bản |
| Lợi thế từng thị trường/từng cổ phiếu | Chưa xác nhận; hiện có khảo sát kỹ thuật26 cổ phiếu VN |

## Khảo sát trên dữ liệu VN đang có

Lệnh tái hiện: `python3 nghien-cuu/chat_luong_130.py --output <thư-mục-kết-quả>`; cần numpy,pandas,pyarrow. **Không tải dữ liệu mới**. Có26 mã, mỗi mã131 ngày quan sát; dữ liệu m1 bị đứt đoạn dài. Tách lại chuỗi khi lỗ hổng>4 ngày, làm nóng200 nến; chia70% ngày đầu /30% ngày cuối theo từng mã. Gộp phiên neo09:15/13:00, không chứng nhận giống cách TradingView gộp nến. So ST10 với hệ số2/3/4, không tự chọn tham số thắng sau khi xem kết quả.

Phép thử là **BUY theo ST rồi thoát khi ST đảo**; không mô phỏng toàn bộ TP/MTF/LTF/rollback của Pine, quyền bán T+2 hoặc khớp lệnh thực tế. Không tính vốn/phí/trượt giá/lợi nhuận tiền. Giá sau10 nến cao hơn giá tín hiệu tính đúng, bằng giá tính0; “10 nến” có thời lượng khác nhau theo khung, không trực tiếp so hiệu quả trong cùng số phút.

Kết quả giữ lại cho hệ số3, trung bình đều các mã/đoạn có tín hiệu:

| Khung | Số BUY kiểm tra | Đúng hướng sau10 nến | Nền: mọi nến có thể quan sát |
|---|---:|---:|---:|
| 1m | 3.465 | 19,4% | 30,4% |
| 5m | 548 | 32,4% | 35,4% |
| 15m | 173 | 43,3% | 38,7% |
| 45m | 62 | 43,3% | 38,1% |

1m không thể được coi tốt hơn chỉ vì phản ứng nhanh; trong mẫu này tiêu chí đúng hướng sau10 nến thấp hơn mốc nền. 15m/45m nhỉnh mốc nền theo tiêu chí này nhưng số tín hiệu từng cổ phiếu nhỏ, các mã tương quan và chưa kiểm định ý nghĩa thống kê. Các hệ số2/3/4 đổi thứ hạng tuỳ khung/giai đoạn; giá thay đổi trung vị của các lệnh hoàn tất ở giai đoạn giữ lại còn âm trong các cấu hình khảo sát. Điều đó không phải báo cáo lợi nhuận ròng của secPhan hoàn chỉnh và không đủ chọn hệ số riêng từng mã.

Do đó giữ công tắc1m **tắt mặc định**, giữ10/3 làm mốc chung; khác biệt nhóm hiện ở nguồn/phiên/chiều/tham chiếu/volume/T+2. Không tự khẳng định bộ tham số theo ngành hoặc cổ phiếu khi chưa có dữ liệu và kiểm tra phù hợp.

Bảng kết quả: [tổng hợp](kiem-chung-1.3.0/chat-luong-130-tong-hop.csv), [phạm vi và hash dữ liệu đầu vào](kiem-chung-1.3.0/chat-luong-130-pham-vi.json). Chi tiết từng mã được xuất bởi lệnh trên. Phần giữ lại này đã được xem; nếu tiếp tục chỉnh tham số phải dùng giai đoạn mới chưa xem hoặc kiểm thử tiến theo thời gian, không gọi lại nó là tập kiểm tra chưa đụng tới.

## Việc cần hoàn tất trước kết luận chất lượng thực tế

Đã biên dịch gốc các lượt mã trong Pine Editor độc lập, xem hai trang hướng dẫn, cỡ chữ chung và các công tắc. Giá mẫu BTC nguồn1m đã đối chiếu trên1m/5m/15m/45m. Sửa được hướng4h phụ thuộc lịch sử khởi tạo bằng cách chỉ định1000 nến, ôLTF giữ hướng khi chưa có nến con mới, nhãnST cũ và làm trònST không khớp trục ở FPT. Biên bản của đúng hash cuối tại `kiem-thu/chi-bao/native-1.3.0.json`.

Đã quan sát đủ5 nhóm: BTCUSDT, OANDA:EURUSD, OANDA:XAUUSD, AAPL (TradingView trảBATS/CboeOne dù chọnNASDAQ) vàHOSE:FPT. FPT chỉ kiểm1D vì góiBasic hiện chặn khung trong ngày và tự chuyển1D; không nâng cấp. Tất cả chart đang có nhãn Indicative data, nên kiểm này là kiểm chức năng chỉ báo và nguồn hiển thị, không chứng nhận feed chính thức/realtime.

Còn cần so giá/giờ **mọi** sự kiện trên nhiều giai đoạn/feed, kiểm alert realtime không lặp, hiệu năng góiBasic và layout trên các kích thước màn hình. Chưa tạo alert hoặc lưu đè script khác của người dùng.

Tiếp đó cần nguồn chính thống đủ5 nhóm và đủ chu kỳ thị trường, tách sản phẩm/phiên, đo độ trễ/nhiễu/biên thuận-nghịch/phần nhịp giữ được ngoài mẫu; khi đánh giá khả năng tạo lợi nhuận thực tế còn phải có giả định phí/trượt giá/quyền giao dịch riêng, không trộn vào chỉ báo thuần này hoặc hứa tối đa lợi nhuận.

Nguồn công thức: [TradingView Supertrend](https://www.tradingview.com/support/solutions/43000634738-supertrend/), [Pine nhiều khung](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/). Nguồn thị trường: [NGUON-DU-LIEU.md](NGUON-DU-LIEU.md).

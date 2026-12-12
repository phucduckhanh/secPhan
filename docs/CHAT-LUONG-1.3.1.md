# Chất lượng secPhan1.3.1 — 13/12/2026

Phạm vi bản này: hiển thị, lịch chuẩn phiên và danh sách mã. Lõi sự kiện vào/thoát/TP của1.3.0 không đổi. [Bằng chứng và giới hạn nền1.3.0](CHAT-LUONG-1.3.0.md) được giữ trong gói cùng các tệp kiểm chứng, không lấy biên bản native cũ để xác nhận mã mới.

**Đã kiểm Pine gốc mã cuối5775c8c**, SHA256 `7d42106b566fab69187bbfd0fb7c4fdfc741a268914872e5c2113a45ad472827`, quan sát tới01:40:09 ngày13/12/2026: FPT1D, BTC15m, XAU45m. Cài đặt mặc định đúng; lưu bố cục rồi tải lại vẫn giữ1.3.1. [Biên bản và giới hạn](../kiem-thu/chi-bao/native-1.3.1.json). Ba mươi hai kiểm tra Python đạt. Đây là kiểm biên dịch/giao diện, không chứng nhận lợi nhuận tối ưu.

Kiểm tra tự động: kiểm biểu thức lịch qua đêm CN–T6, nghỉ6 phút Forex/66 phút kim loại, đầu/cuối phiên ngày/nghỉ tuần; các kiểm tra lõi1.3.0 tiếp tục chạy. Màu/nét/giá EMA, nhãn5 nến, năm khung và bản quyền phải kiểm bằng Pine gốc trước phát hành. Kết quả native chỉ hợp lệ khi SHA256 mã Pine khớp biên bản phiên bản này.

Qua kiểm giao diện, bảng dưới trái tách khỏi nhãn bên phải; dòng lịch sử ẩn khi không bật và T+2 chỉ hiện cho cổ phiếu VN. Chừa khoảng ở đáy cho logo nền tảng. Nhãn TP rút gọn dấu✓ khi TP gốc đã chạm; chi tiết giữ trong tooltip. Độ giãn nhãn dùng ATR và biên200 nến gần nhất, đầu nối vẫn chỉ đúng giá. Pine không đọc pixel/trục giá đang phóng, nên khi tự kéo giãn trục hoặc đổi cỡ chữ vẫn cần kiểm bố cục thực tế.

Lịch chuẩn tuần có nguồn trong [PHIEN-GIAO-DICH.md](PHIEN-GIAO-DICH.md), không chứa bộ lịch ngày lễ tự cập nhật. Mã ngoài danh mục báo chưa xác minh. Giờ từ `timenow` tại lần script chạy, không giả đồng hồ realtime lúc feed ngừng.

Nghiên cứu theo nhóm/mã và vào sớm tiếp tục riêng. User ưu tiên hiệu quả/bắt nhịp, cần đo cả biên thuận/nghịch, đảo sai và nhịp bỏ lỡ. Chưa có chứng cứ để gọi10/3 hoặc một tổ hợp1m là tối đa lợi nhuận. Cá nhân hoá chỉ được đưa vào sản phẩm khi có thuật toán thực và báo cáo phạm vi; mặc định bật theo yêu cầu nếu triển khai. Việt Nam chỉ dùng dữ liệu ngày hiện có; chưa tải intraday mới. Xuất CSV và tạo danh sách thứ hai trên TV Basic hiện bị chặn nâng cấp, không có CSV ngoại để kết luận ngoài mẫu đa thị trường.

## Khảo sát đảo chiều trên dữ liệu ngày VN hiện có

Đã chạy `nghien-cuu/dao_chieu_ngay_131.py`, không tải dữ liệu mới. Kiểm26 cổ phiếu, phát hiện355 bản ghi không thoả OHLC (mở/đóng ngoài biên hoặc giá không hợp lệ). Giữ nguyên tệp gốc, chỉ dùng đoạn liên tục hợp lệ sau lỗi gần nhất, làm nóng lại200 nến. VPL chỉ398 nến nên loại vì ngưỡng600; còn25 mã. Có hash/phạm vi riêng từng mã trong [daily-scope.json](kiem-chung-1.3.1/daily-scope.json).

Chia thời gian70% học/15% xác nhận/15% giữ lại theo từng mã, không cho cửa sổ20 phiên đi qua ranh giới. Giãn tín hiệu tối thiểu5 phiên trong mỗi ứng viên. Số dưới đây là **trung bình ngang các mã có mẫu**, không phải tỷ lệ trên tổng giao dịch hoặc lợi nhuận chiến lược. Thời đoạn giữa các mã/ứng viên khác nhau; không phải so sánh cặp trên cùng điểm vào.

| Tín hiệu BUY ứng viên | Mẫu giữ lại | Đúng hướng sau10 phiên | Biên thuận/bất lợi20 phiên (ATR) | Biến động đóng sau10 phiên (ATR) |
|---|---:|---:|---:|---:|
| Supertrend10/3 đổi tăng |107 /25 mã |36,65% |2,57 /2,48 |−0,21 |
| RSI14 hồi qua30 |109 /25 mã |65,64% |2,27 /1,80 |+0,29 |
| WaveTrend10/21 cắt tăng dưới−53 |101 /24 mã |61,04% |2,64 /1,86 |+0,46 |
| Mốc nền mỗi5 phiên |1698 /25 mã |45,49% |2,42 /2,56 |−0,09 |

RSI đúng hướng10 phiên ở ba phần lần lượt57,01%/73,66%/65,64%; WaveTrend57,32%/67,20%/61,04%. Đây là dấu hiệu đáng nghiên cứu cách bắt hồi sớm, không chứng minh tổ hợp mới tốt hơn đầy đủ hay tối đa lợi nhuận. ST10/2 giữ lại40,91%, ST10/4 27,51%; chỉ giảm hệ số chưa đủ giải quyết trễ. Nến engulfing đơn lẻ44,16%, EMA20 cắt lên41,57%, chưa hơn mốc nền theo thước đo này.

Tệp [daily-symbols.csv](kiem-chung-1.3.1/daily-symbols.csv) và [daily-sectors.csv](kiem-chung-1.3.1/daily-sectors.csv) tách theo mã/nhóm nghiên cứu; nhiều nhóm chỉ1–2 mã và mỗi mã chỉ vài tín hiệu nên chưa tự gán tham số tối ưu. Nhóm do gán tay để khảo sát, không phải phân ngành được chứng nhận. Chưa kiểm thay đổi doanh nghiệp/điều chỉnh giá, thiên lệch chọn mã, chồng lấn kết quả và chất lượng nguồn. Không đưa kết quả1D sang kết luận vào1m.

Hướng phát triển Cá nhân hoá: kiểm tiếp hồi RSI/WaveTrend kết hợp cấu trúc nến và khung nhỏ đã đóng; đo cả cảnh báo sớm thành công lẫn đảo giả, không chọn tín hiệu dựa vào việc ST sẽ xác nhận trong tương lai. Chưa triển khai mặc định mới từ vòng khảo sát này. Tập giữ lại đã được xem; vòng tinh chỉnh kế tiếp cần kỳ mới hoặc walk-forward lồng nhau.

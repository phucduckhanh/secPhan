# robPhan — đối chiếu OHLC TradingView cũ

Phạm vi trước mắt là 12 mã. Sau đó mở rộng theo 5 nhóm của secPhan gồm Vàng/bạc, Crypto, Cổ phiếu Mỹ + Chỉ số, Cổ phiếu VN và Ngoại tệ/CFD/khác. Cổ phiếu VN chưa nằm trong 12 mã này. Hồ sơ từng nhóm và từng mã cần kiểm chứng độc lập.

## Phương pháp

Đọc bản chụp Pine Logs TradingView cục bộ, giữ đúng provider/mã/khung. Nến trùng chỉ ghép khi OHLC và thời điểm đóng giống nhau. Có mã băm bản chụp trong báo cáo. Tính lại Supertrend 10/3, 14/2,5 và 20/4 bằng cùng thuật toán tham chiếu. Chờ 200 nến khởi động mỗi khung. Vào ở giá mở nến tiếp theo sau đảo chiều, SL cố định ban đầu, thoát khi đảo chiều hoặc chạm SL. Gap dùng giá mở bất lợi. Cổ phiếu BATS chỉ mua. Các mã còn lại cho phép bán giả định.

Chi phí khứ hồi giả định 10/20 bps. Chưa mô phỏng spread, swap, trượt giá, quy mô danh mục hoặc khớp lệnh Exness. Kết quả là mô phỏng OHLC, chưa phải kiểm thử EA trong MT5. Không tối ưu trên các đoạn chia thời gian. Giao dịch vượt biên đoạn bị loại.

## M15 và M45 trên cùng khoảng thời gian

Supertrend 10/3, phí 20 bps. Mỗi ô là số lệnh và tổng R. Khoảng giao nhau riêng cho từng mã.

| Mã TradingView | M15 | M45 |
|---|---:|---:|
| OANDA:XAUUSD | 11 / -4.81R | 3 / -1.24R |
| OANDA:XAGUSD | 11 / -5.14R | 3 / -1.56R |
| BINANCE:BTCUSDT | 4 / +3.67R | 4 / -1.91R |
| BINANCE:ETHUSDT | 10 / +1.46R | 3 / +0.03R |
| BINANCE:SOLUSDT | 8 / +1.09R | 2 / +1.61R |
| OANDA:EURUSD | 7 / -3.31R | 3 / -0.21R |
| OANDA:GBPUSD | 7 / -4.32R | 5 / -5.46R |
| OANDA:USDJPY | 7 / -8.14R | 3 / -3.19R |
| OANDA:SPX500USD | 11 / -1.95R | 1 / +1.12R |
| OANDA:NAS100USD | 11 / -4.42R | 1 / -0.05R |
| BATS:AAPL | 5 / -4.31R | 1 / -0.78R |
| BATS:NVDA | 5 / +1.35R | 1 / -1.43R |

## Khung dài và khung nhỏ

Báo cáo JSON có M15, M45, 1h, 4h, 1D, 1W theo ba bộ tham số, PF, kỳ vọng, sụt giảm và ba đoạn thời gian. Số liệu toàn khung có độ dài lịch sử khác nhau. So sánh công bằng hơn nằm ở `pairwise_vs_15`. Nhiều cửa sổ chỉ vài ngày và không đủ giao dịch khung dài. Tuần thường không có khoảng giao nhau sau khởi động. Không xếp hạng đầu tư từ các số đó.

So sánh M1/M5 chờ một nến và xác nhận cùng hướng trên cùng tín hiệu M15 chỉ có 5 cơ hội đủ dữ liệu trên cả 12 mã, mỗi mã tối đa 1. Đây là đo hướng sau 4 nến M15, không phải lợi nhuận thực thi. Chưa đủ để chọn lại M1 hay M5 từ dữ liệu TradingView này.

## Lọc hướng khung lớn cho lệnh M15

Chỉ dùng hướng của nến khung lớn đã đóng tại lúc M15 phát tín hiệu. Thoát vẫn theo M15 hoặc SL. Bảng dùng cùng khoảng dữ liệu trong từng dòng, phí 20 bps và Supertrend 10/3.

| Mã | Không lọc | Lọc 45m | Lọc 1h | Lọc 4h | Lọc 1D |
|---|---:|---:|---:|---:|---:|
| OANDA:EURUSD | 7 / -3.31R | 2 / -2.97R | 2 / -2.97R | 3 / +1.19R | 3 / +1.19R |
| BINANCE:ETHUSDT | 10 / +1.46R | 3 / -0.16R | 4 / +1.80R | 4 / +1.80R | 4 / +1.80R |
| BINANCE:BTCUSDT | 4 / +3.67R | 0 / +0.00R | 0 / +0.00R | 2 / +1.76R | 1 / +1.37R |
| OANDA:XAUUSD | 11 / -4.81R | 4 / -2.61R | 4 / -2.61R | 5 / -1.80R | 4 / -0.44R |

Khoảng so sánh từng bộ lọc có thể khác nhau do dữ liệu. Không chọn bộ lọc từ vài lệnh. Khung tuần không có đủ thời gian giao nhau sau khởi động.

## Kết luận

Giữ M15 cho robPhan demo và M1 xác nhận như cấu hình hiện tại trong khi thu thập thêm dữ liệu. Không có bằng chứng đủ để chuyển mặc định theo từng mã hoặc chuyển sang khung dài. M45, 1h, 4h, 1D và 1W dành cho nghiên cứu đầu tư riêng theo nhóm/mã. Cần lịch sử đồng nhất dài hơn, kiểm chứng ngoài mẫu và dữ liệu Exness thực trước khi thay đổi triển khai.

[Báo cáo chi tiết](../nghien-cuu-chung/doi-chieu/robphan-tv-frames-20261219.json) · [Mã nghiên cứu](scripts/research_tv_frames.py). Trong gói phát hành, báo cáo JSON nằm trong thư mục `reports/`. Bản chụp thô lưu cục bộ tại `forPhan/kiem-thu/native-captures-local` và không được phân phối trong repo.

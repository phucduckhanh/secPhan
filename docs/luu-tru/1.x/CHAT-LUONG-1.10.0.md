# Kiểm chứng secPhan 1.10.0

Trên nền 1.9.0 ([CHAT-LUONG-1.9.0.md](luu-tru/1.x/CHAT-LUONG-1.9.0.md)); mô hình mặc định tắt nên tín hiệu và hiển thị mặc định không đổi.

- Căn cứ chọn bộ mô hình: [KET-QUA-TV-DOT5.md](KET-QUA-TV-DOT5.md) (27 mô hình × 52 mã×khung, 2 cách chấm, so nền).
- Biên dịch trên TradingView: lần đầu vượt «too many tokens» (117.045 > 100.256) và «main body too long» → gom phần mô hình vào một hàm, hàng đợi mảng, vòng lặp chung cho bảng/hướng dẫn → biên dịch được.
- «Tất cả» trên OANDA:EURUSD 45m lúc đầu vượt giới hạn thời gian (Basic) → nhãn chỉ vẽ ở 300 nến cuối, chuỗi bảng chỉ dựng ở nến cuối → chạy được; dòng «Mô hình: Nhíp ↓ 2 nến trước · đúng 73/156 (47%) · TB +0.03R».
- «Theo nhóm» trên SPY 1D (nhóm Mỹ): «Marubozu ↓ 28 nến trước · đúng 19/41 (46%) · TB +0.13R».
- Script đã lưu của người dùng: dán, chép lại so khớp nguồn (121.888 ký tự, giống hệt), Save (bản 224), đổi tên «secPhan 1.10.0»; chart EURUSD 45m tự cập nhật, giữ cài đặt (Hiện lịch sử bật, mô hình tắt); bố cục đã lưu.
- Kiểm thử hợp đồng 51/51 OK.

Biên bản: [native-1.10.0.json](../kiem-thu/chi-bao/native-1.10.0.json).

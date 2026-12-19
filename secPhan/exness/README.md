# secPhan Exness

Chỉ báo **secPhan Exness 1.0.0** cho [Exness Terminal](https://my.exness.com/webtrading/), viết bằng Indie (ngôn ngữ chỉ báo tự viết của Exness Terminal, nền Python). Chỉ giữ 4 thứ: **BUY, SELL, SL, TP**. Mọi phần khác của secPhan TradingView đã bỏ cho gọn.

- Mã: [secPhan-exness.indie5](secPhan-exness.indie5).
- Học từ: secPhan v2.1.2 (Pine), lõi BUY/SELL/SL/TP.

## Cài vào Exness Terminal

Theo [hướng dẫn của Exness](https://get.exness.help/hc/en-us/articles/27261267831068-Custom-indicators-in-Exness-Terminal): chỉ có trên bản web, máy chủ Exness Platform hoặc MT5, tài khoản Standard, Standard Cent, Pro, Zero, Raw Spread và demo.

1. Đăng nhập Exness Terminal (web), mở biểu đồ.
2. Mở thẻ **Indicators**, chọn **Create new script**.
3. Xoá mã mẫu, dán toàn bộ nội dung `secPhan-exness.indie5`. Dòng đầu phải đúng `# indie:lang_version = 5`.
4. Áp vào biểu đồ, lưu lại để dùng cho mã khác.

## Hiển thị

| Thành phần | Màu | Ý nghĩa |
|---|---|---|
| Nhãn **BUY** dưới nến | xanh dương | Supertrend đổi lên ở nến đã đóng. Giá vào là giá đóng cửa nến đó. |
| Nhãn **SELL** trên nến | hồng | Supertrend đổi xuống ở nến đã đóng. |
| Đường **SL** | cam | Đường Supertrend, dời thuận chiều theo từng nến. Thoát khi nến đóng qua Supertrend, lúc đó có luôn tín hiệu chiều ngược. |
| Đường **TP** | tím chàm | Mục tiêu động, chỉ dời thuận chiều. |
| Nhãn giá bên phải nến cuối | | Lệnh hiện tại: giá BUY/SELL, SL và TP kèm % so với giá vào. Tắt được trong cài đặt. |

Cài đặt chỉ có 3 ô: **Supertrend: ATR** (mặc định 10), **Supertrend: hệ số** (mặc định 3), bật/tắt nhãn giá.

## Logic

Giống secPhan 2.1.2 trên TradingView khi tắt nến 1m, tắt lọc khung tham chiếu và tắt thoát theo khung nhỏ:

- **BUY/SELL:** Supertrend (ATR RMA) đổi chiều ở nến đã đóng, khi đã đủ dữ liệu ATR14 và Bollinger 20.
- **SL:** Supertrend của nến đã đóng.
- **TP:** lấy ứng viên từ pivot 5/5 đã xác nhận (12 mức gần nhất), Bollinger 20/2, đỉnh/đáy 52 nến và Fibonacci 1,272/1,618 tính từ đáy/đỉnh 20 nến trước lúc vào lệnh. Hai mức thuộc **hai họ công cụ khác nhau** cách nhau ≤ 0,5 ATR14 thì lấy trung bình. Không có thì lấy mức đơn cách giá ít nhất 1 ATR, hết ứng viên thì 3 ATR. Làm tròn theo bước giá. Tính lại mỗi nến đã đóng, chỉ nhận mức mới thuận chiều.
- **Không vẽ lại:** chỉ báo xử lý nến vừa đóng rồi vẽ lùi về đúng nến đó. Nến đang chạy không tạo tín hiệu, nên BUY/SELL xuất hiện ngay khi nến tín hiệu đóng và không mất đi sau đó.

## Khác bản TradingView

- Không có bảng thông tin, sao ★, nến 1m, hàng Xu hướng, Cá nhân hoá, EMA, vùng SL/TP, hỗ trợ/kháng cự, mô hình giá, lịch phiên.
- Mặc định 10/3 cho mọi mã. Bản TradingView mặc định bật Cá nhân hoá; muốn giống thì chỉnh tay: Crypto khung 45m dùng 10 / 2,5; chỉ số Mỹ khung 4h dùng 20 / 5. Các mức này đo trên dữ liệu TradingView (Binance, OANDA…), chưa đo trên giá Exness.
- Indie không gửi được cảnh báo từ trong mã. Muốn nhận báo, đặt cảnh báo của Exness Terminal lên marker BUY/SELL (nếu Terminal cho phép).
- Giá Exness (bid, CFD) có thể khác nguồn TradingView, nên tín hiệu có thể lệch vài nến so với chart TradingView cùng mã.

## Kiểm tra

`python3 secPhan/exness/kiem_tra.py` chạy chính tệp `.indie5` trong Python với phần mô phỏng thư viện `indie`, rồi so từng nến BUY/SELL/SL/TP với bản tham chiếu viết theo thứ tự Pine, trên BTCUSDT và ETHUSDT 45m (`du-lieu/binance/`). Phép kiểm xác nhận cách dịch logic, không thay cho việc nạp mã vào Exness Terminal: biên dịch và hiển thị thật phải kiểm trên Terminal.

Chỉ báo chỉ để phân tích kỹ thuật, không tính vốn, phí, swap hay lợi nhuận tài khoản.

## Lịch sử

### 1.0.0 — 19/12/2026

- Bản đầu: BUY, SELL, SL, TP theo lõi secPhan 2.1.2; nhãn giá lệnh hiện tại; không vẽ lại.
- Học từ: secPhan v2.1.2 — Supertrend đổi chiều ở nến đã đóng, SL theo Supertrend, TP hội tụ 2 họ công cụ chỉ dời thuận.

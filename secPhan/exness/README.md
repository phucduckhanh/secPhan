# secPhan mini (Exness Terminal)

Chỉ báo **secPhan mini 1.0.5** cho [Exness Terminal](https://my.exness.com/webtrading/), viết bằng Indie (ngôn ngữ chỉ báo tự viết của Exness Terminal, nền Python). Bản rút gọn của secPhan: chỉ vẽ **lệnh hiện tại** (mũi tên Mua/Bán, đường SL, đường TP) và đường **Supertrend**. Không giữ lịch sử lệnh.

- Mã: [secPhan-exness.indie5](secPhan-exness.indie5).
- Học từ: secPhan v2.1.2 (Pine), lõi BUY/SELL/SL/TP.

## Cài vào Exness Terminal

Theo [hướng dẫn của Exness](https://get.exness.help/hc/en-us/articles/27261267831068-Custom-indicators-in-Exness-Terminal): chỉ có trên bản web, máy chủ Exness Platform hoặc MT5, tài khoản Standard, Standard Cent, Pro, Zero, Raw Spread và demo.

1. Đăng nhập Exness Terminal (web), mở biểu đồ.
2. Mở thẻ **Indicators** (biểu tượng `{ }`), chọn **Create new script**.
3. Xoá mã mẫu, dán toàn bộ nội dung `secPhan-exness.indie5`, bấm **Thêm vào biểu đồ**, rồi **Lưu**.

**Khung thời gian:** Exness Terminal không cho chỉ báo tự viết chạy ở khung **45m** (khung tuỳ chỉnh), báo «Khung thời gian đã chọn không được hỗ trợ». Đã chạy được ở 15m và 1h (kiểm 19/12/2026 trên BTC).

## Hiển thị

| Thành phần | Màu | Ý nghĩa |
|---|---|---|
| BUY giá | xanh chanh #b6f36b | Mua khi Supertrend đổi lên ở nến đã đóng. |
| SELL giá | hồng đào #ffad85 | Bán khi Supertrend đổi xuống ở nến đã đóng. |
| SL | kem #f5e6c8 | Mức dừng lỗ. |
| TP | tím nhạt #b79af5 | Mục tiêu. |
| Đường Supertrend | xanh ngọc #35c5b2 khi tăng, xám xanh #8299a5 khi giảm | Cả nến đang chạy. Chỗ đổi màu là chỗ có lệnh mới. |

Mũi tên Mua/Bán khác màu mặc định của biểu đồ Exness;  Khung chữ đặt cách nến hiện tại 3 nến, nằm trên dòng kẻ, mũi tên góc dưới bám đúng giá (Exness không cho canh giữa khung); SL/TP sát giá vào lệnh dưới 0,75 ATR thì mũi tên gập ra xa cho khỏi che nhau. Đường dẫn nét liền mờ, Supertrend đậm khác màu nến. Giá in gọn kiểu Exness (47,053.09), số lẻ theo hệ số giá của mã. Cài đặt chỉ có **Supertrend: ATR** (10) và **hệ số** (3).

## Logic

Giống secPhan 2.1.2 trên TradingView khi tắt nến 1m, tắt lọc khung tham chiếu và tắt thoát theo khung nhỏ:

- **BUY/SELL:** Supertrend (ATR RMA) đổi chiều ở nến đã đóng, khi đã đủ dữ liệu ATR14 và Bollinger 20.
- **SL:** Supertrend của nến đã đóng; hình vẽ dùng Supertrend nến đang chạy khi cùng chiều lệnh.
- **TP:** lấy ứng viên từ pivot 5/5 đã xác nhận (12 mức gần nhất), Bollinger 20/2, đỉnh/đáy 52 nến và Fibonacci 1,272/1,618 tính từ đáy/đỉnh 20 nến trước lúc vào lệnh. Hai mức thuộc **hai họ công cụ khác nhau** cách nhau ≤ 0,5 ATR14 thì lấy trung bình. Không có thì lấy mức đơn cách giá ít nhất 1 ATR, hết ứng viên thì 3 ATR. Làm tròn theo bước giá. Tính lại mỗi nến đã đóng, chỉ nhận mức mới thuận chiều.
- **Không vẽ lại:** chỉ báo xử lý nến vừa đóng rồi vẽ lùi về đúng nến đó. Nến đang chạy không tạo tín hiệu (chỉ làm SL/TP trên hình chạy theo), nên BUY/SELL xuất hiện ngay khi nến tín hiệu đóng và không mất đi sau đó.

## Khác bản TradingView

- Không có lịch sử lệnh, bảng thông tin, sao ★, nến 1m, hàng Xu hướng, Cá nhân hoá, EMA, vùng SL/TP, hỗ trợ/kháng cự, mô hình giá, lịch phiên.
- Mặc định 10/3 cho mọi mã. Bản TradingView mặc định bật Cá nhân hoá; muốn giống thì chỉnh tay: Crypto khung 45m dùng 10 / 2,5; chỉ số Mỹ khung 4h dùng 20 / 5. Các mức này đo trên dữ liệu TradingView (Binance, OANDA…), chưa đo trên giá Exness.
- Indie không gửi được cảnh báo từ trong mã.
- Giá Exness (bid, CFD) có thể khác nguồn TradingView, nên tín hiệu có thể lệch vài nến so với chart TradingView cùng mã.

## Kiểm tra

`python3 secPhan/exness/kiem_tra.py` chạy chính tệp `.indie5` trong Python với phần mô phỏng thư viện `indie`, rồi so từng nến BUY/SELL/SL/TP với bản tham chiếu viết theo thứ tự Pine, trên BTCUSDT và ETHUSDT 45m (`du-lieu/binance/`). Phép kiểm xác nhận cách dịch logic, không thay cho việc nạp mã vào Exness Terminal: biên dịch và hiển thị thật phải kiểm trên Terminal.

Chỉ báo chỉ để phân tích kỹ thuật, không tính vốn, phí, swap hay lợi nhuận tài khoản.

## Lịch sử

### 1.0.4 — 19/12/2026

- Rút đường chỉ đến khung thông báo, bỏ phần kéo dài sau khung.

### 1.0.5 — 19/12/2026

- Đổi bảng màu nhãn và Supertrend, giảm độ đậm đường chỉ để dễ phân biệt với nến và Bollinger của Exness.

### 1.0.3 — 19/12/2026

- Đổi Supertrend tăng sang xanh ngọc, giảm sang xám xanh để tách khỏi màu nhãn.

### 1.0.2 — 19/12/2026

- Đặt khung chữ trên đường chỉ cách nến hiện tại 3 nến. Thêm ký hiệu mũi tên trên nhãn BUY/SELL, SL và TP.

### 1.0.4 — 19/12/2026

- Rút đường chỉ đến khung thông báo, bỏ phần kéo dài sau khung.

### 1.0.5 — 19/12/2026

- Đổi bảng màu nhãn và Supertrend, giảm độ đậm đường chỉ để dễ phân biệt với nến và Bollinger của Exness.

### 1.0.3 — 19/12/2026

- Đổi Supertrend tăng sang xanh ngọc, giảm sang xám xanh để tách khỏi màu nhãn.

### 1.0.2 — 19/12/2026

- Đưa khung chữ lên phía trên đường chỉ, cách nến hiện tại 3 nến. Dùng độ lệch hiển thị theo ATR để giữ khung phía trên khi thay đổi tỷ lệ chart. Đường giá và công thức tín hiệu giữ nguyên.

### 1.0.1 — 19/12/2026

- Đổi SELL và đường dẫn sang cam đỏ để phân biệt với TP tím. Giữ nguyên công thức.

### 1.0.0 — 19/12/2026

- Bản đầu, đã chạy trên Exness Terminal (BTC 15m, 1h): mũi tên Mua/Bán, SL, TP của lệnh hiện tại, đường Supertrend; không giữ lịch sử, không vẽ lại.
- Học từ: secPhan v2.1.2 — Supertrend đổi chiều ở nến đã đóng, SL theo Supertrend, TP hội tụ 2 họ công cụ chỉ dời thuận.

## Ghi chú Indie trên Exness (đo 19/12/2026)

- `info.price_precision` là hệ số giá (100 = 2 số lẻ), không phải số chữ số.
- `callout_position` chỉ có TOP_LEFT, TOP_RIGHT, BOTTOM_LEFT, BOTTOM_RIGHT; cỡ `@plot.marker` 1–7.
- Lỗi trong phần vẽ có thể làm mất nhãn mà không báo lỗi; kiểm hình sau mỗi lần sửa.

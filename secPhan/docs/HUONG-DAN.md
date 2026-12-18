# Hướng dẫn đầy đủ secPhan 2.1.2

**Phiên bản 2.1.2 · cập nhật 18/12/2026.** Chỉ báo TradingView (Pine v6) phân tích kỹ thuật độc lập của @phucduckhanh. Tài liệu này được phát hành kèm mỗi bản dưới dạng PDF (`secPhan-huong-dan-X.Y.Z.pdf`), nội dung khớp đúng bản đó. Bản sau sẽ cập nhật cùng các chỗ sửa.

> secPhan **không** đặt lệnh, **không** tính vốn, phí, đòn bẩy hay lợi nhuận tiền. Mọi con số «tốt/kém» trong tài liệu là **% thay đổi giá theo chiều tín hiệu** đo trên dữ liệu TradingView trong quá khứ. Đây là thông tin kỹ thuật để tham khảo, không phải lời khuyên đầu tư và không bảo đảm kết quả tương lai.

## Mục lục

1. Cài đặt và cập nhật
2. Bắt đầu nhanh: cấu hình khuyên dùng
3. Bản chất: secPhan dùng công cụ nào, quyết định ra sao
4. Đọc bảng thông tin từng dòng
5. Đọc trên chart: nhãn, vùng, mũi tên
6. Từng lựa chọn trong menu: đổi thì sao, lợi và hại
7. Mặc định đã tốt nhất chưa: kết quả các đợt đo
8. Dùng theo loại mã và khung để có kết quả tốt nhất
9. Giới hạn và lưu ý
10. Nguồn số liệu, lịch sử bản

---

## 1. Cài đặt và cập nhật

1. Tải mã `secPhan.pine` từ Release `v2.1.2` trên GitHub (kho riêng tư phucduckhanh/secPhan) hoặc mở script đã lưu trên TradingView (tên «secPhan X.Y.Z» theo bản đang dùng, mỗi bản dán đè và đổi tên).
2. TradingView → **Pine Editor** → tạo indicator mới (hoặc mở script đã lưu) → dán toàn bộ mã → **Save** → **Add to chart**.
3. Không Publish. Gói Basic chỉ lưu 1 script: cập nhật bản mới bằng cách dán đè lên script đã lưu rồi Save.
4. Sau khi cập nhật, kiểm lại các lựa chọn bạn đã đổi tay (vd «Hiện lịch sử»), vì TradingView giữ giá trị cũ của từng ô.
5. Dùng biểu đồ nến chuẩn (Candles). Heikin Ashi, Renko… làm sai giá tín hiệu.

## 2. Bắt đầu nhanh: cấu hình khuyên dùng

Giữ **toàn bộ mặc định**. Đó là cấu hình đã đo tốt nhất trong các lựa chọn có sẵn (mục 7). Sau đó:

1. Mở đúng mã và nguồn (vd OANDA:XAUUSD, BINANCE:BTCUSDT, BATS:NVDA, HOSE:FPT). Kiểm dòng **Loại** trên bảng (rê chuột vào để xem sàn:mã và loại volume).
2. Chọn khung xem theo loại (mục 8): Ngoại tệ 15m/45m, Vàng/bạc 15m–4h, Crypto 15m/45m/1D, Mỹ 4h/1D, Cổ phiếu VN 1D.
3. Đọc theo thứ tự: **Supertrend → Lệnh → SL → TP → Trạng thái → Tín hiệu**.
4. Chờ nhãn **BUY/SELL** xuất hiện ở nến đã đóng. Đặt dừng lỗ ở mức SL, theo dõi TP, thoát khi có nhãn **THOÁT**.
5. Bật **Hiện lịch sử** để xem các lệnh đã qua trên chính mã và khung đang xem, trước khi tin vào tín hiệu.

---

## 3. Bản chất: secPhan dùng công cụ nào, quyết định ra sao

### 3.1 Lõi quyết định: Supertrend

- **Supertrend** = (High + Low)/2 ± hệ số × ATR(n), ATR tính kiểu Wilder. Hướng đổi khi **giá đóng** vượt dải đối diện.
- **BUY** khi Supertrend của nến khung xem **đã đóng** đổi sang tăng; **SELL** khi đổi sang giảm (cổ phiếu cơ sở chỉ BUY/THOÁT).
- **SL** = đường Supertrend lúc đó; cập nhật theo từng nến (bậc thang), chỉ dời theo chiều có lợi.
- Tham số: mặc định ATR 10, hệ số 3. Bốn mã có hồ sơ riêng (mục 3.8).
- Vì sao chọn Supertrend làm lõi: đợt 3 đo các công cụ đơn (RSI, Stochastic, CCI, WaveTrend, MACD, phân kỳ…) trên 5 loại mã đều quanh 50% đúng hướng sau 10 nến; không công cụ nào vượt rõ ổn định. Supertrend cho điểm vào/ra rõ ràng, có sẵn mức dừng lỗ, nên giữ làm lõi; các công cụ khác chỉ để xác nhận và tham khảo.

### 3.2 Thoát lệnh: khung xem hay khung nhỏ hơn 1 bậc (mặc định «Theo mã → loại»)

Có hai cách thoát:

- **Theo khung xem:** thoát khi Supertrend khung đang xem đảo chiều. Giữ được nhịp dài, nhưng trả lại nhiều lời khi đảo.
- **Nhỏ hơn 1 bậc:** dãy bậc 1m → 5m → 15m → 45m → 1h → 4h → 1D (vd xem 45m thì thoát theo 15m). Thoát khi **2 nến khung nhỏ đã đóng** cùng đảo chiều và nến xác nhận **còn lời**. Chốt sớm hơn, tăng % lệnh dương, nhưng có thể cắt nhịp dài.

Mặc định (từ 2.0.0) chọn cách thoát theo 2 bậc:

1. **Theo mã:** mã đã đo riêng trên TradingView, đủ ≥ 30 lệnh và cách thoát thắng ở **cả hai nửa thời gian**, dùng cách thắng của chính mã đó ở khung đó.
2. **Theo loại:** mã khác dùng quy tắc của loại × khung.

Quy tắc theo loại × khung (đợt 7: 40 mã × 4 khung trên TradingView; «nhỏ» = nhỏ hơn 1 bậc, «xem» = khung xem):

| Loại | ≤ 15m | 45m | 1h–4h | 1D trở lên | Căn cứ |
|---|---|---|---|---|---|
| Ngoại tệ/CFD | nhỏ | nhỏ | nhỏ | nhỏ | 7/8, 7/8, 6/8 mã thoát nhỏ tốt hơn ở 15m, 4h, 1D; 45m chưa rõ (4/8) giữ đợt 6 |
| Vàng/bạc | nhỏ | xem | xem | xem | 15m: 3/4 mã nhỏ tốt hơn; 45m 3/4, 4h 4/4, 1D 3/4 mã khung xem tốt hơn |
| Crypto | xem | nhỏ | nhỏ | xem | 15m 6/8, 1D 7/8 khung xem tốt hơn; 4h 6/8 nhỏ tốt hơn; 45m chưa rõ giữ đợt 6 |
| Mỹ + Chỉ số | nhỏ | xem | xem | xem | 15m 6/8 nhỏ tốt hơn; 4h 6/8, 1D 7/8 khung xem; 45m chưa rõ giữ đợt 6 |
| Cổ phiếu VN | nhỏ | xem | xem | xem | 1D 7/8 khung xem tốt hơn; khung trong ngày TV Basic không có (HOSE chỉ 1D), giữ đợt 6 |

**Theo mã:** 56 cặp mã × khung đủ điều kiện (≥ 30 lệnh, thắng cả hai nửa thời gian). 49 cặp trùng quy tắc loại; 7 cặp khác loại nên dùng kết quả riêng: OANDA:AUDUSD 45m (khung xem), OANDA:USDCAD 4h (khung xem), BINANCE:ETHUSDT 15m (nhỏ), ETHUSDT 45m (khung xem), BNBUSDT 45m (khung xem), BATS:AMZN 4h (nhỏ), BATS:TSLA 15m (khung xem). Khoá mã là đúng «sàn:mã» trên TV (vd OANDA:XAUUSD khác TVC:GOLD); mã cùng tên ở sàn khác đi theo loại. Bảng đầy đủ: docs/KET-QUA-TV-DOT7.md.

Dòng **Tín hiệu** trên bảng ghi rõ đang áp dụng gì, vd OANDA:GBPUSD «15m · thoát 5m · theo mã: đo nhỏ hơn 1 bậc +2.9% / khung xem +1.3%» hoặc «1D · theo khung xem · theo loại Crypto: 1/8 mã thoát nhỏ hơn 1 bậc tốt hơn». Mã có hồ sơ Cá nhân hoá và 2 ô Supertrend theo loại (Mỹ + Chỉ số 4h, Crypto 45m, từ 2.1.0) luôn thoát theo khung xem (được đo theo cách đó), kể cả khi đợt 7 có quy tắc theo mã khác. Đợt 10 (2.1.2) đo lại riêng 2 ô này: thoát theo khung xem tốt hơn quy tắc đợt 7 (Crypto 45m chưa hơn ở cả hai nửa; Mỹ 4h khung xem thắng 8/8 mã).

### 3.3 Mục tiêu TP động, chia 5 phần

- Ứng viên: pivot 5/5 đã xác nhận, Bollinger 20/2, đỉnh/đáy 52 nến, Fibonacci 1,272/1,618. Hai họ công cụ khác nhau gần nhau (≤ 0,5 ATR) mới gọi là **hội tụ**. Thiếu mức thì dùng ATR dự phòng.
- TP chỉ dời theo chiều có lợi; giữ dấu **TP gốc** và việc đã chạm.
- Vùng từ giá vào tới TP chia **5 phần** đậm → nhạt. «Đạt k/5» = giá đã đi được k phần quãng đường tới TP gốc. Không phải xác suất thắng.
- Chạm TP **không** tự thoát: secPhan vẫn giữ lệnh theo Supertrend/khung nhỏ; người dùng tự quyết chốt một phần.

### 3.4 Số ★ (1–5): số xác nhận cùng chiều

1 ★ nền (Supertrend đổi chiều) + 1 ★ mỗi điều kiện: động lượng Squeeze cùng chiều, khối lượng ≥ MA20, giá cùng phía EMA50/200, khung tham chiếu cùng chiều. Đợt 3 đo: **nhiều ★ không làm tỉ lệ đúng tăng đều**. ★ là số xác nhận để tham khảo, không phải độ tin cậy.

### 3.5 EMA50/200, động lượng, khối lượng

- EMA50/200: hướng lớn và độ co giãn (co có thể là đi ngang). Không là điều kiện vào.
- ADX14 (2.1.2, dòng EMA50/200 khi chọn «Đầy đủ tiêu chí»): độ mạnh xu hướng của khung xem, ≥ 25 xu hướng rõ, < 20 đi ngang. Chỉ bối cảnh, không là điều kiện vào: đợt 8 đo lọc ADX > 20 bỏ khoảng một nửa lệnh và mất phần lớn lời.
- Động lượng Squeeze (M) và V = Volume/MA20: dùng để **hoãn thoát sớm khi còn khoẻ** (lựa chọn «Hoãn thoát sớm…», mặc định bật). Forex/CFD chỉ có volume tick.

### 3.6 Điểm RSI / WaveTrend tham khảo

RSI 14 thoát vùng 30/70 hoặc WaveTrend 10/21 cắt ở vùng cực trị → chấm nhỏ trên chart, không phải lệnh. Tự động **tắt cho Cổ phiếu VN** vì đợt 3 đo các tín hiệu đảo chiều quá mua/quá bán ở VN chỉ đúng 41–45% (giá VN hay đi tiếp theo đà).

### 3.7 Nhiều khung: hàng Xu hướng và Tham chiếu

- **Xu hướng:** 7 ô rộng đều, tự chọn (mặc định 1m/5m/15m/45m/4h/1D bật, 1W tắt), xếp nhỏ → lớn; mỗi ô là Supertrend nến đã đóng của khung đó (↑ xanh tăng, ↓ đỏ giảm), ô khung đang xem có nền khác. Chỉ để xem, trừ khi bật «Khung nhỏ cùng đảo».
- **Tham chiếu:** khung lớn theo loại (Crypto 4h; Vàng/Ngoại tệ 3h; cổ phiếu/chỉ số 1D; khung xem > 1h dùng 1D, từ 1D dùng 1W), ô hiện khung + mũi tên. Mặc định «Chỉ xem»; bật «Lọc vào theo khung tham chiếu» thì chỉ vào lệnh cùng chiều.

### 3.8 Cá nhân hoá (4 hồ sơ Supertrend riêng + 2 ô theo loại)

| Nguồn/mã | Khung | ATR / hệ số |
|---|---|---|
| OANDA:XAUUSD | 45m | 14 / 2 |
| OANDA:XAGUSD | 45m | 7 / 3 |
| BINANCE:ETHUSDT | 45m | 14 / 2 |
| BATS:COST | 1D | 14 / 2 |

Chỉ áp khi đúng nguồn, khung, phiên thường, biểu đồ chuẩn và không bật lọc/1m. Đợt 6: tắt Cá nhân hoá **kém hơn ở 3/3 hồ sơ** đo được.

**Theo loại × khung (2.1.0, đợt 9):** mã không có hồ sơ riêng dùng Supertrend theo loại ở 2 ô thắng ngoài mẫu: **Mỹ + Chỉ số 4h 20/5**, **Crypto 45m 10/2,5** (chọn ở nửa đầu dữ liệu, kiểm ở nửa sau: hơn 10/3 ở 6/8 mã). Mọi ô khác giữ 10/3 vì bộ tốt nhất quá khứ thường tụt ở nửa sau. Cùng điều kiện áp dụng như hồ sơ riêng; thoát theo khung xem. Chi tiết docs/KET-QUA-TV-DOT9.md.

### 3.9 Mô hình giá và mô hình nến (mặc định tắt)

27 mô hình: 11 mô hình giá (cờ, đỉnh/đáy đôi, vai-đầu-vai, tam giác, nêm, chữ nhật), 5 harmonic (AB=CD, Gartley, Dơi, Bướm, Cua), 11 mô hình nến (nhấn chìm, harami, búa, sao băng, doji, sao mai/hôm, ba lính/ba quạ, marubozu…). Đợt 5 đo 52 mã×khung: **mô hình nến ngang nền** ở mọi loại; **mô hình giá có lợi thế nhỏ** (+3…+10 điểm), tốt hơn ở 1D. «Theo loại» chỉ hiện mô hình đã vượt nền ở loại mã đó. Mô hình không đổi BUY/SELL/SL/TP.

Danh sách «Theo loại» (đợt 5): Vàng/bạc: tam giác tăng, ba lính/ba quạ. Crypto: đỉnh đôi, tam giác cân, nêm tăng, Gartley. Mỹ + Chỉ số: cờ, đáy đôi, vai-đầu-vai ngược, tam giác cân, nêm giảm, chữ nhật, marubozu. Cổ phiếu VN: cờ, tam giác giảm, tam giác cân, harami, marubozu. Ngoại tệ/CFD: Bướm. Tỉ lệ đúng đo ngay trên chart theo 2 cách: (1) giá sau «số nến đo kết quả» đi đúng chiều; (2) chạm mục tiêu trước điểm sai, kết quả trung bình theo R.

### 3.10 Giờ biến động, giờ sàn, T+2

- **Giờ biến động:** giờ VN có biên độ nến lớn theo loại (đo đợt 3): Ngoại tệ 20–22h, 14–16h; Vàng 20–22h, 8–9h; Crypto 20–22h; Mỹ 21:30 (mở phiên). Dòng thứ hai ghi «lúc này bằng 90% mức trung bình ngày»; ô màu cam khi từ 130% trở lên.
- **Giờ sàn / Lịch phiên:** ghi theo **giờ Việt Nam** (vd «16:25 VN · đang mở phiên»; Vàng «Mở 06:05 → 04:59 hôm sau, T2–T7 (giờ VN) · nghỉ ~1 giờ/ngày», giờ tự đổi theo giờ hè Mỹ). Giờ gốc của sàn nằm trong tooltip. Chưa gồm ngày lễ.
- **T+2 (VN):** đếm ngày có dữ liệu từ BUY; dự kiến, phải kiểm tại công ty chứng khoán.

---

## 4. Đọc bảng thông tin từng dòng

Rê chuột **cột trái** để xem ý nghĩa/công thức, **cột phải** để xem số liệu và tiêu chí.

| Dòng | Nội dung | Cách dùng |
|---|---|---|
| Tiêu đề | «secPhan v2.1.2» · «MÃ · khung» | Kiểm đúng bản và khung |
| Xu hướng | Supertrend từng khung bật (↑/↓) | Nhiều khung nhỏ cùng chiều lệnh = nhịp khoẻ; khung nhỏ ngược = cẩn thận |
| Loại | 1 trong 5 loại (như 3.5.0), «riêng TV» nếu có hồ sơ; rê chuột xem sàn:mã | Loại quyết định tham chiếu, cách thoát mặc định |
| Supertrend | ↑ TĂNG/↓ GIẢM · giá Supertrend | Đóng nến qua mức này là đảo chiều |
| Lệnh | BUY/SELL giá vào · ★ | Giá đóng nến tín hiệu, không phải giá khớp |
| SL | Mức Supertrend · % so với giá vào · «tạm» | Mức dừng lỗ kỹ thuật, cập nhật mỗi nến |
| TP | Mục tiêu · % · đạt k/5 gốc | Mục tiêu kỹ thuật; chạm không tự thoát |
| Trạng thái | Giữ / tiếp cận / chạm TP / «đang âm x%» / «khung nhỏ ngược» | Âm hoặc khung nhỏ ngược: theo dõi sát |
| Tín hiệu | Dòng 1: khung vào · khung thoát; dòng 2: theo mã/loại và số đo | Cho biết lệnh sẽ thoát theo khung nào |
| Tham chiếu | Khung lớn + mũi tên · Chỉ xem/Lọc | Cùng chiều lệnh = thuận xu hướng lớn |
| Lịch sử | Số lệnh · % TB (khi bật) | Rê để xem từng lệnh |
| T+2 | Cổ phiếu VN | Dự kiến |
| Giờ sàn / Lịch phiên | Giờ VN, đang mở/nghỉ phiên, lịch theo giờ VN | Tránh tín hiệu ngoài phiên/thanh khoản thấp |
| Giờ biến động | Giờ mạnh trong ngày (giờ VN) · lúc này bằng x% trung bình ngày | Giờ mạnh: tín hiệu đi nhanh, trượt giá nhiều |
| EMA, Động lượng, Biên còn, Kịch bản | Khi chọn «Đầy đủ tiêu chí» | Bối cảnh, không phải điều kiện vào |
| Mô hình | Mô hình gần nhất, % đúng trên chart | Khi bật Mô hình |

## 5. Đọc trên chart

- **Nhãn BUY/SELL** ở nến tín hiệu; nhãn **THOÁT** ở nến thoát kèm % thay đổi giá. Nhãn đặt sát nến, không chèn nến.
- **Cột khuyến nghị bên phải:** SL (cam), BUY/SELL (giá vào), TP (tím) đúng giá, mũi tên ngang cách nến cuối 1 nến.
- **Vùng SL/TP** từ nến tín hiệu tới nến cuối; vùng mục tiêu 5 phần đậm → nhạt; vạch chấm ở mỗi mức.
- **SL/TP tạm** (nét đứt, khi bật): theo giá trong nến đang chạy, chưa chính thức.
- **Chấm RSI/WaveTrend:** điểm tham khảo, không phải lệnh.
- **Dòng bản quyền** tím trên phải; rê để xem liên hệ.

---

## 6. Từng lựa chọn trong menu

Ký hiệu: **(MĐ)** = mặc định. Số đo lấy từ các đợt TV (mục 7).

### 6.1 Tín hiệu chính

| Lựa chọn | MĐ | Nếu đổi | Lợi | Hại / số đo |
|---|---|---|---|---|
| Cá nhân hoá (khảo sát TV) | Bật | Tắt: 4 mã có hồ sơ dùng ATR10/3 | Thử tham số tay | Đợt 6: tắt kém hơn 3/3 hồ sơ |
| 1m cho BUY / SELL | Tắt | Vào khi Supertrend 1m đảo cùng chiều khung xem | Vào sớm hơn | Đợt 4, 6: % lệnh dương giảm ở Ngoại tệ, Vàng, Crypto |
| 1m cho thoát | Tắt | Thoát theo Supertrend 1m | Chốt rất sớm, % dương cao | Đợt 7 (Vàng/bạc, Mỹ 15m/45m): tốt hơn khung xem ở 15/24 cặp nhưng chỉ 6 cặp tốt ở cả hai nửa; TV Basic chỉ có vài tuần nến 1m nên nửa đầu ở 45m không đổi. Chưa đủ để thành mặc định |
| Lọc vào theo khung tham chiếu | Tắt | Chỉ vào cùng chiều khung lớn | Hệ số lời/lỗ tăng ở mọi loại (đợt 6: 1,09→1,35 … 2,34→4,05) | Chỉ còn ~40% số lệnh, tổng % thấp hơn ở đa số mã. Hợp với ai muốn ít lệnh, chất lượng cao |
| Loại mã | Tự động | Chọn tay 1 trong 5 loại | Sửa khi nhận diện sai | Đổi tham chiếu, cách thoát, chiều |
| Chiều tín hiệu | Theo sản phẩm | Cả hai / Chỉ BUY / Chỉ SELL | Phân tích SELL cổ phiếu | Đợt 6: «Cả hai» cho cổ phiếu kém hơn (Mỹ 12/16, VN 3/4) |
| Khung tham chiếu | Theo mã | Chọn tay | Theo thói quen riêng | Chưa đo |

### 6.2 Thoát lệnh

| Lựa chọn | MĐ | Nếu đổi | Lợi | Hại / số đo |
|---|---|---|---|---|
| Thoát theo khung nhỏ | Theo mã → loại | «Tắt — theo khung xem» | Giữ nhịp dài | Đợt 6: Ngoại tệ kém 10/12, % dương 55% → 36% |
| | | «Tự động: nhỏ hơn 1 bậc» mọi mã | Chốt sớm, % dương cao | Đợt 6: Vàng kém 6/8, Mỹ 9/16, VN 3/4 |
| | | Khung cố định (1, 5, 15…) | Theo ý riêng | Chưa đo |
| Khung nhỏ cùng đảo ngược lệnh | Tắt | «Chỉ cảnh báo»: báo khi ≥ 2 khung nhỏ cùng ngược | Biết sớm | Không đổi lệnh |
| | | «Thoát sớm (cả khi lỗ)» | Cắt lỗ sớm | Đợt 6: Ngoại tệ kém 10/12, Crypto 9/12. Đợt 7 (8 cổ phiếu VN 1D): tốt hơn 5/8 nhưng chỉ ở nửa sau (nửa đầu không đổi), VIC/SSI/TCB kém rõ. Giữ Tắt |
| Hoãn thoát sớm khi còn khoẻ | Bật | Tắt | — | Đợt 6: gần như không đổi |
| Vùng tiếp cận TP (ATR) | 0,1 | Lớn hơn: báo «tiếp cận» sớm | — | Chỉ hiển thị |

### 6.3 Hàng Xu hướng

7 ô: tích bật/tắt và chọn khung. MĐ 1m/5m/15m/45m/4h/1D bật, ô 7 (1W) tắt. Bật nhiều ô tăng thời gian tính (gói Basic có giới hạn thời gian). Ô chỉ để xem, trừ khi bật «Khung nhỏ cùng đảo».

### 6.4 Thông số

Supertrend ATR 10, hệ số 3 (MĐ). Hệ số nhỏ → nhạy hơn, nhiều tín hiệu nhiễu; lớn → ít tín hiệu, trễ hơn. Chỉ có tác dụng khi mã không có hồ sơ riêng/theo loại hoặc tắt Cá nhân hoá.

### 6.5 Hiển thị

| Lựa chọn | MĐ | Ghi chú |
|---|---|---|
| Khuyến nghị hiện tại | Bật | Cột SL/BUY/SELL/TP bên phải |
| Giá Supertrend ở trục phải | Bật | |
| EMA 50/200 · giá ở trục phải | Bật · Bật | |
| Vùng SL/TP theo từng nến | Bật | |
| SL/TP tạm theo giá trong nến | Tắt | Nét đứt, chưa chính thức |
| Giá BUY/SELL/SL/TP ở trục phải | Tắt | |
| Hiện lịch sử | Tắt | Bật để xem lệnh đã qua; nạp thêm nến, chậm hơn. Không đổi tín hiệu |
| Điểm RSI/WaveTrend | Tự động | Tắt cho Cổ phiếu VN |
| Giờ biến động | Bật | |
| Vùng hỗ trợ/kháng cự | Tắt | Ngắn/Trung/Dài hạn |
| T+2 (VN) | Bật | |
| Bảng hướng dẫn | Tắt | 4 trang tóm tắt tài liệu này |
| Nội dung bảng thông tin | Gọn | «Đầy đủ tiêu chí» thêm EMA, động lượng, biên còn, kịch bản |
| Vị trí, độ rộng, cỡ chữ, độ trong nền (90%) | | Nền trong để không che nến. Độ rộng 0 (tự động): ô Xu hướng co/giãn theo cỡ chữ (2.1.2) |

### 6.6 Mô hình

| Lựa chọn | MĐ | Ghi chú |
|---|---|---|
| Mô hình giá và mô hình nến | Tắt | Bật để vẽ nhãn mô hình (300 nến cuối) |
| Mô hình hiện | Theo loại | Chỉ mô hình vượt nền ở loại mã (đợt 5); «Tất cả» xem đủ 27 |
| Số nến mỗi bên đỉnh/đáy · sai số Fibonacci · số nến đo | 5 · 8% · 10 | Thông số nhận diện và chấm |

---

## 7. Mặc định đã tốt nhất chưa: kết quả các đợt đo

Tất cả đo trên TradingView, đúng nguồn của từng mã, 2.500 nến mỗi mã×khung (giới hạn gói Basic). Thước đo: % lệnh dương, tổng % thay đổi giá, hệ số lời/lỗ (tổng % lệnh dương / tổng % lệnh âm). Không vốn/phí.

| Đợt | Ngày | Đo gì | Kết luận áp dụng |
|---|---|---|---|
| 3 | 16/12 | 16 mã, công cụ đơn, hội tụ, ★, giờ biến động | Công cụ đơn ~50%; ★ không là xác suất; giờ biến động theo loại → dòng Giờ biến động (1.6.0) |
| 4 | 17/12 | 12 mã 45m: 1m vào, thoát nhỏ hơn 1 bậc, thoát sớm | Thoát nhỏ hơn 1 bậc tăng % dương mọi mã; tốt ở Ngoại tệ/Crypto → thoát theo loại (1.8.0, khi đó gọi là «Theo nhóm») |
| 5 | 17/12 | 52 mã×khung, 27 mô hình | Nến ngang nền, giá lợi thế nhỏ → «Mô hình hiện: Theo loại» (1.10.0) |
| 6 | 17/12 | 383 lượt, mọi lựa chọn của 1.10.0 | Mặc định 1.10.0 tốt nhất; đề xuất Crypto 1D theo khung xem, 15m nhỏ hơn 1 bậc |
| 7 | 17/12 | 272 lượt: 40 mã (8 Ngoại tệ, 4 Vàng/bạc, 8 Crypto, 8 Mỹ, 8 VN) × 15m/45m/4h/1D; khung xem vs nhỏ hơn 1 bậc, 1m cho thoát, thoát sớm VN | Mặc định thoát «Theo mã → loại» (2.0.0): 56 cặp mã đủ mẫu dùng kết quả riêng, còn lại theo loại × khung. 1m cho thoát và thoát sớm VN giữ Tắt |
| 8 | 18/12 | 19 lượt, 40 mã × 4 khung: 10 bộ lọc vào lệnh (ADX, EMA200, RSI, CCI, Stoch, điểm E, khối lượng, Choppiness, Supertrend 10/4, 14/2) | Chỉ 10/190 phép thử đạt, không thành quy luật → giữ phần vào như 2.0.0 |
| 9 | 18/12 | 17 lượt, 28 bộ Supertrend × 40 mã × 4 khung, chọn nửa đầu, kiểm nửa sau | Mỹ + Chỉ số 4h 20/5, Crypto 45m 10/2,5 (2.1.0); còn lại 10/3 |
| 10 | 18/12 | 48 lượt, 2 ô theo loại × 8 mã: thoát khung xem / nhỏ hơn 1 bậc / 2.0.0 | Giữ thoát theo khung xem (2.1.2) |

**Kết luận (2.0.0, bổ sung đợt 8–9 ở 2.1.0):** mọi mặc định là lựa chọn tốt nhất trong các phương án đã đo. Những lựa chọn khác có ích trong tình huống riêng (lọc tham chiếu khi muốn ít lệnh; 1m cho thoát khi giao dịch rất ngắn) nhưng không thắng mặc định ở đa số mã. Giới hạn: 2.500 nến mỗi mã×khung (vài tuần ở 15m, vài năm ở 1D), chưa có đoạn ngoài mẫu mới.

## 8. Dùng theo loại mã và khung để có kết quả tốt nhất

«Tốt nhất» ở đây là theo số đo: tổng % thay đổi giá dương ở mọi mã đo, % lệnh dương và hệ số lời/lỗ cao.

Theo số đo đợt 7 với mặc định 2.0.0 (thoát theo mã → loại):

| Loại | Khung cho kết quả tốt nhất | Số mã tổng % dương | Ghi chú |
|---|---|---|---|
| Vàng/bạc | 4h, 1D, 15m | 4/4 ở 15m, 4h, 1D | 4h hệ số lời/lỗ TB 2,0; 45m kém nhất (% dương TB 31%) |
| Crypto | 1D, 45m, 15m | 8/8 ở 1D, 7/8 ở 45m và 15m | 4h kém (1/8 dương): tránh dùng 4h cho Crypto |
| Mỹ + Chỉ số | 1D, 4h | 8/8 ở 1D và 4h | 15m, 45m chỉ 3/8 dương: không nên giao dịch khung nhỏ |
| Cổ phiếu VN | 1D | 8/8 | Hệ số lời/lỗ TB 2,5; TV Basic chỉ có 1D |
| Ngoại tệ/CFD | 4h, 15m | 5/8 ở 4h, 4/8 ở 15m | Cặp tiền dao động hẹp: lợi thế nhỏ ở mọi khung, nên dùng kèm lọc tham chiếu |

Tóm lại: cổ phiếu (Mỹ, VN) và Crypto dùng tốt nhất ở 1D; Vàng/bạc ở 4h–1D; Ngoại tệ lợi thế nhỏ, cần chọn lọc. Số liệu chỉ là % thay đổi giá theo chiều tín hiệu trong 2.500 nến gần nhất, không tính phí, không phải cam kết lợi nhuận.

**Quy trình dùng tín hiệu:**

1. Chọn mã và khung theo bảng trên. Bật «Hiện lịch sử» để xem lệnh đã qua của đúng mã×khung đó.
2. Vào khi có nhãn BUY/SELL (nến đã đóng). Ưu tiên khi Tham chiếu cùng chiều và khung nhỏ không ngược.
3. Đặt dừng lỗ tại SL; dời theo SL mỗi nến.
4. Theo dõi TP; có thể chốt một phần khi chạm, phần còn lại giữ tới THOÁT.
5. Thoát khi có nhãn THOÁT (theo cách ghi ở dòng Tín hiệu).
6. Tránh: Mỹ 15m, Crypto 4h (đợt 6 yếu); giờ ngoài phiên; tin tức lớn.
7. Tự tính phí, trượt giá, khối lượng phù hợp với tài khoản của mình: secPhan không tính phần này.

## 9. Giới hạn và lưu ý

- Dữ liệu: 2.500 nến khung chart, tối đa 5.000–20.000 nến khung con (gói Basic). Nến 1m chỉ khoảng 1–4 tuần gần nhất.
- Kết quả quá khứ không bảo đảm tương lai. Một vài lệnh lớn có thể kéo tổng % (vd SOL 1D), nên xem cả số mã tốt/kém và hệ số lời/lỗ.
- Tín hiệu theo nến đã đóng; trong nến đang chạy, SL/TP «tạm» có thể đổi.
- Không tự đặt lệnh; giá khớp thực tế khác giá tín hiệu.
- Cổ phiếu VN: TradingView Basic chỉ có khung 1D cho HOSE.
- Script nặng: bật nhiều khung Xu hướng, lịch sử, mô hình cùng lúc có thể vượt giới hạn thời gian của gói Basic.

## 10. Nguồn số liệu, lịch sử bản

- Kết quả đo: docs/KET-QUA-TV-DOT3.md … DOT9.md; số liệu tổng hợp nghien-cuu/ket-qua/dot3…dot9/.
- Lịch sử bản: docs/LICH-SU.md. Logic: docs/LOGIC.md. Nhật ký trao đổi (chung 3 sản phẩm): NHAT-KY.md ở gốc kho.
- **2.1.2 (18/12/2026):** [hiển thị] ô Xu hướng co theo cỡ chữ; ADX14 bối cảnh ở dòng EMA50/200; đợt 10 giữ thoát theo khung xem cho 2 ô theo loại.
- **2.1.1 (18/12/2026):** [hiển thị] tooltip Cá nhân hoá nêu 2 ô theo loại; tài liệu cập nhật.
- **2.1.0 (18/12/2026):** Supertrend theo loại × khung khi bật Cá nhân hoá: Mỹ + Chỉ số 4h 20/5, Crypto 45m 10/2,5 (đợt 9); bộ lọc vào lệnh đợt 8 không thắng → giữ phần vào.
- **2.0.0 (17/12/2026):** Supertrend ghi đủ tên; sửa ô Tham chiếu trống của 1.10.0; mặc định thoát «Theo mã → loại» (đợt 6–7); dòng Tín hiệu ghi quy tắc đang dùng; 5 loại mã như 3.5.0 (bỏ chữ «nhóm»); hướng dẫn đầy đủ phát hành kèm PDF; tag theo chuẩn GitHub `v2.0.0`.

© 2026 phucduckhanh. Bảo lưu mọi quyền.

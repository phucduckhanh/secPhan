# Lịch sử phiên bản secPhan

Từ bản sau 2.1.1, mỗi bản có dòng `Học từ: <forPhan|robPhan> vX.Y.Z — <điều đã học>` hoặc `Học từ: không` (quy ước chung 18/12/2026, xem NHAT-KY.md ở gốc kho). Tag secPhan giữ dạng `vX.Y.Z`.

## secPhan mini 1.0.0 — 19/12/2026 (chỉ báo Indie cho Exness Terminal, đánh số riêng)

- Bản rút gọn cho Exness Terminal web ([secPhan/exness/](../exness/README.md)): chỉ lệnh hiện tại Mua/Bán, SL, TP và đường Supertrend theo lõi 2.1.2, không lịch sử, không vẽ lại. Không đổi bản Pine TradingView, không tag.
- Học từ: secPhan v2.1.2 — Supertrend đổi chiều ở nến đã đóng, SL theo Supertrend, TP hội tụ 2 họ công cụ chỉ dời thuận.

## 2.1.2 — 18/12/2026

- [hiển thị] Ô hàng **Xu hướng** tự co theo cỡ chữ khi «Độ rộng các bảng» = 0 (trước cố định 5,5%/ô nên chữ Nhỏ vẫn khung to): Nhỏ 0,75×, Vừa giữ nguyên, Lớn 1,4×.
- [hiển thị] Dòng **EMA50/200** (Nội dung bảng «Đầy đủ tiêu chí») thêm **ADX14** khung xem; tooltip ghi ≥ 25 xu hướng rõ, < 20 đi ngang. Chỉ bối cảnh, không chặn tín hiệu (đợt 8: lọc ADX/EMA200 bỏ ~½ lệnh).
- **Đợt 10** (docs/KET-QUA-TV-DOT10.md, 48 lượt TV): 2 ô Supertrend theo loại giữ thoát theo khung xem. Crypto 45m: khung xem +368% (nửa 1 +217 / nửa 2 +151) so với quy tắc đợt 7 +356% (+173 / +183), chưa hơn ở cả hai nửa; Mỹ + Chỉ số 4h: khung xem +1.626% so với nhỏ hơn 1 bậc +507%, 8/8 mã. Cả 2 ô vẫn hơn 2.0.0 (10/3 + đợt 7) ở cả hai nửa. Tooltip Cá nhân hoá ghi «đợt 10 xác nhận».
- Không đổi BUY/SELL/SL/TP, tham số, cách thoát.
- Học từ: không

## 2.1.1 — 18/12/2026

- [hiển thị] Tooltip «Cá nhân hoá» nêu 2 ô Supertrend theo loại (Mỹ + Chỉ số 4h 20/5, Crypto 45m 10/2,5) và việc hai ô này thoát theo khung xem. README/HUONG-DAN cập nhật 2.1.x (tên script TV, đợt 8–9). Không đổi tín hiệu/SL/TP.

## 2.1.0 — 18/12/2026

- **Supertrend theo loại × khung** (đợt 9, docs/KET-QUA-TV-DOT9.md; người dùng chọn 18/12 07:07 «Đổi 2 ô, giữ 10/3 còn lại»): khi bật Cá nhân hoá, Mỹ + Chỉ số 4h dùng 20/5, Crypto 45m dùng 10/2,5 (thắng 10/3 ở nửa sau dữ liệu, 6/8 mã). Hồ sơ theo mã (XAUUSD/ETH 45m 14/2, XAGUSD 45m 7/3, COST 1D 14/2) ưu tiên trước; mọi ô khác giữ 10/3. Ô Xu hướng 4h/45m dùng cùng tham số. Ô có Supertrend theo loại thoát theo khung xem (như hồ sơ riêng, đúng cách đo).
- Đợt 8 (docs/KET-QUA-TV-DOT8.md): bộ lọc vào lệnh không ổn định → giữ phần vào như 2.0.0.

## 2.0.0 — 17/12/2026

- **Cập nhật 17/12 chiều [hiển thị], giữ số 2.0.0** (người dùng 16:51 «sửa xong lưu ver 2.0.0»; bản 2.0.0 sáng còn nguyên ở nhánh `luu-tru-v2` và tag `v2.0.0`): bỏ dòng Nguồn (sàn:mã trong tooltip); «Supertrend» gọn «↑ TĂNG · giá»; Tín hiệu 2 dòng; Xu hướng 7 ô rộng đều, mặc định 1m/5m/15m/45m/4h/1D bật, 1W tắt; Giờ sàn và Lịch phiên theo giờ VN; Giờ biến động ghi «lúc này bằng x% mức trung bình ngày». Không đổi tín hiệu, SL, TP, thoát.
- **Đánh số SemVer** (người dùng 12:55, chọn 13:05): từ 2.0.0 tag `vX.Y.Z`; bản 1.x giữ tag `secPhan-1.x`. Kho đã dọn (bản 1.10.0 đầy đủ ở nhánh `luu-tru-v1`).
- **Thoát theo mã → loại** (đợt 7, 272 lượt TV, 40 mã × 15m/45m/4h/1D, docs/KET-QUA-TV-DOT7.md): «Thoát theo khung nhỏ» mặc định *Theo mã → loại (khuyến nghị)*. Mã đã đo đủ mẫu (≥ 30 lệnh, thắng cả hai nửa thời gian) dùng cách tốt hơn của chính mã (56 cặp mã × khung); mã khác theo loại × khung (5 loại như 3.5.0, không có nhóm con). Đổi so với 1.10.0: Vàng/bạc, Mỹ, Cổ phiếu VN ở ≤ 15m thoát nhỏ hơn 1 bậc; Crypto 15m và 1D thoát theo khung xem; Ngoại tệ giữ nhỏ hơn 1 bậc mọi khung.
- Dòng **Tín hiệu** ghi rõ «theo mã: đo …» hoặc «theo loại …: x/y mã …».
- **Supertrend** ghi đủ tên (không «ST»); «Nhóm mã» → «Loại mã».
- Sửa lỗi 1.10.0: ô khung **Tham chiếu** trống (bị dòng hàng đợi ghi đè) → hiện lại, vd «4h ↑».
- **Hướng dẫn đầy đủ** docs/HUONG-DAN.md: công cụ, cách quyết định, kết hợp, chỉ số, số đo từng đợt, mặc định đã tốt nhất chưa, từng lựa chọn menu (đổi thì sao, lợi, hại), cách đọc bảng và dùng để giao dịch. Phát hành kèm **secPhan-huong-dan-2.0.0.pdf**. Bảng hướng dẫn trên chart giữ 4 trang tóm tắt khớp nội dung.
- 1m cho thoát và thoát sớm VN đo lại (đợt 7): chưa thắng ở cả hai nửa → giữ Tắt.

## 1.10.0 — 17/12/2026

- Mô hình phổ biến (người dùng 17/12 09:26–09:46): mở rộng từ 3 lên **27 mô hình**, mặc định tắt (mục «6. Mô hình giá + nến (tham khảo)»):
  - **Mô hình giá:** cờ, đỉnh đôi, đáy đôi, vai-đầu-vai, vai-đầu-vai ngược, tam giác tăng/giảm/cân, nêm tăng/giảm, chữ nhật.
  - **Harmonic:** AB=CD, Gartley, Dơi, Bướm, Cua.
  - **Mô hình nến:** nhấn chìm, harami, nến trong phá, búa/người treo cổ, búa ngược/sao băng, doji chuồn chuồn/bia mộ, đường xuyên/mây đen, nhíp, sao mai/hôm, ba lính/ba quạ, marubozu.
- **«Mô hình hiện»** mặc định *Theo nhóm (khuyến nghị)*: chỉ hiện mô hình vượt nền trong nhóm mã theo đo TradingView đợt 5 (docs/KET-QUA-TV-DOT5.md); chọn được Tất cả / Chỉ mô hình giá / Chỉ mô hình nến.
- Chấm 2 cách ngay trên chart đang xem (khung nào cũng đo): hướng sau N nến (mặc định 10) và tới mục tiêu trước điểm huỷ trong 3N nến (R). Nhãn và dòng «Mô hình» ghi «đúng x/y (%) · TB ±R».
- Nhãn mô hình chỉ vẽ ở 300 nến cuối (tránh vượt giới hạn thời gian gói Basic); không đổi BUY/SELL/SL/TP.

## 1.9.0 — 17/12/2026

- Góp ý 12 (16/12): mô hình giá, mặc định tắt (mục «6. Mô hình giá (tham khảo)»):
  - **Cờ / cờ đuôi nheo:** cán ≥ 3 ATR trong 10 nến, thân 8 nến dao động ≤ 50% cán, không hồi quá nửa cán, phá ra theo chiều cán. Vẽ khung thân cờ.
  - **Bướm, Cua (harmonic):** 5 đỉnh/đáy X-A-B-C-D (số nến mỗi bên chỉnh được, mặc định 5), tỉ lệ Fibonacci có sai số (mặc định 8%). Bướm: AB 0.786 XA, BC 0.382–0.886 AB, CD 1.618–2.618 BC, AD 1.27–1.618 XA. Cua: AB 0.382–0.618 XA, BC 0.382–0.886 AB, CD 2.24–3.618 BC, AD 1.618 XA. Vẽ đường X-A-B-C-D; báo trễ do chờ xác nhận đỉnh/đáy.
  - **Khả năng đúng:** mỗi mô hình được chấm sau N nến (mặc định 10): đúng khi giá đi đúng chiều. Tỉ lệ đúng theo từng loại hiện ở nhãn và dòng «Mô hình» của bảng, đo ngay trên chart đang xem.
  - Chỉ tham khảo: không đổi BUY/SELL/SL/TP.

## 1.8.0 — 17/12/2026

- Người dùng 17/12 07:28 «Hoàn thiện và làm đi» (theo khuyến nghị đợt 4 và mục 9.6):
  - «Thoát theo khung nhỏ» thêm lựa chọn **Theo nhóm (khuyến nghị)**, là mặc định: Ngoại tệ/CFD/khác và Crypto thoát theo khung nhỏ hơn 1 bậc (vd 45m → 15m); Vàng/bạc, Mỹ + Chỉ số, Cổ phiếu VN và mã có hồ sơ riêng TV theo khung xem. Căn cứ: [KET-QUA-TV-DOT4.md](KET-QUA-TV-DOT4.md).
  - Dòng Tín hiệu ghi rõ «45m · thoát 15m · theo nhóm» hoặc «… · theo khung xem (nhóm)».
  - Dòng Trạng thái thêm «· đang âm x%» khi giá hiện tại ngược điểm vào, và «· khung nhỏ ngược (1m/5m…)» khi ≥2 khung nhỏ đang bật cùng ngược lệnh mà «Khung nhỏ cùng đảo» đang Tắt (mục 9.6).
  - Điều kiện BUY/SELL không đổi; thoát ở Ngoại tệ/Crypto đổi do mặc định mới.

## 1.7.1 — 17/12/2026

- [hiển thị] Bảng hướng dẫn: sửa dòng nguồn 1m (ô tích riêng) và dòng Xu hướng (chọn/bật khung, Tham chiếu dòng riêng) cho đúng 1.5.0–1.7.0. Bảng hướng dẫn dùng nền trong theo «Độ trong nền bảng thông tin» (mặc định 90%) như bảng thông tin, không che nến và chỉ báo (người dùng 17/12 06:47). Không đổi tín hiệu.

## 1.7.0 — 17/12/2026

- Làm các việc còn trong ghi chú (người dùng 17/12 06:22 «Vẫn chưa làm đủ các việc đã ghi chú»). Mặc định giữ hành vi cũ, trừ bố cục bảng:
  - Mục 10 kế hoạch: hàng Xu hướng có 5 ô chọn khung + bật/tắt (mặc định 1m/5m/15m/45m, ô thứ 5 = 1h tắt), tự xếp nhỏ→lớn, bỏ khung trùng; khung tham chiếu chuyển xuống dòng Tham chiếu (ô khung + mũi tên xanh/đỏ, ô Chỉ xem/Lọc).
  - Mục 9 kế hoạch: «Khung nhỏ cùng đảo ngược lệnh»: Tắt (mặc định) / Chỉ cảnh báo / Thoát sớm (cả khi lỗ).
  - Góp ý 4: «SL / TP tạm theo giá trong nến» nét đứt xanh ngọc, tắt mặc định.
  - Góp ý 11: nến con cho LTF/1m nạp 5000 chỉ khi bật «Hiện lịch sử» (tắt: 2000).

## 1.6.1 — 17/12/2026

- [hiển thị] Vùng SL/TP hiện tại không còn vẽ quá nến cuối (người dùng 17/12 06:22). Nguyên nhân: điểm `xloc.bar_time` đặt ở nến có giờ mở bằng mốc; 1.5.1 dùng `time_close` (= giờ mở nến kế tiếp) nên vẫn dài thêm 1 nến. Nay dùng `time` của nến hiện tại. Không đổi tín hiệu.

## 1.6.0 — 16/12/2026

- Áp dụng nghiên cứu TV đợt 3 (người dùng 22:43 «làm»), không đổi điều kiện BUY/SELL/SL/TP:
  - Dòng «Giờ biến động» trong bảng (bật/tắt trong Hiển thị): giờ VN biến động mạnh của nhóm mã và mức của giờ hiện tại so trung bình ngày; cam khi ≥ 1.3×. Ngoại tệ, Vàng/bạc, Crypto, Mỹ đã đo; Cổ phiếu VN, CFD/khác ghi «chưa đo».
  - Tooltip ★: ★ là số xác nhận, không phải xác suất (đo không thấy tỉ lệ đúng tăng theo số ★).
  - «Điểm RSI / WaveTrend tham khảo» thành Tự động/Bật/Tắt; Tự động tắt cho Cổ phiếu VN (tín hiệu đảo chiều quá mua/bán ở VN chỉ đúng 41–45%).
  - Không thêm bộ lọc công cụ/hội tụ mặc định (không công cụ nào vượt 50% ổn định).

## 1.5.1 — 16/12/2026

- [hiển thị] Vùng SL/TP theo từng nến dừng ở nến hiện tại; mũi tên SL/TP của cột khuyến nghị dừng cách nến cuối 1 nến (trước cả hai vẽ dài thêm 2 nến). Không đổi tín hiệu.

## 1.5.0 — 16/12/2026

- Ô tích 1m riêng: «1m cho BUY», «1m cho SELL», «1m cho thoát». Tích cả 3 = chế độ 1m cũ. Tích BUY/SELL: vào khi ST 1m đảo cùng chiều ST khung xem đã đóng (dùng số liệu nến trước, không nhìn trước); SL/TP theo khung xem. Tích thoát: thoát theo 1m (2 nến đảo, còn lời), không đủ thì theo ST khung xem.
- «Thoát theo khung nhỏ» thêm «Tự động: nhỏ hơn 1 bậc» theo dãy 1m → 5m → 15m → 45m → 1h → 4h → 1D, và chọn tay 45m/1h/4h.
- ★ 1–5 trên nhãn vào lệnh và dòng Lệnh: 1 nền + động lượng cùng chiều + khối lượng ≥ MA20 + giá cùng phía EMA50/200 + khung tham chiếu cùng chiều. Chưa kiểm chứng tỉ lệ đúng tăng theo số ★ (đợt nghiên cứu sau).
- Giảm lỗi quá thời gian: ô Xu hướng khung nhỏ nạp 600 nến thay 5000; khi không dùng LTF/1m thì request khung nhỏ chỉ nạp 50 nến.

## 1.4.1 — 16/12/2026

- [hiển thị] Vùng SL/TP theo từng nến bắt đầu đúng nến tín hiệu, cùng nến với đường Supertrend (trước dùng giờ đóng nến nên lệch sang nến sau; chế độ 1m đặt theo giờ mở nến 1m). Không đổi điều kiện BUY/SELL/SL/TP.
- [hiển thị] Nhãn khuyến nghị và bảng ghi % của SL, TP so với giá vào.
- [hiển thị] Tooltip bản quyền: «Copyright © 2026 phucduckhanh All rights reserved», email, Telegram (sửa t.me).

## 1.4.0 — 13/12/2026

- Xếp cài đặt theo ảnh hưởng tín hiệu/thoát/thông số/hiển thị; tiêu đề version đậm, mã căn phải, nhãn trái đậm rõ. Một ST/ngữ cảnh và tìm TP dừng sớm giữ kết quả;48 kiểm đạt,10.000 ca bất biến, có biên bản native khớp mã cuối.

- Cá nhân hoá khảo sátTV mặc định bật: ST14/2 cho OANDA:XAUUSD45m/BINANCE:ETHUSDT45m/BATS:COST1D; ST7/3 cho OANDA:XAGUSD45m, đúng nguồn/khung/phiên/chiều/điều kiện đã đo. Tắt về tham sốtay; không áp45m sang1m hoặc mọi cổ phiếu. Kèm1377 dòng thống kê/nguồn/cửa sổ vàJSON tiêu chí; chưa gọi đã tối ưu ngoài mẫu mạnh.
- Nền bảng thông tin mặc định trong90%, có thanh chỉnh. Tooltip trái giải thích ý nghĩa/công thức, tooltip phải đối chiếu số liệu/tiêu chí/kịch bản có điều kiện; chọn Gọn hoặc Đầy đủ tiêu chí.
- Hướng dẫn4 trang cụ thể hơn; hai bảng có rộng/cao dòng/cỡ chữ, mặc định dùng chung hoặc chỉnh riêng hướng dẫn.
- HT/KC mặc định tắt; chọn Ngắn/Trung/Dài, vùng rất nhạt từ pivot đã xác nhận và ghi rõ khung tính. Không đổi điều kiện BUY/SELL/SL/TP.
- Tiêu chí hiển thị dùng giá/ATR/EMA/động lượng cùng nguồn nến đóng, kể cả1m; sửa tiếp cậnTP dùng ATR nguồn. Nghiên cứu ưu tiên dữ liệuTV sẵn có, theo ngành/nhóm/mã/khung; VN để cuối.
- Danh mục 31 cổ phiếu TV, chia 15 nhóm nghiên cứu; quan sátAVG30 và đúng nguồnCboe One trên giao diệnTV, kèmCSV/JSON/watchlist tham chiếu. Chưa xếp lợi nhuận hoặc chọn tham số riêng trước kiểm chứng trên TV.

## 1.3.1 — 13/12/2026 [hiển thị]

- Nhãn khuyến nghị cách5 nến, cùng cột; giãn dọc và nối góc vuông khi cần, đầu mũi tên vẫn đúng giá.
- Bảng thông tin mặc định dưới trái để không che cột giá khuyến nghị bên phải; vẫn chọn vị trí khác được.
- EMA50/200 đậm, nét2, giá trục phải mặc định bật, có nút ẩn riêng. Bản quyền bảng riêng mặc định trên phải.
- Giờ sàn và lịch phiên theo feed/sản phẩm: Binance spot, OANDA FX/vàng/bạc, phiên chính Mỹ/Nasdaq mở rộng, cổ phiếu VN; múi giờ IANA, nghỉ tuần/nghỉ hằng ngày và giới hạn lịch chuẩn. Không đổi lõi tín hiệu1.3.0.
- Kèm danh sách22 mã nguồn chuẩn. VN tiếp tục dùng dữ liệu ngày, chưa tải intraday mới.

## 1.3.0 — 12/12/2026

- Giá khuyến nghị ở trục phải mặc định tắt; Supertrend mặc định bật riêng, chỉ hiện giá hiện tại, định dạng khớp bảng/trục. Màu chức năng tách biệt; hai bảng dùng chung cỡ chữ và độ rộng tự động/chọn%.
- Theo lựa chọn mới: công tắc nguồn1m cho cả BUY/SELL/thoát/đảo chiều và chỉ số cùng nguồn; mặc định tắt. Bảng hướng dẫn hai trang mặc định tắt. Dòng Xu hướng có nhãn trái, năm ô thời gian bên phải; khung đang xem có nền riêng.

- Năm nhóm tham khảo3.5.0; năm ô1m/5m/15m/45m/tham chiếu, nguồn theo mã, BUY/SELL/SL/TP và ST trên trục phải. Ẩn lịch sử mặc định; bỏ ký quỹ.
- TP gốc/dấu mốc đạt giữ riêng, kiểm chạm trước dời, mục tiêu chỉ đi thuận; nến vào không nhận cực trị trước lúc vào. LTF kiểm nến xác nhận còn lời, dừng cực trị sau thoát; mặc định tắt.
- Hàng chờ T+2 ước tính độc lập; kiểm tra hồi quy, RMA/Supertrend nghiên cứu theo công thức công bố; sửa lọc ngày tick VN.
- Không dùng ảnh logo; dòng secPhan ver1.3.0 tím trần ở dưới, tooltip bản quyền/email/Telegram. Build mã nguồn có manifest; workflow không ghi đè release cũ, dừng build MT5 tại kho này.


Từ secPhan 1.0.0 (11/12/2026) chỉ còn chỉ báo TradingView; robot ở kho robPhan. Dòng cũ: secPhan gồm hai sản phẩm dùng chung một logic (docs/LOGIC.md): chỉ báo TradingView (`tradingview/secPhan.pine`) và robot MT5 (`mt5/secPhan.mq5`). Mỗi lần sửa ra một bộ cùng số phiên bản cho cả hai.

Đánh số `A.B.C`: A đổi nền lớn, B thêm chức năng, C sửa lỗi/chỉnh nhỏ. Bản đầu tiên là 1.0.0 (09/12/2026).

- **secPhan 1.2.1** (11/12/2026) [hiển thị]: cột khuyến nghị bên phải đặt nhãn đúng giá như 3.5.0, chỉ giãn và nối góc vuông khi hai nhãn chồng nhau (ngưỡng ≈ chiều cao nhãn, thay 2 ATR); nhãn vào/đóng lệnh đã qua đặt sát nến (ngoài đỉnh/đáy 10 nến, đệm 0,5 ATR; nhãn cùng phía chỉ giãn khi chồng) để nhìn gọn khung nhỏ; bảng ghi khung kiểu TradingView (5m, 1h, 1D); dòng Chốt lãi ghi khung thực tế, bỏ chữ «gợi ý».
- **secPhan 1.2.0** (11/12/2026): mặc định chốt lãi theo Supertrend khung xem; chốt theo khung nhỏ thành tuỳ chọn ghi rõ CHƯA HOÀN THIỆN (1', 2', 3', 5', 15' hoặc «Theo loại mã»: Crypto, vàng/bạc, CP Mỹ theo khung xem, vàng 15' → 5'; Ngoại tệ 5'; CP VN 2'/5'/1' theo khung), vẫn nến khung nhỏ thứ 2 xác nhận và hoãn khi xu hướng + KL khoẻ; bảng thêm dòng «Chốt lãi» ghi đang theo khung xem (chưa chọn, gợi ý theo mã) hay khung nhỏ bao nhiêu phút. Căn cứ: ma trận khung chốt theo loại mã 2026.
- **secPhan 1.1.0** (11/12/2026): chốt lãi khi đang lời theo khung 1' cho mọi khung biểu đồ (nến 1' thứ 2 xác nhận; vẫn hoãn khi xu hướng + khối lượng khoẻ); vùng SL và 5 phần mục tiêu tô theo từng nến, vạch chấm mờ; nhãn vào/đóng không chèn nến, không chèn nhau (tự dời khi nến sau chạm); cột khuyến nghị bên phải thứ tự SL → MUA/BÁN → Mục tiêu, mũi tên thẳng, chỉ trùng mới góc vuông; dòng Lệnh trong bảng gọn để không tràn; đường SL và vùng mục tiêu dạng bậc thang theo từng nến; giảm tải để không quá giới hạn thời gian gói Basic (vàng D, khung nhỏ): tính 2500 nến gần nhất, khung 1' tính 5000 nến.
- **secPhan 1.0.1** (11/12/2026) [hiển thị]: lấy giao diện 3.5.0 cho bản mới, logic 1.0.0 giữ nguyên: vùng SL cam (co theo SL dời, đổi xanh khi SL qua giá vào), cột nhãn bên phải Mục tiêu / MUA-BÁN / SL có mũi tên ngang, nhãn vào/đóng đặt xa nến kèm mũi tên chỉ đúng giá, lệnh đã qua giữ ô SL + 5 phần mục tiêu mờ, bảng và màu như 3.5.0, dòng bản quyền, thông số ẩn khỏi dòng trạng thái.
- **secPhan 1.0.0** (11/12/2026, xây mới từ đầu, tag `secPhan-1.0.0`): chỉ báo TradingView độc lập, phân tích kỹ thuật thuần (không vốn, phí, lợi nhuận tiền). Supertrend(10,3) mọi mã, ★ Squeeze, chấm điểm đẹp RSI/WaveTrend, khung trên Tắt/Hiện/Lọc (tích 45'), thoát sớm khung dưới chờ nến thứ 2 xác nhận, giữ khi xu hướng + KL khoẻ, mục tiêu động chia 5 phần, T0/T1/T2 cả hai chiều cho CP VN, ký quỹ chỉ để xem, bảng gọn có tooltip. Căn cứ: nghien-cuu/ (dữ liệu VN 2012–2026). Các bản dưới đây (v1.0.0–v3.5.0, bộ TradingView + robot MT5) là dòng cũ, giữ để đối chiếu.
- **3.5.0** (11/12/2026): TradingView: mỗi khung tự đánh giá (mặc định không lọc khung trên); ô "Lọc khung trên" (bật = như robot: 1'–14' EMA200, 15'–1 giờ quy chiếu 3 giờ/crypto 4 giờ, ETH 15' EMA200, ETH 30'–1 giờ không lọc, 2–4 giờ nến ngày; biểu đồ dưới 45' vẽ thêm đường + nhãn lệnh robot 45' xanh ngọc). Bảng: "Nên mở" 45', dòng Lọc BẬT xanh / TẮT đỏ, hướng ghi quy chiếu, hướng các khung trên, giờ thường/mạnh/rất mạnh kèm giờ VN, Tổng R không trừ phí (kiểm thử cho robot vẫn tính phí). Mũi tên mờ ▼ BÁN / ▲ MUA kèm lý do cho mọi tín hiệu không vào lệnh (kể cả mã chỉ MUA); nhãn vào/đóng lệnh có mũi tên ngang chỉ đúng giá; mức thoát (Supertrend) cập nhật mỗi nến ở cột khuyến nghị + nhật ký mức cũ; bảng sàng lọc nhiều mã (tắt mặc định); nhóm Hiển thị lên đầu cài đặt. Robot: không đổi logic (vẫn 45' có lọc), chỉ đổi số phiên bản.
- **3.4.1** (11/12/2026) [hiển thị]: nhãn vào lệnh và nhãn đóng lệnh dời xa nến (ngoài vùng nến của cả lệnh, nhãn vào tự đẩy ra khi giá đi tới), có mũi tên mảnh chỉ đúng điểm vào/đóng, giữ nguyên nội dung nhãn; mọi chữ viết tắt "QC" (TradingView, thông báo robot, tài liệu) viết đủ "quy chiếu". Logic tín hiệu không đổi.
- **3.4.0** (11/12/2026): TradingView thêm khung lướt 1' và 5' (Theo biểu đồ tự nhận), tín hiệu độc lập với 45': Supertrend hệ số 4, SL 2 ATR, chỉ vào lệnh cùng phía EMA200 của chính khung đó, không dùng quy chiếu; bảng ghi cảnh báo vì kiểm thử s73 sau phí lỗ (người dùng tự kiểm chứng). Robot MT5 không đổi logic (vẫn lướt 45'), chỉ đổi số phiên bản. Kiểm thử s69–s74.
- **3.3.0** (10/12/2026): sửa theo nhận xét mã nguồn v3.2.1 và tham khảo bitPhan. Robot: báo "✓" mỗi giờ và cảnh báo vốn gửi được (bản 3.2.x không gửi được), chỉ coi đã vào/đã đóng khi máy chủ xác nhận, đóng chưa xong thì không mở chiều ngược và thử lại mỗi phút, tổng rủi ro 3% thành trần cứng khi mở và khi thêm lệnh, lệnh thêm khi chia lại vốn kiểm spread/lô tối đa, giờ dữ liệu đúng trong Strategy Tester, chỉ chạy tài khoản hedging, trạng thái gắn số tài khoản, nhật ký lệnh CSV để đối chiếu. TradingView: biểu đồ nhỏ hơn khung lướt tính SL cả nến đầu và lấy quy chiếu theo giờ mở nến lướt như robot, tỷ lệ thắng sau phí, bảng Gọn ghi mức giá đảo chiều/thoát. Sửa mt5/README.md (còn mô tả robot 1.x). Kiểm thử s64–s68.
- **3.2.1** (10/12/2026): robot mặc định Chế độ "Tự động theo mã" (vàng, crypto, ngoại tệ lướt 45'; cổ phiếu, chỉ số nến ngày) và Khung lướt 45 phút, gắn vào biểu đồ khung nào cũng được, không phải chỉnh ô cài đặt. Chỉ báo TradingView không đổi logic; [hiển thị] tín hiệu ngược quy chiếu vẽ thành tam giác nhỏ sát nến (rê chuột xem giá, SL; dấu ✕ nhỏ khi lệnh ảo đóng) để không chèn nhau và không che nến, lệnh ngược quy chiếu đang theo dõi hiện ở cột nhãn bên phải có mũi tên ngang chỉ đúng giá như khuyến nghị.
- **3.2.0** (10/12/2026, bộ TradingView + robot MT5): ETH bỏ lọc quy chiếu (ô quy chiếu thêm "Không lọc"); cổ phiếu Mỹ và chỉ số "Tự động" chỉ MUA; rủi ro mặc định 3% (robot: tổng 3% vốn hiện có chia BTC 50 / ETH 30 / vàng 20 cho các mã đang có lệnh, chia lại khi số mã đổi); bỏ giới hạn lỗ ngày; robot báo về điện thoại khi vốn dưới 50% vốn gốc hoặc tụt 50% từ đỉnh, báo "vẫn đang chạy" mỗi giờ; mũi tên + thông báo tín hiệu ngược quy chiếu để vào tay (TradingView theo dõi như lệnh ảo, robot chỉ báo); bảng Gọn (mặc định, cho điện thoại) / Đầy đủ; dòng Giờ giao dịch (nghỉ / không mạnh / mạnh / mạnh nhất) như bản đầu, bỏ ô "Chỉ vào lệnh trong giờ". Robot viết lại theo logic v3.x: nến 45' dựng từ M15 theo mốc UTC, quy chiếu như TradingView, giữ cả lệnh tới khi Supertrend đổi chiều. Thêm docs/HUONG-DAN.md (hướng dẫn cài đặt và sử dụng chi tiết). Kiểm thử s53–s62.
- **3.1.1** (10/12/2026, chỉ TradingView) [hiển thị]: bỏ khung phụ vol + MA vol (không gộp được vào khung nến), secPhan vẽ thẳng trên biểu đồ giá như trước; vẫn giữ dòng Vol trong bảng, chữ "Vol x lần MA20" trên nhãn và tùy chọn lọc vol.
- **3.1.0** (10/12/2026, chỉ TradingView): khung lướt mặc định "Theo biểu đồ" (biểu đồ 15'/30'/45'/1 giờ thì lướt đúng khung đó, khác thì 45'); dòng Khuyên dùng so với khung lướt thực tế, lệch thì cam và ghi cần đổi gì; khung 15' tham số riêng (hệ số 4, SL 2 ATR, quy chiếu vàng 90', crypto 1 giờ), bỏ lọc kép 1 giờ + 4 giờ; hai chiều mọi dòng mã kể cả cổ phiếu VN nến ngày, chỉ ghi MUA / BÁN; khung phụ vol + MA20 vol, dòng Vol trong bảng, nhãn ghi vol so với MA, tùy chọn lọc vol (mặc định tắt); nhãn không che nến và không chồng nhau (nhãn vào ngoài SL, nhãn đóng ngoài đỉnh/đáy lệnh, bỏ nhãn TP chạm từng nến); vạch mờ ranh giới SL / vào / TP1–TP3; cột nhãn khuyến nghị cách 18 nến có mũi tên; bảng hướng dẫn mặc định dưới phải, cùng cỡ chữ, nối dưới bảng thông tin.
- **3.0.0** (10/12/2026, chỉ TradingView; robot MT5 giữ 2.4.0 tới khi người dùng yêu cầu): đổi nền sang lướt trong phiên, một chuẩn chung cho mọi thị trường. Khung lướt 15'/30'/45'/1 giờ (mặc định 45'), quy chiếu Supertrend(10,3) tự theo dòng mã (crypto 4 giờ, mã khác 3 giờ), biểu đồ Ngày tự chuyển chế độ nến ngày; xu hướng ngày chỉ tham khảo; hai chiều mọi dòng mã (cổ phiếu VN nến ngày chỉ MUA; lướt cổ phiếu VN ghi "BÁN (hàng có sẵn)"); ô giờ vào lệnh (giờ VN, mặc định tắt); bảng thông tin có dòng Khuyên dùng theo dòng mã và hướng quy chiếu; bảng hướng dẫn 5 dòng mã (mặc định tắt). Bỏ cặp khung Ngày → 1 giờ / Tuần → Ngày, lọc EMA ngày, lệnh ngược xu hướng ngày, tùy chọn 15 phút cũ. Kiểm thử s24–s30.
- **2.4.0** (09/12/2026): quản lý vốn cho tài khoản ký quỹ theo kiểm thử s15–s18. TradingView: bảng thêm dòng "Cỡ lệnh" (khối lượng theo vốn, % rủi ro và SL; rủi ro thực; ký quỹ ước theo đòn bẩy Pepperstone; cam khi phải dùng lô nhỏ nhất vượt mức, đỏ khi nên bỏ lệnh), nhãn MUA/BÁN ghi cỡ lệnh theo cùng quy tắc. Mặc định khuyên 1% vốn hiện có mỗi lệnh, tối đa 12 lệnh mở, không quá 1,5%. Robot MT5 viết lại theo logic v2.x (thay logic v1.1.0): cặp khung và tham số tự động theo loại mã như TradingView, Supertrend tính như ta.supertrend, thoát khi Supertrend khung quyết định đổi chiều, SL bảo hiểm đặt sẵn trên sàn; cỡ lệnh theo % vốn hiện có, tối đa 12 lệnh mở trên mọi mã, dừng vào lệnh mới khi lỗ ngày 3%, kiểm ký quỹ và spread.
- **2.3.0** (09/12/2026, chỉ TradingView): tham số tối ưu theo mã, mặc định bật: vàng lọc EMA100; crypto 1 giờ hệ số 2; crypto 4 giờ hệ số 2,5, SL 2 ATR, không lọc ngày; cổ phiếu và chỉ số nến ngày (cặp Tuần → Ngày) hệ số 3,5, SL 2 ATR, không lọc tuần, chỉ MUA. Bảng thêm dòng "Tham số". Kiểm thử: vàng 1 giờ +26,5R/+82,9R, BTC 1 giờ +143R/+71R, BTC 4 giờ +214R/+32R (2018/2020–23 / 2024–26); 17 cổ phiếu Mỹ +2,2R/năm/mã (trước +0,7R). Trên TradingView (khoảng 1 năm nến đã tải): BTC 1 giờ +27,9R (trước −5,5R), NVDA ngày +133R (trước ≈ +34R), FPT +69,7R, NAS100 +54,8R (trước ≈ +26R), US500 +26,8R (trước ≈ +1,4R); vàng 1 giờ +18,5R (EMA50 +20,5R), ETH 1 giờ +37,4R (hệ số 3 ≈ +45R).
- **2.2.0** (09/12/2026, chỉ TradingView): thêm tùy chọn lệnh ngược xu hướng ngày khi Supertrend ngày đã đổi chiều (tự bật cho crypto khung 4 giờ; kiểm thử BTC 4 giờ tổng lời tăng, vàng lỗ nên tắt). Nhãn vào lệnh ghi rõ khi là lệnh ngược.
- **2.1.1** (09/12/2026, chỉ TradingView) [hiển thị]: bảng chữ to hơn, cỡ bằng chữ thang giá, dòng bản quyền riêng rõ ràng (mặc định dưới giữa, đổi vị trí được), thêm dòng "Khuyên dùng" cặp khung theo kiểm thử cho từng loại mã (mặc định "Vừa", chọn được Nhỏ/Vừa/Lớn/Rất lớn), bỏ dòng trống trong bảng; khung khuyến nghị lệnh đang chạy như bản 1.0.0 (khung màu kéo dài 3 nến, cột nhãn TP3/TP2/TP1, MUA/BÁN, SL thẳng hàng đúng giá, mũi tên ngang chỉ vào khung; TP đã chạm xanh lá sẫm ghi giờ, mũi tên chỉ vào nến chạm); lệnh đã qua chỉ còn khung mờ từ lúc vào tới lúc thoát, vùng TP1/TP2/TP3 chia màu nhạt dần; nhãn ghi rõ giá và giờ: MUA/BÁN giá vào + SL + TP1–TP3, TP chạm giá nào lúc nào, đóng giá nào lúc nào.
- **2.1.0** (09/12/2026, chỉ TradingView): cặp khung xu hướng → quyết định ghi rõ trong bảng (tự động: cổ phiếu Tuần → Ngày và chỉ MUA, mã khác Ngày → 1 giờ); chấm độ mạnh tín hiệu ★★/★/· theo khối lượng và đỉnh/đáy 50 nến, tùy chọn chỉ vào lệnh MẠNH; trình bày mới: bảng 2 cột (nhãn xám, giá trị màu ● TĂNG xanh dương / ● GIẢM hồng), vùng lệnh tô nhạt (rủi ro cam, TP1–TP3 xanh lá), Supertrend dày hơn, dòng bản quyền © 2026 phucduckhanh.
- **2.0.0** (09/12/2026, hiện chỉ có bản TradingView; robot MT5 vẫn là 1.1.0 tới khi bản TradingView ổn): làm lại từ đầu theo kiểm thử vàng 2020–11/2026 và BTC 2018–12/2026. Bỏ cách vào lệnh cũ (nhịp hồi + nến xác nhận + điểm setup, SL sát đỉnh/đáy, 4 TP) vì âm sau phí ở mọi khung. Mới: Supertrend (10, 3) đổi chiều theo xu hướng ngày (EMA50 ngày), thoát khi Supertrend đổi chiều, SL bảo hiểm 3 ATR. Script gọn ~170 dòng, hết lỗi quá giới hạn thời gian của gói Basic trên BTC 1 giờ.
- **1.1.0** (09/12/2026): sửa logic theo kiểm thử vàng nến 1 phút 01/2020–11/2026 (NGHIEN-CUU.md). Thêm cách chốt lời "SL kéo theo ATR" (mặc định, 3 ATR, cả lệnh đóng một lần; TP1–TP4 để tham khảo; vẫn chọn được 4 TP); khung dưới 4 giờ chỉ vào lệnh khi H4 và ngày cùng hướng (EMA50); TradingView cảnh báo khi xem vàng/ngoại tệ/CFD ở khung dưới 1 giờ. Robot MT5: một lệnh không TP, kéo SL mỗi nến mới. Kết quả kiểm thử: khung 15 phút −0,05R/lệnh (2020–23); H4 SL kéo +0,20R / +0,35R (2020–23 / 2024–26); "quét SL rồi đánh ngược" lỗ ở mọi khung nên không thêm.
- **1.0.0** (09/12/2026): bản đầu tiên. Tín hiệu MUA/BÁN theo xu hướng (EMA 21/50/200, khung lớn, nhịp hồi về EMA21, nến xác nhận, RSI, lọc DMI, điểm setup ≥ 60); SL theo đỉnh/đáy 10 nến, 4 TP (1 / 1,5 / 2 / 3R, mỗi TP chốt 1/4, dời SL); quản lý vốn: rủi ro 1%/lệnh, giới hạn lỗ ngày 3%, robot dừng khi sụt 15% từ đỉnh; cổ phiếu VN (bước giá, trần/sàn theo sàn, T+2 cho lệnh MUA); MUA bật đáy (VIX Fix + khối lượng, mặc định tắt); hiển thị: nhãn lệnh đang chạy thẳng hàng theo giá, lệnh đã qua 2 dòng có ngày (rê chuột xem đủ), TP xanh lá như bảng giá (TP1 đậm nhất), TP đã chạm xanh lá sẫm, SL cam, BÁN hồng sẫm, "Đảo chiều trong khuyến nghị" tím nhạt; mặc định vẽ 20 lệnh cũ.

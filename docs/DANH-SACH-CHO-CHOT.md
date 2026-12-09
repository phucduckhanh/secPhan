# secPhan — danh sách sửa đổi chờ chốt

Chỉ ghi chú. Khi Phan nói "chốt" mới sửa code và lưu lên TradingView.

| # | Nội dung | Trạng thái |
|---|---|---|
| 1 | Dòng tên chỉ báo gọn, không in hàng loạt thông số | Đã làm ở 2.1.2 |
| 2 | Tín hiệu bị bỏ qua vì vượt rủi ro vẫn hiện mờ (nhãn xám + số USD rủi ro thật) | Đã làm ở 2.2.0 |
| 3 | Nhập đòn bẩy Exness: ký quỹ cần cho lệnh, ký quỹ còn lại, cảnh báo stop out | Đã làm ở 2.2.0 |
| 4 | Cổ phiếu VN: thử lọc khối lượng (nến xác nhận > trung bình 20 nến), chỉ thêm nếu kiểm thử tốt | Chờ chốt |
| 5 | Dòng tên hiện "secPhan v<số phiên bản>" | Đã làm ở 2.2.0 |
| 6 | Đánh dấu bằng mũi tên: MUA = mũi tên xanh hướng lên dưới nến, BÁN = mũi tên đỏ hướng xuống trên nến; chạm TP = mũi tên nhỏ xanh kèm "TP1..TP4"; chạm SL = mũi tên/dấu đỏ kèm "SL". Rê chuột xem chi tiết giá | Đã làm ở 2.2.0 |
| 7 | Bảng chú thích mặc định ẨN (ô "Hiện bảng chú thích" để tắt sẵn, bật khi cần xem) | Đã làm ở 2.2.0 |
| 8 | Vị trí mặc định: bảng chú thích Trên phải; bảng trạng thái chuyển xuống Dưới trái (không còn đè nhau). Vẫn đổi được trong cài đặt | Đã làm ở 2.2.0 |
| 9 | Bảng trạng thái cũng mặc định ẨN (bật bằng ô "Hiện bảng trạng thái" khi cần xem) | Đã làm ở 2.2.0 |
| 10 | Vùng mục tiêu (khung xanh Entry → TP4) chia 4 dải: Entry→TP1, TP1→TP2, TP2→TP3, TP3→TP4, mỗi dải tô một độ đậm nhạt khác nhau để dễ nhìn từng mức TP. Đường và mũi tên không đổi màu | Đã làm ở 2.2.0 |
| 11 | Kiểu đánh dấu mới (thay tam giác của 2.2.0): chữ đặt cách xa nến để không đè nến, kẻ một mũi tên chéo từ chữ chỉ vào đúng điểm vào; chữ in đậm; MUA xanh, BÁN đỏ. MUA/BÁN và TP đều ghi GIÁ (vd "MUA 3.785,6", "TP1 3.812,5"), không ghi điểm setup hay R (điểm vẫn xem được khi rê chuột). Kỹ thuật: label + line kiểu mũi tên, text_formatting đậm | Đã làm ở 2.3.0 |
| 12 | Sau khi chạm TP1 (và mỗi TP tiếp theo): nến kế tiếp đóng thì chấm "GIỮ" hoặc "CHỐT HẾT". Đề xuất điều kiện CHỐT HẾT (MUA, BÁN đối xứng): nến đóng dưới EMA21, hoặc nến giảm thân ≥ 50% đóng dưới đáy nến trước, hoặc −DI > +DI. Không có điều kiện nào → GIỮ (theo kế hoạch 1/4 mỗi TP, SL hoà vốn). Cảnh báo: nền biểu đồ nhấp nháy (đổi màu theo từng nhịp giá ở nến hiện tại) + alert về điện thoại. PHẢI kiểm thử trước trên dữ liệu vàng (so với cách cũ) rồi mới đưa vào; thống kê tính theo quy tắc mới | Đã kiểm thử 08/12: không cải thiện lời lỗ (±0,01-0,03R, xem NGHIEN-CUU.md). Phan giao Claude chọn (08/12): giữ kế hoạch cố định 1/4 mỗi TP; khi chạm TP nền nhấp nháy + nhãn hướng dẫn việc cần làm ("Chốt 1/4, dời SL về hoà vốn"...) + alert điện thoại; dấu hiệu đảo chiều (E/K/D) chỉ hiện chữ "⚠ đảo chiều" tham khảo, không đổi kế hoạch, không đổi thống kê | Đã làm ở 2.3.0 |
| 13 | Trong Cài đặt (tab Đầu vào): đưa ô tích "Hiện bảng trạng thái" lên ĐẦU TIÊN, ngay sau là "Hiện bảng chú thích" (nhóm "0. Bảng" trên cùng), để bật/tắt nhanh không phải kéo xuống | Đã làm ở 2.3.0 |
| 14 | Thêm khung phụ dưới biểu đồ (vẫn là 1 chỉ báo secPhan, không tốn thêm suất của gói Basic; dùng force_overlay của Pine v6 để phần vẽ trên nến giữ nguyên). Ô chọn "Chỉ báo phụ": RSI (mặc định) / Stochastic / CCI / MACD / Volume / Tắt, mỗi lúc hiện 1 cái vì thang đo khác nhau. Bảng trạng thái thêm 1 dòng giá trị hiện tại của cả 5. Chỉ để xem, KHÔNG đưa vào điều kiện tín hiệu (chưa kiểm thử) | Đã làm ở 2.3.0 |
| 14b | Khung phụ có vùng giới hạn trên/dưới tô nền: RSI 70/30, Stochastic 80/20, CCI +100/−100, MACD đường 0, Volume đường trung bình 20 nến. Trong bảng, giá trị tô màu: vượt ngưỡng trên = đỏ (quá mua), dưới ngưỡng dưới = xanh (quá bán), giữa = màu thường; kèm chữ "quá mua"/"quá bán" | Đã làm ở 2.3.0 |
| 9b | Đổi lại mục 9: bảng trạng thái mặc định HIỆN (bảng chú thích vẫn mặc định ẩn) | Đã làm ở 2.3.0 |

| 15 | Vùng vào lệnh thay cho 1 giá: MUA từ giá đóng nến tín hiệu xuống tới EMA21 (BÁN ngược lại), vẽ dải xanh nhạt; quy tắc "không đuổi": giá đã chạy quá giá đóng + 0,3 ATR thì bỏ lệnh đó. SL giữ nguyên giá, khối lượng tính theo giá vào xấu nhất trong vùng. Cần kiểm thử (vào bằng lệnh chờ trong vùng so với vào ngay) | Chờ chốt, cần kiểm thử |
| 16 | Mũi tên tách riêng cho MUA/BÁN, từng TP, SL, chỉ đúng điểm tương ứng | Đã làm ở 2.3.1 |
| 17 | Chỉ báo phụ RSI/CCI... mặc định Tắt cho đỡ rối | Đã làm ở 2.3.2 |
| 18 | Mũi tên kẻ ngang, mỗi TP chỉ đúng mức (dải) của nó | Đã làm ở 2.3.3 |
| 19 | Bỏ khung phụ RSI/CCI/... và các dòng giá trị (dùng chỉ báo có sẵn của TradingView) | Đã làm ở 2.3.4 |

## Ghi chú 08/12/2026 (chờ "làm")
- Mặc định KHÔNG hiện dải màu giờ giao dịch (showHrsBar = false).
- Nhận diện mô hình giá và vẽ dự phóng tương lai (đề xuất, chờ "làm"):
  - Mô hình làm trước: đỉnh đôi/đáy đôi, vai-đầu-vai (thuận/ngược), tam giác (cân/tăng/giảm), cờ và cờ đuôi nheo. Tìm bằng đỉnh/đáy xoay (pivot) trong khoảng 100 nến gần nhất.
  - Vẽ: đường nối đỉnh/đáy, đường cổ (neckline) hoặc cạnh tam giác; khi giá phá vỡ thì vẽ nét đứt sang phải tới mục tiêu "đo chiều cao" (measured move = chiều cao mô hình cộng/trừ từ điểm phá vỡ), ghi "mục tiêu dự kiến".
  - Chỉ báo hình khi ĐÃ phá vỡ xác nhận (nến đóng qua đường cổ/cạnh). Tài liệu Giá Bình (Books/05, 07): đỉnh/đáy đôi vào trước phá vỡ thất bại 64-65%, chờ xác nhận còn 3-17% (số không nguồn, cần tự kiểm).
  - Kiểm thử bằng kiem-thu/bt.py trên dữ liệu vàng 15 phút/1 giờ trước khi dùng để lọc hay cộng điểm tín hiệu; nếu không có lợi thì chỉ vẽ để tham khảo.
  - Giới hạn: mô hình giá chủ quan, nhiều cách vẽ; Basic chỉ cho 2 chỉ báo nên phải gộp vào secPhan; thêm hình vẽ làm chậm và rối hơn, nên có ô bật/tắt (mặc định tắt) ở mục 0.
- Bổ sung (09:53): ưu tiên các mô hình phổ biến: 2 đáy / 2 đỉnh, 3 đáy / 3 đỉnh, vai-đầu-vai (thuận/ngược). Thêm đường xu hướng (trendline) tự vẽ: nối 2-3 đáy gần nhất (xu hướng tăng) hoặc đỉnh (giảm), kéo dài sang phải để dự đoán vùng giá tương lai; báo khi giá đóng phá trendline.
- Bổ sung (09:53): ngưỡng cản (kháng cự) và hỗ trợ tự vẽ: gom các đỉnh/đáy xoay gần nhau thành vùng, vẽ 2-3 vùng gần giá nhất mỗi phía, ghi số lần chạm; vùng bị phá thì đổi vai (cản thành hỗ trợ và ngược lại).
- Đề xuất chốt sau kiểm thử (NGHIEN-CUU.md, mục Mô hình giá): (1) GIỮ vùng cản/hỗ trợ (vẽ tham khảo); (2) GIỮ một bộ nhận diện gộp: 2-3 đáy/đỉnh + vai-đầu-vai, chỉ vẽ sau khi phá vỡ, nét đứt tới "mục tiêu tham khảo"; (3) BỎ trendline tự vẽ (trùng EMA + xu hướng khung lớn, chủ quan); (4) không dùng mô hình/vùng làm bộ lọc hay cộng điểm tín hiệu (không có lợi thế); (5) một ô bật/tắt chung ở mục 0, mặc định tắt.
- ĐÃ LÀM ở v2.8.0 (08/12/2026): dải màu giờ mặc định tắt; vùng cản/hỗ trợ; mô hình 2-3 đáy/đỉnh + vai-đầu-vai; bỏ trendline.

## Chờ chốt cho v2.8.9 (08/12/2026): thông tin bản quyền
- Muốn: "secPhan, @phucduckhanh" hiện trên biểu đồ, bấm được, dẫn sang Telegram.
- Giới hạn: Pine Script không tạo được link bấm trên biểu đồ (nhãn, bảng, tooltip chỉ là chữ). Đề xuất: dòng chữ nhỏ ở góc + rê chuột hiện "t.me/phucduckhanh"; dòng đầu code đổi MPL 2.0 thành "© 2026 phucduckhanh. Bảo lưu mọi quyền".
- Đã xác nhận: Telegram @phucduckhanh. ĐÃ LÀM ở v2.8.9 (đặt Trên giữa vì Dưới giữa bị biểu tượng sự kiện che).

## Chờ "làm" (09/12/2026): cổ phiếu Việt Nam và đổi sàn — làm một lượt, giữ tên phiên bản cố định (người dùng ghi "1.8.9", hiểu là v2.8.9 hiện tại)
- **T+2:** mua hôm nay 2 ngày sau mới bán được, nhưng tín hiệu khung 15m/30m vẫn báo SL/TP trong ngày. Đề xuất: với cổ phiếu VN dùng tín hiệu từ khung 1 ngày trở lên, hoặc ghi rõ "khung trong ngày không phù hợp vì T+2"; SL chạm trước T+2 chỉ cảnh báo, chưa tính đóng lệnh.
- **Cổ phiếu VN báo cả MUA và BÁN (09/12, người dùng chốt):** người dùng có sẵn cổ phiếu nên có thể bán trong phiên rồi mua lại (giao dịch T0 bằng hàng có sẵn). Đổi mặc định "Tín hiệu BÁN" cho cổ phiếu VN từ tắt sang bật; nhãn ghi "BÁN hàng có sẵn" (không phải bán khống thật), bảng lưu ý ghi "cần có cổ phiếu đã về tài khoản". Lệnh BÁN rồi MUA lại trong ngày thì không vướng T+2; lệnh MUA rồi BÁN vẫn vướng T+2 (mục trên).
- **Trần/sàn:** giới hạn TP3, TP4 trong biên độ ngày (HOSE ±7%, HNX ±10%, UPCoM ±15%), hoặc ghi chú khi TP vượt trần.
- **Bước giá, tách theo sàn:** HOSE: giá dưới 10.000 đ bước 10 đ; 10.000–49.950 đ bước 50 đ; từ 50.000 đ bước 100 đ. HNX và UPCoM: bước 100 đ. Làm tròn SL, TP theo đúng sàn của mã.
- **Biên độ, giờ theo sàn:** HOSE ±7%, đóng 14:45 (ATC 14:30–14:45); HNX ±10%, đóng 15:00; UPCoM ±15%. Bảng lưu ý và giới hạn TP dùng đúng sàn.
- **Đổi sàn sang Pepperstone:** khi đã giao dịch ở Pepperstone thì đổi biểu đồ sang PEPPERSTONE:XAUUSD; kiểm lại nhận diện loại mã (BTC trên Pepperstone là CFD, tính theo lot) và cỡ hợp đồng.
- (Đã có từ trước) #4 lọc khối lượng cho cổ phiếu VN, chỉ thêm nếu kiểm thử tốt.

- **ĐÃ LÀM 09/12/2026 (vẫn tên v2.8.9, bản lưu TradingView số 82):** BÁN hàng có sẵn cho cổ phiếu VN; T+2 cho lệnh MUA (khoá đóng lệnh tới ngày T+2, cảnh báo thủng SL, chưa trừ ngày lễ); bước giá theo sàn HOSE/HNX/UPCoM; TP vượt trần/sàn hôm nay có ghi chú (khung trong ngày); crypto của sàn CFD (Pepperstone...) tính theo lot 0,01. Đã kiểm tra trên FPT, HPG, VNM (HOSE), SHS (HNX), PEPPERSTONE:BTCUSD, OANDA:XAUUSD.
- Còn chờ: đổi biểu đồ sang PEPPERSTONE:XAUUSD khi đã giao dịch ở Pepperstone (chỉ cần đổi mã, code đã hỗ trợ); #4 lọc khối lượng cần kiểm thử dữ liệu VN.
- Lưu ý: gói Basic không xem được khung trong ngày (15m, 1h) cho cổ phiếu HOSE/HNX trên TradingView, chỉ xem khung ngày.

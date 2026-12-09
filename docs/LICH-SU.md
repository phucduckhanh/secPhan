# secPhan — chỉ báo giao dịch ngắn hạn cá nhân (TradingView)

Pine Script v6, dùng chung cho vàng, ngoại tệ, cổ phiếu, crypto. Vào lệnh tay (Exness cho vàng, công ty chứng khoán cho cổ phiếu).
Công cụ hỗ trợ phân tích, không phải lời khuyên đầu tư.

- File mới nhất: `secPhan_v2.8.9.pine`. Kết quả nghiên cứu: `NGHIEN-CUU.md`; mã kiểm thử: `kiem-thu/`. Bản cũ (PDK Scalp XAU 1.0.0, 1.1.0) giữ để đối chiếu.
- Trên TradingView: script tên **secPhan** (tài khoản phucduckhanh). Gói Basic chỉ lưu được 1 script và 2 chỉ báo/biểu đồ, nên mỗi bản mới được lưu đè lên script này.
- Đánh số `A.B.C`: A đổi nền lớn, B thêm chức năng, C sửa lỗi/chỉnh nhỏ.

## Cài đặt / cập nhật
1. TradingView → **Pine Editor** → mở script **secPhan** (hoặc tạo mới: Tạo mới → Chỉ báo).
2. Xoá hết, dán toàn bộ file `.pine` mới nhất → **Lưu** (Cmd+S). Biểu đồ tự cập nhật.
3. Thêm vào biểu đồ: **Các chỉ báo** → **Tập lệnh của tôi** → **secPhan**.
4. **Vốn tài khoản** (Cài đặt → mục 4): để 0 (mặc định) thì dùng được mọi khung (M5, M15, H1, H4, D…), không giới hạn lệnh/ngày, lot nhỏ nhất. Nhập vốn (vàng = USD, cổ phiếu VN = VND) thì giới hạn 4 lệnh/ngày, dừng sau 2 thua, tính lot theo 1% và báo đỏ khi vượt rủi ro. Lọc giờ mặc định Tắt; bảng ghi chú giờ hoạt động mạnh 14:00-02:00 (mạnh nhất 19:00-23:00 giờ VN).
5. Cảnh báo về điện thoại: đồng hồ báo thức → Điều kiện **secPhan** → **Any alert() function call**.

## Tự động theo loại mã (mặc định)
| | Vàng / bạc | Ngoại tệ | Cổ phiếu VN | Cổ phiếu nước ngoài | Crypto |
|---|---|---|---|---|---|
| Đơn vị khối lượng | lot (vàng 100 oz, bạc 5000 oz), bước 0,01 | lot 100.000, bước 0,01 | cổ phiếu, bước 100 | cổ phiếu, bước 1 | đơn vị, bước 0,0001 |
| Lọc phiên 14:00-02:00 giờ VN | Có | Có | Không | Không | Không |
| Tín hiệu BÁN | Có | Có | **Không** (không bán khống) | Có | Có |
| Khung lớn lọc xu hướng | 1-15 phút → 1 giờ · 1 giờ → 4 giờ · 4 giờ → ngày · ngày → tuần ||||

## Cách ra tín hiệu (MUA; BÁN đối xứng)
| Bước | Điều kiện |
|---|---|
| Xu hướng | EMA21 > EMA50 và +DI > −DI (bắt buộc, từ 2.1.0) |
| Nhịp hồi | Trong 5 nến gần nhất giá đã chạm EMA21 |
| Xác nhận | Nến tăng, đóng trên EMA21 và trên đỉnh nến trước, thân ≥ 50% |
| Điểm setup 0-100 | Khung lớn tăng 25 · EMA21>50>200 20 · giá trên EMA200 10 · hồi sâu tới EMA50 10 (nông 5) · thân nến 15 · RSI 45-70 10 · biến động bình thường 10. Báo khi ≥ 60 |
| SL | Dưới đáy 10 nến + 0,2 ATR, trong khoảng 0,7-2,5 ATR |
| TP | 1R · 1,5R · 2R · 3R, mỗi mức chốt 1/4; chạm TP1 dời SL về hoà vốn, TP2 dời lên TP1 |
| Bộ chuẩn vốn | Rủi ro 1%/lệnh · tối đa 4 lệnh/ngày · dừng sau 2 lệnh thua · lệnh vượt rủi ro: báo đỏ trên bảng (bật "bỏ qua" nếu muốn ẩn) · không nhồi lệnh |

Tín hiệu chỉ xuất hiện khi nến đã đóng (không vẽ lại), một lệnh tại một thời điểm.

## Bảng trạng thái và thống kê
Kết quả các tín hiệu trên lịch sử đang tải: số lệnh, tỷ lệ chạm TP1, tổng R, sụt giảm lớn nhất, lãi/lỗ ước tính, số lệnh bị bỏ qua vì vượt rủi ro.
Giới hạn: chưa tính spread, trượt giá, phí; nến chạm cả SL và TP thì tính SL. Kết quả quá khứ không bảo đảm tương lai.

## Lịch sử phiên bản
- **2.5.5** (08/12/2026): nhãn kế hoạch ghi sẵn việc cần làm: TP1 "chốt 1/4, kéo SL về giá vào", TP2 "chốt 1/4, kéo SL lên TP1", TP3 "chốt 1/4, giữ SL ở TP1", TP4 "chốt hết", SL "chạm thì đóng hết"; khi đã chạm ghi ✓ và SL hiện tại. Trên Exness: chia 4 lệnh mỗi lệnh 1 TP (TP tự khớp) hoặc 1 lệnh rồi đóng một phần.
- **2.5.6** (08/12/2026): đổi chữ "giờ mạnh" thành "giờ giao dịch mạnh" (14:00–02:00 giờ VN, mạnh nhất 19–23h); nhãn tín hiệu ngoài khung này ghi "ngoài giờ giao dịch mạnh" (chỉ là ghi chú, không chặn lệnh); giờ ghi dạng 14:00.
- **2.5.7** (08/12/2026): nhãn TP1 ghi "chốt 1/4, kéo SL về giá MUA (giá vào)" (lệnh bán ghi BÁN), TP2 ghi "chốt 1/4, kéo SL về TP1 (giá TP1)"; khi đã chạm ghi "SL nay ở giá MUA (…)" / "SL nay ở TP1 (…)".
- **2.6.0** (08/12/2026): dải ô vuông dưới đáy biểu đồ, mỗi ô một nến (khớp trục thời gian): xám = nghỉ, xanh nhạt = mở nhưng không mạnh, xanh vừa = giờ giao dịch mạnh (14:00–02:00 VN), xanh đậm = mạnh nhất (19:00–23:00 VN). Vàng/ngoại tệ tính giờ mở cửa theo giờ New York (tự đổi giờ hè/đông). Cổ phiếu VN: ATO/ATC đậm nhất; cổ phiếu Mỹ: 30 phút đầu/cuối. Bảng dòng "Giờ giao dịch" chỉ còn chú thích 4 màu, có ▶ ở trạng thái hiện tại; rê chuột xem giờ chi tiết. Bật/tắt ở mục 0. Lưu ý: khi thị trường nghỉ, TradingView không vẽ nến nên ô xám hiếm khi thấy.
- **2.6.1** (08/12/2026): nhãn MUA/BÁN ghi đúng chú thích "giờ giao dịch mạnh nhất / mạnh / không mạnh" (bỏ "ngoài giờ giao dịch mạnh"); màu nhãn đậm nhạt theo dải giờ: mạnh nhất màu đậm, mạnh nhạt vừa, không mạnh nhạt (chữ tối). Khung từ 1 ngày trở lên không ghi giờ.
- **2.7.0** (08/12/2026): giao diện điện thoại. Mục 0 "Giao diện": Tự động (mặc định; biểu đồ hiện dưới 80 nến, như app iPhone, thì dùng kiểu gọn) / Máy tính / Điện thoại. Kiểu gọn: bảng 4 dòng (trạng thái, lệnh + SL, lỗ nếu chạm SL, giờ giao dịch), chữ nhỏ, nhãn cách vùng lệnh 6 nến thay vì 18. Cài đặt biểu đồ: lề dưới 0% để dải giờ nằm dưới chữ TradingView, sát trục thời gian.
- **2.7.1** (08/12/2026): bảng kiểu điện thoại chỉ còn trạng thái và đúng các dòng giá như nhãn (TP4, TP3, TP2, TP1, MUA/BÁN, SL, xếp theo giá), mỗi dòng tô màu như nhãn, chữ đậm cỡ small; nhãn trên biểu đồ ở điện thoại cỡ small.
- **2.7.2** (08/12/2026): sắp lại Cài đặt: mục 0 Hiển thị nhanh (tín hiệu đã xảy ra, dải màu giờ, bảng trạng thái, bảng chú thích, giao diện), 1 Tín hiệu (điểm vào), 2 Quản lý vốn, 3 Xu hướng, 4 SL/TP, 5 Phiên, 6 Hiển thị. Bảng trạng thái mặc định TẮT. Giao diện Tự động: dưới 150 nến thì dùng kiểu gọn (iPhone và iPad); số nến chỉnh được.
- **2.8.0** (08/12/2026): ô mới ở mục 0 "Hiện mô hình giá và vùng cản/hỗ trợ" (mặc định tắt, chỉ vẽ tham khảo, không đổi tín hiệu): 2 vùng cản (đỏ) và 2 vùng hỗ trợ (xanh) gần giá nhất, gom từ ≥2 đỉnh/đáy trong 300 nến, ghi số lần chạm; mô hình 2-3 đáy/đỉnh và vai-đầu-vai (thuận/ngược) chỉ vẽ khi nến đóng phá đường cổ, nét đứt tới mục tiêu tham khảo = chiều cao mô hình. Bỏ trendline tự vẽ (trùng EMA). Dải màu giờ mặc định tắt. Kiểm thử: NGHIEN-CUU.md, kiem-thu/pat.py.
- **2.8.1** (08/12/2026): nhãn mô hình thành nhãn ngang như MUA/BÁN (cùng cỡ chữ), đặt ở cuối nét đứt; chữ đổi thành "2 đáy · giá có thể lên tới X (tham khảo)" / "… xuống tới X".
- **2.8.2** (08/12/2026): đường tới giá mục tiêu của mô hình đổi từ nét đứt sang mũi tên liền.
- **2.8.3** (08/12/2026): mô hình tự giải thích trên biểu đồ: nhãn Đáy 1/2/3 (Đỉnh, Vai trái/Đầu/Vai phải) tại từng điểm, đường cổ liền có nhãn giá, mũi tên 2 đầu "cao X" đo chiều cao, mũi tên thẳng đứng từ đường cổ "+X (bằng chiều cao)" tới nhãn "mục tiêu … (tham khảo)". Giữ 2 mô hình gần nhất.
- **2.8.4** (08/12/2026): nhãn Đáy/Đỉnh/Vai/Đầu màu xám, nhỏ; bỏ chữ "cao"/"+X" giữa vùng nến, gom vào một nhãn "mục tiêu … / đường cổ … + chiều cao …" luôn nằm bên phải nến mới nhất, nối bằng nét chấm; chữ vùng cản/hỗ trợ dời sang bên phải nến. Kiểm thử tam giác/nêm/cờ/cốc tay cầm: kém, không thêm (NGHIEN-CUU.md, kiem-thu/pat2.py).
- **2.8.5** (08/12/2026): vùng cản/hỗ trợ dài từ lần chạm đầu tiên (trong 300 nến) tới ngay sau nến mới nhất: mức được tôn trọng lâu thì dài, mức mới thì ngắn; chữ "Cản/Hỗ trợ … · n lần" ở mép phải. Bảng iPhone và nhãn MUA/BÁN/SL/TP giữ nguyên.
- **2.8.6** (08/12/2026): khi SL đã kéo về giá MUA/BÁN (sau TP1) hoặc về TP1 (sau TP2), nhãn SL treo ngay dưới (lệnh mua) / trên (lệnh bán) nhãn trùng giá, không còn bị che.
- **2.8.7** (08/12/2026): bỏ lặp TP: nhãn bên trái (lúc chạm) ghi việc cần làm theo câu đã thống nhất "chốt 1/4, kéo SL về giá MUA (…)" / "kéo SL về TP1 (…)"; nhãn bên phải sau khi chạm chỉ còn "✓ TPx giá · đã chạm".
- **2.8.8** (08/12/2026): SL trùng giá MUA/BÁN (sau TP1) hoặc TP1 (sau TP2): nhãn SL lệch xuống (mua) / lên (bán) 1 ATR, nối về đúng mức SL bằng đường gấp khúc vuông góc màu đỏ.
- **1.0.0** (09/12/2026, đánh số lại lần 2): người dùng chọn đưa phiên bản về 1.0.0 cho cả TradingView và robot MT5; bản này gồm toàn bộ thay đổi 1.0.1 → 1.1.6 ghi bên dưới. Thêm: TP chưa chạm xanh lá cây như bảng giá (xanh lơ trùng màu giá sàn), khung mục tiêu TP1 đậm nhất nhạt dần tới TP4, TP đã chạm (nhãn, đường, mũi tên) xanh lá sẫm; mặc định vẽ 20 lệnh cũ (trước 8). Release GitHub "secPhan v1.0.0" được ghi đè bằng bản mới, các release khác xoá bỏ.
- **1.1.0** (09/12/2026): sửa logic theo kiểm thử vàng nến 1 phút 01/2020–11/2026 (người dùng thấy lệnh ở khung 15 phút hay dính SL rồi giá quay lại). Thêm cách chốt lời "SL kéo theo ATR" (mặc định, 3 ATR, cả lệnh đóng một lần; TP1–TP4 để tham khảo; vẫn chọn được 4 TP như cũ); khung dưới 4 giờ chỉ vào lệnh khi H4 và ngày cùng hướng (EMA50); TradingView cảnh báo khi xem vàng/ngoại tệ/CFD ở khung dưới 1 giờ. Robot MT5: một lệnh không TP, kéo SL mỗi nến mới. Kết quả kiểm thử: secPhan 15 phút −0,05R/lệnh (2020–23); H4 SL kéo +0,20R / +0,35R (2020–23 / 2024–26); "quét SL rồi đánh ngược" lỗ ở mọi khung nên không thêm.
- **1.1.6** (09/12/2026): Nhãn TP có mũi tên mảnh: TP chưa chạm chỉ vào mép phải khung màu, TP đã chạm mũi tên thẳng ngang chỉ đúng điểm chạm. Đường TP chưa chạm không kẻ xuyên qua khung màu, đường TP đã chạm chỉ kẻ từ nến chạm, đường và mũi tên cùng màu xám xanh với nhãn. Màu khuyến nghị khác màu nến: BÁN hồng sẫm, TP xanh lơ, vùng rủi ro cam nhạt (MUA xanh dương, SL cam giữ nguyên). TP đã chạm ghi ngày chạm và việc đã làm ngay trong nhãn TP (thay cho nhãn riêng ở nến chạm), đổi màu xám xanh. Nhãn MUA/BÁN và nhãn tóm tắt lệnh đã qua ghi thời điểm vào, thời điểm chạm từng TP/SL (khung ngày ghi ngày, khung trong ngày ghi cả giờ). Nhãn lệnh đã qua luôn nằm trong vùng nhìn thấy để thang giá không bị giãn. Nhãn lệnh đã qua gọn còn 2 dòng (lệnh, ngày vào → kết quả; ngày chạm từng TP/SL), rê chuột xem đủ chi tiết, để không chồng nhau và không che nến. Nhãn "đảo chiều" đổi thành "Đảo chiều trong khuyến nghị" (đảo chiều của lệnh đang chạy, không phải xu hướng chung), màu tím nhạt, đặt ngoài khung màu của lệnh, mũi tên mảnh chỉ thẳng vào nến, dừng cách râu nến 1 thân nến. Tên script trên TradingView đổi theo số phiên bản. Robot chỉ đổi số phiên bản.
- **1.1.5** (09/12/2026): nhãn tóm tắt lệnh đã qua né cả nến, khung màu và nhãn khác: đặt trên đỉnh hoặc dưới đáy đoạn nến nằm dưới nhãn, chọn phía gần giá vào hơn. Robot chỉ đổi số phiên bản.
- **1.1.4** (09/12/2026): SL màu cam (không trùng đỏ của BÁN), nhãn "đảo chiều" màu tím; nhãn tóm tắt lệnh đã qua ghi ngày vào → đóng, mỗi lệnh một màu (nhãn và đường dẫn cùng màu). Robot chỉ đổi số phiên bản.
- **1.1.3** (09/12/2026): lệnh đã qua chỉ còn một nhãn tóm tắt mờ (ẩn nhãn TP/SL/đảo chiều lẻ), tự xếp lên/xuống để không chồng nhau, đường gấp vuông (ngang rồi dọc) chỉ về đúng điểm vào. Robot chỉ đổi số phiên bản.
- **1.1.2** (09/12/2026): lệnh đã qua: nhãn thông tin và mũi tên mờ bớt để không che nến; khung màu giữ nguyên. Robot chỉ đổi số phiên bản.
- **1.1.1** (09/12/2026): MUA bật đáy mặc định TẮT ở cả TradingView và robot (đang nghiên cứu). Sửa thiếu khung màu ở lệnh cũ: xoá trọn từng lệnh cũ (nhãn, mũi tên, khung, đường) theo số lệnh giữ lại; lệnh đóng nhanh khung rộng ít nhất 3 nến.
- **1.1.0** (09/12/2026): thêm tín hiệu MUA bật đáy (Williams VIX Fix hết vùng hoảng loạn + nến tăng + khối lượng ≥ 1,5x TB 20 nến), nhãn xanh ngọc ghi kèm mẫu nến. TradingView bật mặc định, robot MT5 tắt mặc định (InpBounce) tới khi chạy thử demo. Lệnh BÁN giữ nguyên.
- **1.0.1** (09/12/2026): cổ phiếu VN mặc định báo cả MUA và BÁN như sàn quốc tế (nhãn "BÁN" thay cho "BÁN hàng có sẵn"); MUA vẫn theo T+2. Robot không đổi logic, chỉ đổi số phiên bản.
- **1.0.0** (09/12/2026): đánh số lại từ 1.0.0 khi chuyển lên GitHub, tiếp nối 2.8.9. Có robot MT5 cùng logic (mt5/secPhan.mq5, docs/LOGIC.md); bỏ giới hạn số lệnh/ngày và dừng sau N lệnh thua, thay bằng giới hạn lỗ ngày % (mặc định 3%).
- **2.8.9** (08/12/2026): bản quyền: dòng "secPhan v2.8.9 · © @phucduckhanh" (chữ đậm, cỡ vừa, xanh thương hiệu) ở trên giữa biểu đồ (dưới giữa bị biểu tượng sự kiện TradingView che), rê chuột/chạm hiện "Telegram: t.me/phucduckhanh"; vị trí đổi được trong mục 6. Dòng đầu code đổi MPL 2.0 → "© 2026 phucduckhanh. Bảo lưu mọi quyền." Pine không tạo được link bấm. Cùng bản: lệnh đã đóng (SL, hoà vốn, TP4) giữ nhãn TP/SL màu xám, nhãn MUA/BÁN thêm "ĐÃ ĐÓNG (SL −1.00R)"; nhãn xám xoá khi có tín hiệu mới (trước đây nhãn TP/SL bị xoá nên trông như khuyến nghị thiếu TP/SL). Một script dùng chung nên mọi khung thời gian giống nhau. Sửa thêm cùng ngày (vẫn giữ tên 2.8.9): (1) biểu đồ 15m/30m không thấy TP/SL vì trên biểu đồ còn chạy BẢN CŨ của script (TradingView không tự thay bản đang gắn trên biểu đồ khi lưu bản mới) — đã gỡ bản cũ, gắn bản mới, lưu bố cục; (2) lệnh đã đóng: SL, giá vào, TP1–TP4 gom vào MỘT nhãn xám nhiều dòng xếp theo giá, ghi "✓ đã chạm / chưa chạm", hết chồng chữ ở 5m và hết bị đẩy khỏi khung nhìn; (3) lệnh đang chạy: thang giá tự giãn để thấy đủ SL và TP4 ở mọi khung. Lưu ý: nếu từng kéo thang giá bằng tay thì nhấp đúp vào thang giá để bật lại tự giãn. Đã kiểm 5m, 15m, 30m, 1h, 4h, 1D trên XAUUSD.
  - Bổ sung 09/12/2026 (vẫn giữ tên 2.8.9, bản lưu TradingView số 82): cổ phiếu VN báo cả MUA và "BÁN hàng có sẵn" (cần cổ phiếu đã về tài khoản, không phải bán khống); lệnh MUA theo T+2 (ô bật/tắt ở mục 1): trước ngày T+2 chưa đóng lệnh dù chạm SL/TP, nhãn ghi "bán được từ dd/MM", thủng SL thì cảnh báo, tới T+2 mở cửa dưới SL thì đóng ở giá mở cửa (chưa trừ ngày lễ); SL/TP làm tròn theo bước giá của sàn (HOSE 10/50/100đ theo mức giá; HNX, UPCoM 100đ), SL làm tròn ra xa giá vào, TP về phía giá vào; khung trong ngày ghi chú TP vượt trần/sàn hôm nay (HOSE ±7%, HNX ±10%, UPCoM ±15%), rê chuột nhãn vào lệnh xem trần/sàn; crypto của sàn CFD (Pepperstone, OANDA, Exness...) tính theo lot 0,01 như MT5. Đã kiểm FPT, HPG, VNM, SHS (khung ngày; gói Basic không mở khung trong ngày cho cổ phiếu VN), PEPPERSTONE:BTCUSD 15m, OANDA:XAUUSD 15m.
- **2.5.4** (08/12/2026): cột nhãn MUA/BÁN, TP, SL cách mép phải vùng lệnh đúng 18 nến (trước tính từ nến tín hiệu); vùng lệnh dài thêm thì cột nhãn lùi theo.
- **2.5.3** (08/12/2026): nhãn MUA/BÁN, TP1–TP4, SL xếp thẳng một cột cách nến tín hiệu 18 nến (lệnh chạy lâu thì cột lùi theo, luôn bên phải vùng lệnh); đường chỉ dẫn kéo tới cột nhãn; đường TP vạch liền.
- **2.5.2** (08/12/2026): nhãn MUA/BÁN/bỏ qua đặt cách nến tín hiệu 18 nến (trước 8), tách khỏi vùng lệnh.
- **2.5.1** (08/12/2026): nhãn và mũi tên MUA dùng xanh dương (màu ENTRY cũ), xanh lá chỉ dành cho TP; bỏ nhãn ENTRY trên biểu đồ (giá vào ghi ở nhãn MUA/BÁN, số lot và "chưa nhập vốn" xem ở bảng); bảng trạng thái mặc định Dưới phải; chú thích viết lại (mũi tên ngang, bỏ dòng ENTRY).
- **2.5.0** (08/12/2026): thêm ô "Hiện các tín hiệu đã xảy ra" ở đầu Cài đặt (mục 0), mặc định Tắt: chỉ vẽ lệnh gần nhất cho gọn; bật thì vẽ thêm lệnh cũ (số lượng ở mục 6). Thống kê vẫn tính toàn bộ lịch sử.
- **2.4.4** (08/12/2026): bảng tự đổi 2 dòng cuối theo mã đang mở: "Giờ giao dịch (giờ VN)" kèm trạng thái đang mở/đóng/giờ mạnh, và "Lưu ý <mã>". Vàng/bạc/ngoại tệ: 24/5, mạnh 14:00–02:00 (nhất 19–23h), cỡ lot, swap, tin Mỹ. Cổ phiếu VN theo sàn: giờ HOSE 9:00–11:30, 13:00–14:45 (ATO/ATC), HNX/UPCoM đến 15:00, biên độ ±7%/±10%/±15%, lô 100, không bán khống, T+2. Cổ phiếu Mỹ: giờ mở cửa tự quy đổi theo giờ mùa hè/đông. Crypto: 24/7.
- **2.4.3** (08/12/2026): ENTRY giữ màu xanh dương cũ; mũi tên của nhãn MUA xanh, BÁN đỏ (cùng màu nhãn); "Lọc theo phiên" mặc định Tắt, bảng thêm dòng "Giờ hoạt động mạnh (VN)" 14:00–02:00, mạnh nhất 19:00–23:00, báo đang trong/ngoài giờ mạnh; nhãn tín hiệu ngoài giờ mạnh ghi chú.
- **2.4.2** (08/12/2026): nhãn và đường ENTRY của lệnh đang chạy theo màu lệnh (MUA xanh, BÁN đỏ), chữ ghi "ENTRY MUA/BÁN giá · lot".
- **2.4.1** (08/12/2026): sửa theo đúng ý "mọi khung" = khung thời gian: lọc giờ 14:00-02:00 lại bật như cũ nhưng chỉ cho khung ≤ 1 giờ (H4, D không lọc giờ), không phụ thuộc vốn. Kiểm trên XAUUSD (lịch sử TradingView, chưa trừ spread): M5 92 lệnh +0,32R/lệnh; H1 114 lệnh +0,12R; H4 162 lệnh +0,28R; D 364 lệnh +0,12R. Lỗ tới SL với 0,01 lot: M5 8,5 · H1 46 · H4 100 · D 246 USD.
- **2.4.0** (08/12/2026): Vốn mặc định 0 = chưa nhập: báo tín hiệu mọi giờ, mọi khung, không giới hạn lệnh/ngày, lot nhỏ nhất. Nhập vốn thì áp lọc phiên, giới hạn ngày, tính lot, cảnh báo vượt rủi ro. Tín hiệu ngoài giờ 14:00-02:00 ghi "ngoài giờ tốt". XAUUSD 1h: mọi giờ 158 lệnh, +0,06R/lệnh, sụt 12,4R; có lọc phiên 113 lệnh, +0,10R/lệnh, sụt 9,5R.
- **2.3.10** (08/12/2026): bảng trạng thái: tiêu đề "secPhan" chữ đậm màu xanh nút MUA của TradingView, viền bảng cùng màu dày hơn, vị trí mặc định Giữa trái (không bị logo TradingView che); dòng đỏ gọn "⚠ SL vượt rủi ro · 24.86 USD (2.5% vốn)".
- **2.3.9** (08/12/2026): mũi tên chỉ điểm nét mảnh, màu xanh dương nhạt (không nhầm với nến).
- **2.3.8** (08/12/2026): "Bỏ qua lệnh vượt rủi ro" mặc định TẮT (vẫn báo tín hiệu SL xa); bảng thêm dòng "Lỗ nếu chạm SL (lệnh gần nhất)", chữ đỏ đậm "⚠ VƯỢT RỦI RO" khi lỗ thật vượt mức rủi ro đặt. Lưu ý: "Lãi/lỗ ước tính" vẫn quy đổi 1R = mức rủi ro đặt, nên khi có lệnh vượt rủi ro thì cả lãi lẫn lỗ thực tế đều lớn hơn số hiển thị.
- **2.3.7** (08/12/2026): mọi nhãn thành khung đặc màu, chữ trắng đậm (MUA/TP xanh, BÁN/SL đỏ, bỏ qua xám, đảo chiều cam); mũi tên dày hơn. Pine không cho viền dày quanh nhãn nên dùng nền màu.
- **2.3.6** (08/12/2026): nhãn MUA/BÁN/bỏ qua (kèm ghi chú về hoà vốn) nằm bên phải, cách xa hơn; nhãn TP/SL nằm bên trái, có nền che nến cho dễ đọc; ghi chú đóng lệnh gọn hơn.
- **2.3.5** (08/12/2026): bỏ cột nền xanh trên các nến lịch sử đã chạm TP; nền chỉ nhấp nháy khi giá đang chạy chạm TP (2 nến).
- **2.3.4** (08/12/2026): bỏ khung phụ RSI/Stochastic/CCI/MACD/Volume và 5 dòng giá trị trong bảng (dùng chỉ báo có sẵn của TradingView khi cần); chỉ báo vẽ thẳng trên biểu đồ giá, không còn khung trống.
- **2.3.3** (08/12/2026): mũi tên kẻ ngang; nhãn nằm đúng mức giá: giá vào lệch trái, mỗi TP ngay mức (dải) TP của nó; SL gốc có nhãn riêng; SL đã dời về giá vào/TP1 thì ghi nối vào nhãn đó.
- **2.3.2** (08/12/2026): chỉ báo phụ (RSI/Stochastic/CCI/MACD/Volume) mặc định Tắt; bật ở Cài đặt mục 6 "Chỉ báo phụ". Khung phụ trống thì kéo vạch ngăn xuống để thu nhỏ.
- **2.3.1** (08/12/2026): mỗi nhãn một mũi tên riêng chỉ đúng điểm: giá vào (nhãn đặt phía TP), từng TP xếp bậc thang, SL. (File 2.3.0 được thay bằng 2.3.1.)
- **2.3.0** (08/12/2026): nhãn chữ đậm ghi giá + mũi tên chéo chỉ vào điểm (MUA/BÁN lệch trái, TP/SL lệch phải); chạm TP ghi việc cần làm (chốt 1/4, dời SL) + nền nhấp nháy + thông báo; dấu "⚠ đảo chiều" chỉ tham khảo (kiểm thử: đóng sớm không cải thiện); khung phụ RSI/Stochastic/CCI/MACD/Volume có vùng ngưỡng, bảng thêm 5 dòng giá trị; bảng trạng thái mặc định hiện; ô bật/tắt bảng ở đầu Cài đặt. Chỉ báo chuyển sang dạng có khung phụ: lần đầu phải thêm lại vào biểu đồ.
- **2.2.0** (08/12/2026): đánh dấu bằng tam giác (▲ MUA dưới nến, ▼ BÁN trên nến, tam giác nhỏ khi chạm TP, ✕ khi chạm SL); tín hiệu bị bỏ qua vì vượt rủi ro hiện tam giác xám "bỏ qua" (rê chuột xem số tiền rủi ro thật); vùng mục tiêu chia 4 dải TP1 nhạt → TP4 đậm; đường giá vào/SL mảnh hơn; nhập đòn bẩy và mức stop out, bảng hiện ký quỹ và mức ký quỹ nếu chạm SL; dòng tên "secPhan v2.2.0"; hai bảng mặc định ẩn (trạng thái dưới trái, chú thích trên phải).
- **2.1.2** (08/12/2026): dòng tên chỉ báo trên biểu đồ chỉ còn "secPhan" (không in hàng loạt thông số).
- **2.1.1** (08/12/2026): chú thích chữ cỡ Vừa, mặc định đặt giữa bên trái; 8 vị trí chọn cho mỗi bảng. TradingView không cho kéo bảng bằng chuột.
- **2.1.0** (08/12/2026): thêm lọc hướng DMI (+DI/−DI); khung 1-5 phút lọc theo 1 giờ; bảng báo khung đã/chưa kiểm thử. Dựa trên kiểm thử dữ liệu vàng (xem NGHIEN-CUU.md).
- **2.0.0** (08/12/2026): đổi tên thành secPhan, dùng chung mọi mã (tự nhận loại mã, đơn vị khối lượng, phiên, bán khống, khung lớn); bỏ qua lệnh vượt rủi ro (mặc định bật); ghi chú cho từng thông số.
- **1.1.0** (08/12/2026): vẽ lại cho dễ nhìn (vùng rủi ro/mục tiêu, nhãn gọn), thêm bảng chú thích.
- **1.0.0** (08/12/2026): bản đầu tiên PDK Scalp XAU.

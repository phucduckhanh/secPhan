# Đặc tả logic secPhan (dùng chung TradingView và MT5)

Tài liệu này là "nguồn gốc" của logic giao dịch. `tradingview/secPhan.pine` và `mt5/secPhan.mq5` phải làm đúng như mô tả dưới đây. Sửa logic thì sửa tài liệu này trước, rồi sửa cả hai bản trong cùng một commit.

Phiên bản: v3.5.0 (11/12/2026: TradingView mỗi khung tự đánh giá, ô Lọc khung trên; robot không đổi. 11/12/2026: thêm khung lướt 1' và 5' độc lập. 10/12/2026: bộ TradingView + robot MT5 cùng chạy logic v3.x "lướt trong phiên". Phần v2.x, v1.x bên dưới để tham khảo).

## Logic v3.x (TradingView + MT5): lướt trong phiên, chuẩn chung mọi thị trường

Căn cứ: kiểm thử s24–s30 (kiem-thu/2026-12): vàng m15 2020–11/2026, BTC m15 2018–12/2026, 17 cổ phiếu Mỹ nến ngày, 30 cổ phiếu VN nến ngày 2010–2026, 26 cổ phiếu VN nến 1 phút 2026; có phí.

1. Chế độ: "Tự động theo khung biểu đồ" (mặc định): biểu đồ dưới 1 ngày → LƯỚT; biểu đồ Ngày trở lên → NẾN NGÀY. Chọn tay được.
2. Lướt: khung lướt "Theo biểu đồ" (mặc định: biểu đồ 15'/30'/45'/1 giờ thì lướt đúng khung đó, khung khác dùng 45') hoặc chọn 15'/30'/45'/1 giờ; khuyên dùng 45'. Supertrend(10, hệ số) trên nến khung lướt ĐÃ ĐÓNG. Quy chiếu = hướng Supertrend(10, 3) của nến khung quy chiếu ĐÃ ĐÓNG gần nhất (`request.security(..., refTf, d[1], lookahead_on)`); tự động: crypto 4 giờ, mã khác 3 giờ; chọn được 1 giờ/90'/2/3/4 giờ (quy chiếu không lớn hơn khung lướt thì không lọc). Khung lướt 15' (v3.1.0, kiểm thử s24–s25): Supertrend hệ số 4, SL 2 ATR, quy chiếu tự động crypto 1 giờ, mã khác 90'.
3. MUA: nến khung lướt đóng làm Supertrend chuyển tăng VÀ quy chiếu đang TĂNG. BÁN ngược lại. Vào ở giá đóng nến tín hiệu. Lật ngược quy chiếu: không vào (chấm xám).
4. Nến ngày: Supertrend(10, hệ số) nến ngày, không lọc (Supertrend tuần và giá so EMA50 ngày chỉ hiện để tham khảo).
5. Tham số theo dòng mã (tắt được):
   - Vàng/bạc, ngoại tệ, CFD khác: lướt hệ số 3, SL 3 ATR; ngày hệ số 3, SL 3 ATR.
   - Crypto: lướt hệ số 2, SL 2 ATR; ngày hệ số 2,5, SL 2 ATR.
   - Cổ phiếu Mỹ, chỉ số: lướt hệ số 3, SL 2 ATR; ngày hệ số 3,5, SL 2 ATR.
   - Cổ phiếu VN: lướt hệ số 3, SL 2 ATR (BÁN = bán hàng có sẵn hoặc tài khoản thứ hai rồi mua lại); ngày hệ số 3, SL 2 ATR.
6. Chiều lệnh "Tự động": cổ phiếu Mỹ và chỉ số CHỈ MUA (từ v3.2.0); mã khác hai chiều (MUA và BÁN), kể cả cổ phiếu VN nến ngày. Nhãn, bảng chỉ ghi MUA / BÁN. Tùy chọn "Chỉ vào lệnh khi vol > MA20 vol" (mặc định tắt; kiểm thử s35: lọc làm tổng lời giảm).
7. Giờ giao dịch (từ v3.2.0 chỉ ghi chú, không lọc lệnh; bỏ ô "Chỉ vào lệnh trong giờ"): trạng thái nghỉ / không mạnh / mạnh / mạnh nhất theo giờ VN. Vàng, ngoại tệ: nghỉ 17:00 thứ Sáu – 18:00 Chủ nhật và 17:00–18:00 mỗi ngày giờ New York; mạnh 14:00–02:00, mạnh nhất 19:00–23:00. Crypto 24/7, mạnh/mạnh nhất như vàng. CP Mỹ 9:30–16:00 New York, mạnh nhất 30 phút đầu/cuối, mạnh 30 phút kế. CP VN 9:00–11:30, 13:00–14:45 (HNX/UPCOM 15:00), mạnh nhất 9:00–9:15 và 14:30–15:00.
8. SL bảo hiểm `giá vào ∓ SL × ATR(14)` khung lướt; thoát khi Supertrend khung lướt đổi chiều ngược lệnh hoặc chạm SL; TP1–TP3 (1R/2R/3R) chỉ tham khảo. Cùng nến có tín hiệu ngược thì vào lệnh mới. Một lệnh mỗi lúc. Khối lượng như mục 7 và 13–16 bên dưới.
9. Hiển thị: bảng thông tin (Khuyên dùng theo dòng mã, ✓ khi khung lướt và quy chiếu THỰC TẾ đúng khuyến nghị, lệch thì cam và ghi cần đổi gì; dòng Vol = vol nến khung lướt so với MA20; hướng quy chiếu, khung lướt, ngày tham khảo; lệnh, thống kê, cỡ lệnh, tham số; cảnh báo khung 15'). Bảng hướng dẫn (mặc định tắt, dưới phải, cùng cỡ chữ; cùng vị trí với bảng thông tin thì nối ngay bên dưới): 5 dòng mã, khung 15', giờ nên giao dịch, cách đọc, quản lý vốn, cảnh báo. Nhãn vào lệnh đặt ngoài SL (nhãn gần nhau cùng phía thì đẩy xa thêm), nhãn đóng ngoài đỉnh/đáy của cả lệnh (đảo chiều cùng nến thì sang phía bên kia), không còn nhãn TP chạm từng nến; vạch mờ chấm ở ranh giới SL / vào / TP1–TP3; cột nhãn khuyến nghị cách nến hiện tại 18 nến, mũi tên ngang chỉ đúng mức giá.

### Bổ sung v3.2.0 (bộ TradingView + robot MT5)
Căn cứ: kiểm thử s53–s62 (kiem-thu/2026-12), cộng R từng lệnh sau phí, BTC/ETH/vàng 2020–11/2026, trung bình các mốc nến 45' lệch 0/15/30 phút.

17. ETH: quy chiếu "Tự động" = KHÔNG lọc (s56/s59: +193R so với +159R khi lọc 4 giờ). BTC giữ quy chiếu 4 giờ, vàng 3 giờ. Ô quy chiếu thêm lựa chọn "Không lọc".
18. Cổ phiếu Mỹ, chỉ số: chiều "Tự động" = chỉ MUA (s54: hai chiều −110R, chỉ MUA +437R). Cổ phiếu VN hai chiều. Không lọc tuần/tháng (s54: mọi bộ lọc tuần/tháng đều giảm lời).
19. Giữ cả lệnh tới khi Supertrend đổi chiều hoặc chạm SL; TP1–TP3 chỉ tham khảo (s60: chốt từng phần giảm lời, năm tệ âm sâu). Không nhồi lệnh, mỗi mã một lệnh (s61: nhồi 1 lần sụt vốn 70%).
20. Quản lý vốn: tổng rủi ro 3% vốn HIỆN CÓ cho cả rổ, chia theo tỷ trọng BTC 50 / ETH 30 / vàng 20 (mã khác 20) cho các mã ĐANG có lệnh: % rủi ro mã X = 3% × w(X) / tổng w các mã đang có lệnh (kể cả X). Chỉ một mã có lệnh thì mã đó dùng cả 3%. KHÔNG giới hạn lỗ ngày. s53: tổng 3% +111%/năm, sụt vốn 52% (1% +39%/20%, 2% +78%/37%, 4% +131%/65%). TradingView: ô Rủi ro mặc định 3%.
21. Tín hiệu ngược quy chiếu (Supertrend khung lướt đổi chiều nhưng quy chiếu ngược): KHÔNG vào lệnh ở tài khoản chính. TradingView vẽ tam giác nhỏ tím nhạt sát nến (v3.2.1; rê chuột xem giá, SL), lệnh đang theo dõi hiện ở cột nhãn bên phải có mũi tên ngang chỉ đúng giá, gửi thông báo "secPhan [ngược quy chiếu, vào tay]", theo dõi như lệnh ảo (thoát khi đổi chiều hoặc chạm SL) và thống kê ở dòng "Ngược quy chiếu (ảo)". Robot chỉ gửi thông báo. s55: lệnh ngược quy chiếu 2020–26 BTC −119R, ETH +50R, vàng −60R, nên chỉ để vào tay bằng tài khoản khác nếu muốn.
22. Bảng "Gọn" (mặc định, cho điện thoại): tiêu đề, Hướng (quy chiếu + khung lướt), Lệnh (giá vào · SL · TP1 hoặc chờ), Giờ (trạng thái giờ giao dịch), Tổng (R sau phí · % thắng · số lệnh). "Đầy đủ" như v3.1 thêm dòng Giờ giao dịch và Ngược quy chiếu.

### Robot MT5 v3.2.0
23. Nến khung lướt dựng từ nến M15 của sàn, gộp theo mốc UTC (giây UTC chia hết cho độ dài khung, tức mốc đầu ngày UTC vì 15/30/45/60/90/180/240 phút đều chia hết 1440), giống dữ liệu kiểm thử. Giờ máy chủ → UTC: "Tự nhận" = nếu máy chủ đang GMT+2 hoặc +3 thì theo giờ hè Mỹ (GMT+3 từ Chủ nhật thứ hai tháng 3 tới Chủ nhật đầu tháng 11, còn lại GMT+2) như Pepperstone; khác thì cố định bằng độ lệch hiện tại. Nến quy chiếu dựng cùng cách. Lưu ý: nến 45' PEPPERSTONE trên TradingView có thể đổi mốc sau các khoảng mất dữ liệu nên vài tín hiệu khác robot (giá gần trùng; s58: BTC rất nhạy mốc nến, ETH và vàng ổn định).
24. Quy chiếu = hướng Supertrend(10,3) của nến quy chiếu ĐÃ ĐÓNG ngay trước nến quy chiếu chứa giờ MỞ nến lướt (như `d[1]` của TradingView). Quy chiếu, tham số, chiều lệnh "Tự động" như TradingView. Từ v3.2.1 robot mặc định Chế độ "Tự động theo mã" (vàng, crypto, ngoại tệ lướt; cổ phiếu, chỉ số nến ngày) và Khung lướt 45 phút, không phụ thuộc khung biểu đồ gắn robot; vẫn chọn được "Theo khung biểu đồ" (M15/M30/H1 lướt đúng khung đó, khung khác 45', Ngày trở lên nến ngày) như TradingView.
25. Vào lệnh thị trường ngay khi nến lướt đóng (nến M15 đầu tiên của nến mới xuất hiện), SL = giá khớp ∓ SL × ATR(14) khung lướt, đặt sẵn trên sàn. Thoát khi Supertrend khung lướt đổi chiều (đóng thị trường) hoặc chạm SL; cùng nến có tín hiệu ngược đúng quy chiếu thì vào lệnh mới. Lệnh bị đóng tay thì chờ tín hiệu kế tiếp.
26. Chia lại vốn (mặc định bật): mỗi phút, nếu rủi ro lệnh đang mở (khối lượng × khoảng giá vào–SL) lệch quá 25% so với mức chia hiện tại (số mã có lệnh đổi, hoặc vốn đổi nhiều) thì đóng bớt một phần, hoặc mở thêm lệnh cùng chiều cùng SL (rủi ro phần thêm tính từ giá hiện tại tới SL). Lô nhỏ nhất vượt mức quá 2 lần thì bỏ lệnh; kiểm spread (≤ 0,25 ATR) và ký quỹ (≤ 50% vốn).
27. Thông báo (MT5 → app điện thoại, gửi một lần từ một biểu đồ nhờ GlobalVariable): vốn dưới 50% vốn gốc (vốn lúc bật robot lần đầu hoặc nhập tay) và vốn tụt 50% từ đỉnh, báo mỗi lần chạm, robot vẫn chạy; mỗi giờ "secPhan ✓ HH:00 · vốn … · N mã có lệnh (…)" theo giờ Việt Nam; tín hiệu ngược quy chiếu; vào/đóng lệnh. Kiểm thử s62: dịch nguyên logic robot sang Python, trùng 100% giờ vào lệnh với mô phỏng v3.2 (BTC 1471/1471, ETH 3142/3142, vàng 503/503 lệnh, 2020–11/2026).

### Bổ sung v3.3.0 (sửa theo nhận xét mã nguồn v3.2.1 và tham khảo bitPhan)
Logic vào/thoát trên biểu đồ bằng khung lướt KHÔNG đổi. Căn cứ: đối chiếu mã, kiểm thử s64–s68 (kiem-thu/2026-12).

28. TradingView, biểu đồ NHỎ hơn khung lướt (vd biểu đồ 15', khung lướt 45'): tín hiệu hiện ở nến 15' đầu tiên sau khi nến 45' đóng; nến đó cũng được tính chạm SL và lời cao nhất (trước đây bị bỏ qua). Quy chiếu lấy theo giờ MỞ nến lướt (nến quy chiếu đã đóng trước nến quy chiếu chứa giờ mở nến lướt), giống robot và giống biểu đồ đúng khung lướt.
29. Thống kê TradingView: tỷ lệ thắng tính trên R SAU phí. Bảng Gọn ghi mức giá đảo chiều: chưa có lệnh thì "đảo chiều khi nến lướt đóng dưới/trên X", có lệnh thì "thoát khi đóng dưới/trên X" (X = đường Supertrend khung lướt).
30. Robot: chỉ coi lệnh đã vào/đã đóng khi máy chủ trả mã thực hiện (DONE/DONE_PARTIAL/PLACED) và vị thế thật trên mã đã hết. Đóng không xong thì KHÔNG mở chiều ngược, thử đóng lại mỗi phút; đóng xong trong nến lướt kế tiếp thì vào chiều mới.
31. Robot: tổng rủi ro 3% là trần CỨNG khi mở lệnh hoặc thêm lệnh: % mã mới = min(phần chia theo tỷ trọng, 3% − rủi ro các mã khác đang chiếm). Các mã khác chia lại xuống, mã mới chia lại lên ở các phút sau. Rủi ro tính theo khoảng giá vào → SL (không phải giá hiện tại → SL). Lệnh thêm khi chia lại vốn qua cùng kiểm tra spread, lô tối đa, ký quỹ như lệnh mở.
32. Robot: báo "secPhan ✓" mỗi giờ và 2 cảnh báo vốn chạy được trên MT5 mới cài (v3.2.x không gửi được vì biến dùng chung chưa được tạo). Biến trạng thái gắn số tài khoản. Chỉ chạy trên tài khoản hedging (Pepperstone MT5 mặc định), tài khoản netting thì báo và không khởi động.
33. Robot: trong Strategy Tester, "Giờ máy chủ = Tự nhận" coi dữ liệu là GMT+2/+3 theo giờ hè Mỹ như Pepperstone (Tester trả độ lệch 0). Sàn khác thì chọn "Cố định".
34. Robot: nhật ký lệnh CSV (MQL5 › thư mục Common › Files › secPhan-nhatky-<số tài khoản>.csv): tín hiệu (giá tín hiệu, giá gửi, giá khớp, trượt giá, spread, SL, % rủi ro), mọi lần khớp vào/ra kể cả SL do sàn đóng (giá, khối lượng, phí, swap, lời/lỗ, lý do), lệnh bị bỏ vì spread, lỗi vào/đóng. Dùng để đối chiếu với TradingView khi chạy demo.
35. Kiểm thử từ v3.3.0 trừ thêm swap (giả định crypto 18%/năm, vàng 4%/năm trên giá trị vị thế tới khi có số Pepperstone): lệnh crypto giữ TB ~0,7 ngày, vàng 1,8 ngày; tổng v3.2 BTC+ETH+vàng +722R còn ~+615R (s65). Phí gấp đôi vẫn +534R (s64). Danh sách mã ưu tiên lướt 45': BTC, ETH, vàng; ADA đạt tiêu chí (dương 2 năm, 6 tháng, cả kỳ) nhưng yếu dần, theo dõi; altcoin khác không thêm (s67–s68).

### Bổ sung v3.5.0 (chỉ TradingView; robot giữ nguyên)
38. Khung tín hiệu = CHÍNH khung đang xem (khung phút/giờ); khung Ngày trở lên dùng nến ngày. Bỏ ô Chế độ / Khung lướt / Khung quy chiếu.
39. Ô "Lọc khung trên" (mặc định TẮT): tắt thì vào lệnh mọi lần Supertrend đổi chiều ở khung đang xem. Bật: 1'–14' cùng phía EMA200 của chính khung; 15' quy chiếu 3 giờ (crypto 4 giờ), ETH 15' EMA200; 30'–1 giờ quy chiếu 3 giờ (crypto 4 giờ), ETH không lọc; 2–4 giờ quy chiếu nến ngày. Biểu đồ 45' bật lọc = đúng lệnh robot.
40. Tham số tự động: dưới 30' Supertrend hệ số 4, SL 2 ATR; từ 30' tới dưới 1 ngày dùng tham số 45' của dòng mã; nến ngày như cũ.
41. TradingView không trừ phí sàn: Tổng R là cộng R chưa trừ phí. Kiểm thử thống kê (docs/NGHIEN-CUU, kiem-thu) vẫn tính phí + swap để chọn tham số cho robot.
42. Hiển thị: mọi nến Supertrend đổi chiều mà không vào lệnh có mũi tên mờ kèm lý do; mức thoát (đường Supertrend) ghi nhật ký mỗi lần dời; bảng hướng các khung trên (1', 5', 15' hệ số 4; 45' hệ số của mã; 3/4 giờ, Ngày hệ số 3).

### Bổ sung v3.4.1 (khung lướt 1' và 5' độc lập, chỉ TradingView)
36. Khung lướt thêm 1 phút và 5 phút; "Theo biểu đồ" tự nhận biểu đồ 1'/5'. Hai khung này ĐỘC LẬP với 45': Supertrend(10, 4) của chính khung đó, SL 2 ATR(14), chỉ MUA khi nến tín hiệu đóng trên EMA200 cùng khung, chỉ BÁN khi đóng dưới; không dùng khung quy chiếu (ô quy chiếu "Tự động" = không lọc; chọn tay vẫn áp dụng). Thoát khi Supertrend khung đó đổi chiều hoặc chạm SL như mọi khung. Khung 15' giữ như cũ (hệ số 4, SL 2 ATR, quy chiếu crypto 1 giờ / mã khác 90').
37. Người dùng yêu cầu (11/12) để tự kiểm chứng. Kiểm thử s73 (2020–11/2026, sau phí + swap, 21 kiểu chiến lược × 16 crypto + vàng + EUR/USD): mọi kiểu ở 1' và 5' đều lỗ trừ ETH phá vùng mở phiên New York; bộ chọn (Supertrend 4 + EMA200) 5': BTC −1.942R, ETH −737R, vàng −276R; 1' lỗ nặng hơn nhiều. Bảng thông tin ghi cảnh báo đỏ. Robot MT5 KHÔNG đổi (vẫn lướt 45'; nến dựng từ M15 nên không chạy được 1'/5'), chỉ đổi số phiên bản cho đúng bộ.

Kết quả kiểm thử v3.0 (tài khoản 1%/lệnh): vàng 45' quy chiếu 3h +15,6%/năm sụt 22%; BTC 45' quy chiếu 4h +33%/năm sụt 27%; vàng + BTC +44–50%/năm sụt 30–37% (2020–26). Khung 15' +24%/năm sụt 73%. CP VN ngày chỉ MUA +26,7%/năm sụt 32% (2012–26). Đóng hết cuối phiên làm mất gần hết lời nên không đóng.

## Logic v2.x (TradingView)

Căn cứ: kiểm thử vàng 1 phút 2020–11/2026 và BTC/USD Bitstamp 1 phút 06/2018–12/2026, có phí (vàng 0,3 USD/oz, BTC 0,06%), mã ở kiem-thu/2026-12 (s1–s6, lib2). Báo cáo: docs/NGHIEN-CUU.md.

1. Xu hướng ngày: nến ngày ĐÃ ĐÓNG gần nhất `close > EMA50(ngày)` thì chỉ MUA, `<` thì chỉ BÁN (`request.security(..., "D", close[1] / ta.ema(close, 50)[1], lookahead_on)`). Tắt được.
2. Supertrend `ta.supertrend(3, 10)` trên khung biểu đồ (khuyên 1 giờ, hoặc 4 giờ).
3. MUA: nến đóng làm Supertrend chuyển từ giảm sang tăng và xu hướng ngày tăng. BÁN ngược lại. Vào ở giá đóng nến tín hiệu.
4. SL bảo hiểm: `giá vào ∓ 3 × ATR(14)` của nến tín hiệu; 1R = khoảng này. Chạm trong nến thì đóng ở SL (nến mở vượt SL thì đóng ở giá mở).
5. Thoát chính: nến đóng làm Supertrend đổi chiều ngược lệnh, đóng ở giá đóng nến đó. Cùng nến có tín hiệu ngược chiều thì vào lệnh mới.
6. Tùy chọn (mặc định tắt): chạm 1R thì chốt 1/2 và dời SL về giá vào.
7. Khối lượng: vốn × % rủi ro / (1R × hợp đồng 1 lot), làm tròn xuống theo bước khối lượng.
8. Chỉ một lệnh mỗi lúc. Thống kê bảng = mọi lệnh đã đóng trên các nến đã tải, chưa trừ phí.

Kết quả kiểm thử (lời TB mỗi lệnh 2020–23 / 2024–26): vàng 1 giờ +0,10R / +0,39R (~60 lệnh/năm), BTC 1 giờ +0,29R / +0,13R (~80–100 lệnh/năm), vàng 4 giờ +0,20R / +0,60R, BTC 4 giờ +0,65R / +0,24R. Tỷ lệ thắng 32–52%. Khung 15 phút không có lợi thế.

### Bổ sung v2.1.0
9. Cặp khung (mục "Cặp khung"): "Tự động theo mã" = cổ phiếu dùng Tuần → Ngày (xu hướng tuần = Supertrend tuần, quyết định nến ngày), mọi mã khác Ngày → 1 giờ; chọn tay được "Ngắn: Ngày → 1 giờ", "Dài: Tuần → Ngày", "Tự chọn". Tín hiệu luôn tính trên nến khung QUYẾT ĐỊNH đã đóng (`request.security(..., lookahead_on)` với `[1]`): xem khung nhỏ hơn thì tín hiệu hiện khi nến khung quyết định đóng; xem khung lớn hơn chỉ có bảng. Tùy chọn 15 phút (mặc định tắt): quyết định nến 15 phút, cần 4 giờ và 1 giờ cùng chiều.
10. Chiều lệnh "Tự động": cổ phiếu chỉ MUA (BÁN lỗ ở 8/9 mã cổ phiếu khi thử), mã khác cả hai.
11. Độ mạnh tín hiệu (chỉ chấm, không đổi lệnh trừ khi bật "Chỉ vào lệnh MẠNH"): ★ nếu khối lượng nến tín hiệu > SMA20 khối lượng; ★ nếu MUA có `đỉnh 50 nến trước − giá vào < 2 ATR` (BÁN: `giá vào − đáy 50 nến < 2 ATR`). ★★ MẠNH, ★ VỪA, · YẾU. Kiểm thử (s8, s9): ★★ tốt nhất ở vàng/BTC 1 giờ và 4 giờ (vàng 1 giờ +0,13R/+0,73R, BTC 4 giờ +1,40R/+0,65R mỗi lệnh), không sao kém nhất; né lệnh gần kháng cự lại làm kém đi. Mặc định vẫn vào mọi lệnh vì tổng R cao nhất.

### Bổ sung v2.2.0
12. Lệnh ngược xu hướng ngày (tùy chọn "Tự động/Bật/Tắt", Tự động = chỉ crypto khi khung quyết định 4 giờ và cặp khung Ngày → …): cho MUA khi ngày dưới EMA50 nếu Supertrend(10,3) nến ngày ĐÃ ĐÓNG đang TĂNG; cho BÁN ngược lại. Kiểm thử s10: BTC 4 giờ lệnh ngược +0,32R/+0,51R, tổng +75,6R/+25,9R (gốc +67,8R/+14,8R); vàng lệnh ngược lỗ. s11: bộ lọc nhanh hơn (EMA20/EMA10 ngày, Supertrend 4 giờ/ngày) không hơn EMA50 ngày.

### Bổ sung v2.3.0
13. Tham số tối ưu theo mã (mặc định bật): vàng/bạc lọc EMA100 ngày; crypto khung 1 giờ Supertrend hệ số 2; crypto khung 4 giờ hệ số 2,5, SL 2 ATR, không lọc ngày; cổ phiếu và chỉ số nến ngày (Tuần → Ngày) hệ số 3,5, SL 2 ATR, không lọc tuần, chỉ MUA.

### Bổ sung v2.4.0: quản lý vốn cho tài khoản ký quỹ
14. Cỡ lệnh = vốn × % rủi ro / (1R × hợp đồng 1 lot), làm tròn xuống theo bước khối lượng. Nếu nhỏ hơn lô nhỏ nhất: rủi ro của lô nhỏ nhất ≤ `minLotX` (mặc định 2) lần mức đặt thì vào lô nhỏ nhất (báo vượt mức), quá thì bỏ lệnh.
15. Mặc định 1% vốn HIỆN CÓ mỗi lệnh (lãi kép), tối đa 12 lệnh mở trên mọi mã (robot đếm; TradingView chỉ ghi chú), dừng vào lệnh mới khi lỗ ngày 3%. Ký quỹ ước = khối lượng × hợp đồng × giá / đòn bẩy (Pepperstone SCB: vàng, chỉ số, ngoại tệ 1:200; crypto 1:10; cổ phiếu 1:20).
16. Căn cứ (kiem-thu/2026-12 s15–s18, 01/2020–11/2026, đã trừ phí qua đêm ước tính): rổ vàng 1 giờ + BTC 1 giờ + 17 cổ phiếu Mỹ, 1%/lệnh, tối đa 12 lệnh: +62%/năm, sụt vốn 24%; 1,5%: +97%/năm, sụt 33%; 2%: sụt 55%; 3%: sụt 78%. Nhồi lệnh khi đang lời và vào lại khi xu hướng tiếp diễn không tốt hơn nên không dùng.

## Logic v1.x (robot MT5 hiện tại, sẽ thay)

## 1. Chỉ báo (tính trên nến đã đóng)
| Tên | Công thức | Mặc định |
|---|---|---|
| EMA nhanh / chậm / xu hướng | EMA(close) | 21 / 50 / 200 |
| ATR | RMA (Wilder) của True Range | 14 |
| ATR trung bình | SMA(ATR, 100) | |
| RSI | Wilder (RMA) | 14 |
| DMI | +DI, −DI kiểu Wilder (RMA) | 14 |
| Khung lớn | ≤15m → H1; ≤1h → H4; ≤4h → D1; ≤1D → W1; còn lại MN1 | tự chọn |
| EMA khung lớn | EMA(close, 50) của khung lớn, lấy nến khung lớn ĐÃ ĐÓNG trước nến hiện tại | 50 |

- `htfUp` = close khung lớn (nến đã đóng) > EMA khung lớn; `htfDn` ngược lại.
- `bodyPct` = |close − open| / (high − low) × 100.
- `volOk` = 0,7 × ATRtb < ATR < 2,0 × ATRtb.
- `lowWin` / `highWin` = đáy thấp nhất / đỉnh cao nhất của 5 nến gần nhất (tính cả nến tín hiệu).
- `swingLo` / `swingHi` = đáy / đỉnh của 10 nến gần nhất.

## 2. Điều kiện tín hiệu MUA (BÁN đối xứng)
1. Nhịp hồi: `lowWin ≤ EMA21 + 0,1 ATR`.
2. Nến xác nhận: nến tăng, `close > EMA21`, `close > high[1]`, `bodyPct ≥ 50`.
3. `EMA21 > EMA50`.
4. Điểm setup ≥ 60 (mục 3).
5. Lọc DMI (bật mặc định): `+DI > −DI`.
6. Khung dưới 4 giờ (từ v1.1.0, bật mặc định): nến H4 và nến ngày ĐÃ ĐÓNG gần nhất đều có `close > EMA50` của khung đó (BÁN: đều `<`).
7. Không có lệnh đang chạy; đã qua > 3 nến kể từ tín hiệu trước; chưa chạm giới hạn lỗ ngày; trong phiên nếu bật lọc phiên (mặc định tắt).
- BÁN: `highWin ≥ EMA21 − 0,1 ATR`; nến giảm, `close < EMA21`, `close < low[1]`; `EMA21 < EMA50`; `−DI > +DI`. Nếu cùng nến có cả MUA và BÁN thì lấy MUA.
- Cổ phiếu VN: mặc định báo cả MUA và BÁN như sàn quốc tế (nhãn "BÁN"); lệnh MUA vẫn theo T+2 (chỉ TradingView).

## 2b. MUA bật đáy (từ v1.1.0)
- Williams VIX Fix: `wvf = (highest(close, 22) − low) / highest(close, 22) × 100`. Vùng hoảng loạn: `wvf ≥ SMA20(wvf) + 2 × độ lệch chuẩn 20 (tổng thể)` hoặc `wvf ≥ 0,85 × highest(wvf, 50)`.
- Điều kiện: nến trước trong vùng hoảng loạn, nến tín hiệu đã ra khỏi vùng, `close > close[1]`, và `max(vol/SMA20(vol)[1], vol[1]/SMA20(vol)[2]) ≥ 1,5` (0 = không xét). MT5 dùng tick volume.
- Chỉ xét khi không có MUA/BÁN theo xu hướng trên cùng nến; vẫn qua bộ lọc chung (một lệnh một lúc, nghỉ 3 nến, phiên, lỗ ngày, rủi ro). SL/TP như mục 4.
- Mặc định: TẮT ở cả TradingView và MT5 (từ v1.1.1, người dùng chốt: còn nghiên cứu). Nhãn TradingView ghi mẫu nến nếu có (nhấn chìm, búa + xác nhận, sao mai), chỉ để tham khảo.
- Kiểm thử 09/12/2026 (mô phỏng, phí đã trừ): VN 30 mã khung ngày +0,20R/lệnh (402 lệnh), crypto D +0,17R, crypto H4 +0,06R, vàng (PAXG) H4 +0,14R; VN âm năm 2019, 2022, 2026.

## 3. Điểm setup (0–100)
| Thành phần | Điểm |
|---|---|
| Xu hướng khung lớn cùng chiều | 25 |
| EMA xếp đủ 21 > 50 > 200 (BÁN ngược) / chỉ 21 > 50 | 20 / 10 |
| Giá cùng phía EMA200 | 10 |
| Nhịp hồi sâu chạm EMA50 / chỉ chạm EMA21 | 10 / 5 |
| Thân nến ≥ 70% / ≥ 50% | 15 / 10 |
| RSI trong vùng (MUA 45–70, BÁN 30–55) | 10 |
| `volOk` | 10 |

## 4. Vào lệnh, SL, TP
- Giá vào = close nến tín hiệu (MT5: vào lệnh thị trường ngay khi nến mới mở; SL/TP vẫn tính từ close nến tín hiệu).
- SL thô: MUA `swingLo − 0,2 ATR`, BÁN `swingHi + 0,2 ATR`. Khoảng cách `R = |close − SL thô|`, kẹp trong [0,7 ATR; 2,5 ATR].
- TP1..TP4 = giá vào ± 1R / 1,5R / 2R / 3R.
- **Cách chốt lời mặc định (từ v1.1.0): SL kéo theo ATR.** Giữ cả lệnh. Sau mỗi nến đóng kể từ nến sau nến tín hiệu: `best` = giá cao nhất (MUA) / thấp nhất (BÁN) từ lúc vào; `SL = max(SL, best − 3 × ATR)` (BÁN: `min(SL, best + 3 × ATR)`), ATR của chính nến vừa đóng; SL mới có hiệu lực từ nến sau. Chạm SL thì đóng hết. TP1..TP4 chỉ để tham khảo (vẫn ghi đã chạm). Kết quả lệnh = (giá SL − giá vào) / R.
- Cách cũ "4 TP" (chọn được): chốt 1/4 khối lượng ở mỗi TP. Chạm TP1: dời SL về giá vào. Chạm TP2: dời SL lên TP1. TP3 giữ SL ở TP1. TP4 đóng hết.
- Kiểm thử vàng nến 1 phút 01/2020–11/2026, phí 0,3 USD/oz: khung 15 phút không có lợi thế (−0,05R/lệnh 2020–23); H4 SL kéo +0,20R (2020–23) / +0,35R (2024–26); H1 có lọc H4 + ngày, SL kéo +0,10R / +0,20R. Khuyên dùng vàng ở H4.
- Trong một nến chạm cả SL và TP thì tính SL trước (thận trọng).

## 5. Quản lý vốn (người dùng chốt 09/12/2026)
- Rủi ro mỗi lệnh: 1% vốn (chỉnh được). Khối lượng = tiền rủi ro / tiền lỗ của 1 lot khi chạm SL, làm tròn xuống theo bước khối lượng.
- Lot nhỏ nhất vẫn vượt rủi ro: TradingView mặc định vẫn báo (có cảnh báo); MT5 mặc định bỏ qua lệnh đó (tiền thật).
- **Giới hạn lỗ trong ngày (giờ VN): mặc định 3% vốn, chỉnh được, 0 = tắt.** Chạm thì ngừng vào lệnh mới tới hết ngày.
- **Không giới hạn số lệnh mỗi ngày, không dừng theo số lệnh thua.**
- TradingView tính lỗ ngày theo R đã chốt × % rủi ro; MT5 tính theo số dư thực (equity so với đầu ngày).

## 6. Chỉ có ở MT5
- Tự đọc equity để tính khối lượng; nạp/rút tiền tự tính lại.
- Dừng hẳn khi equity sụt quá X% từ đỉnh (mặc định 15%, 0 = tắt).
- Bỏ qua tín hiệu khi spread > 0,15 ATR hoặc ký quỹ cần > 50% ký quỹ trống.
- SL kéo: một lệnh duy nhất không đặt TP; robot sửa SL khi có nến mới (ATR tính RMA 14 như TradingView).
- Cách 4 TP: chia lệnh thành tối đa 4 lệnh con (mỗi lệnh một TP). Nếu khối lượng ít hơn 4 bước thì chỉ mở cho các TP đầu.

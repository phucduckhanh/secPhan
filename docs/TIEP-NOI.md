# secPhan — ghi chú tiếp nối

**Đọc trước khi làm (cập nhật 11/12/2026 14:15).** Từ 11/12 secPhan là dự án ĐỘC LẬP, chỉ gồm chỉ báo TradingView. Robot MT5 đã tách sang kho riêng tư phucduckhanh/robPhan (bàn giao ở robPhan/docs/TIEP-NOI.md).

## Đang ở đâu
- Bản hiện tại: secPhan v3.5.0 (main). Phân tích mới nhất: docs/NGHIEN-CUU.md phần "Phân tích 11/12/2026".
- Nhật ký trao đổi, phản biện, thống nhất + bảng ghi chú mục 1–96 + toàn bộ trò chuyện: docs/NHAT-KY.md (đọc Phần 1 trước). Danh sách chờ: docs/DANH-SACH-CHO-CHOT.md.
- Lịch cần đặt lại ở project mới: docs/LICH.md. Dữ liệu CP VN + script thu: du-lieu-vn/ (chép vào /mnt/project-files/secphan/du-lieu-vn trước khi chạy).
- Mã kiểm thử: kiem-thu/2026-12/ (s1–s78).

## Nguyên tắc secPhan (người dùng chốt 11/12, quan trọng nhất)
- Khuyến nghị trên đồ thị CHỈ dựa vào tín hiệu mua/bán của chỉ báo, khối lượng và công cụ phân tích kỹ thuật độc lập.
- BỎ HẾT lợi nhuận: không vốn, % rủi ro, phí, cỡ lệnh, kỳ vọng R. SL theo chính chỉ báo (đường Supertrend).
- Mỗi khung tự đánh giá ở chính nó; lọc khung trên là tuỳ chọn. Xem lại toàn bộ thông số theo chuẩn kỹ thuật (người dùng chốt từng chỉ số).
- Phân tích nào liên quan robot (lợi nhuận, phí, vốn, phân bổ) ghi sang robPhan/docs/CHO-CHINH.md.
- Thảo luận trước khi sửa; chỉ làm khi người dùng nói rõ "làm". Viết đủ "quy chiếu".
- Việc chờ "làm" một lượt: mục 68–75 bảng ghi chú (bỏ thống kê R/cỡ lệnh/vốn, SL = đường Supertrend lúc vào, thông số kỹ thuật, đổi tên danh sách theo dõi thành "secPhan", sửa CLAUDE.md/README/LICH-SU/workflow bỏ phần robot).
- Khi secPhan xong sẽ nối sang robPhan để build theo.

---
Lịch sử bàn giao trước (giữ để tra cứu):


## Nơi lưu
- Mã nguồn: GitHub công khai phucduckhanh/secPhan (nhánh main = v3.3.0; nhánh tv-v2 có thêm s63). Releases "secPhan vX.Y.Z" tự build robot .ex5.
- Quy tắc sửa kho: CLAUDE.md trong kho. Logic: docs/LOGIC.md. Hướng dẫn: docs/HUONG-DAN.md. Lịch sử: docs/LICH-SU.md.
- Bản sao: OneDrive > Claude > secPhan (pine, ex5, mq5, LOGIC, HUONG-DAN, tệp này, kiem-thu-bo-sung/).
- Bảng ghi chú v3 (Claude Doc): https://claude.ai/artifact/HhQ8mvkPvpJKTQ6SRrDotN — mục 1–49.
- Kho riêng tham khảo: phucduckhanh/bitPhan (Claude khác viết, độc lập).

## Hiện trạng
- v3.3.0 (11/12): TradingView script "secPhan v3.3.0" (bản lưu 183), robot MT5 build 0 lỗi. Chưa chạy robot trên demo Pepperstone MT5 (máy Windows).
- Logic: lướt 45' Supertrend(10,F) trên nến đã đóng; crypto F2 SL2 ATR QC 4 giờ (ETH không lọc QC); vàng F3 SL3 QC 3 giờ; CP Mỹ/chỉ số nến ngày chỉ MUA; thoát khi Supertrend đổi chiều hoặc chạm SL; giữ cả lệnh.
- Vốn: tổng rủi ro 3% vốn hiện có chia BTC 50 / ETH 30 / vàng 20 (khác 20), trần cứng; không giới hạn lỗ ngày; báo khi vốn < 50% gốc hoặc tụt 50% từ đỉnh.
- Danh sách TV: PEPPERSTONE BTCUSD, ETHUSD, XAUUSD. Ưu tiên lướt trong phiên.

## Quy tắc người dùng
- Trả lời tiếng Việt. THẢO LUẬN TRƯỚC KHI SỬA: ghi ý vào bảng ghi chú, chỉ làm khi người dùng nói rõ "làm"/"triển khai". "Đồng ý" một mục chưa phải lệnh làm.
- Chọn phương án theo tổng R cộng từng lệnh sau phí (cao nhất), không theo % lãi kép.
- Những gì mặc định được thì để mặc định.
- Mỗi bản: cùng số cho TV + MT5; sửa LOGIC + Pine + mq5 cùng lúc; lưu TV, đổi tên script, lưu bố cục, chép OneDrive. Không xuất bản script TV. Không đưa tài khoản/mật khẩu/số dư vào kho.

## Kết quả kiểm thử gần nhất (cộng R sau phí, 2020–11/2026)
- s64: secPhan v3.2 +722R (phí x2 +534R); chế độ phá vỡ bitPhan +127R → giữ Supertrend.
- s65: trừ swap giả định (crypto 18%/năm, vàng 4%) còn ~+615R.
- s66: lỡ nhịp mạnh chủ yếu do lọc QC; mọi cách vào thêm đều giảm lời → giữ v3.2.
- s67–s68: altcoin không thêm (ADA theo dõi); CP Mỹ nến ngày chỉ MUA phần lớn dương nhưng ít lệnh; top 5 theo tiêu chí: ETH, BTC, vàng, ADA, MSFT.
- Mã s64–s68 ở kiem-thu-bo-sung/ (cần dữ liệu: vàng parshant65-lang/Gold-XAUUSD-1m, crypto data.binance.vision 15m, CP Mỹ eshaanmattoo/us_stocks).

## Việc chờ (xem bảng ghi chú)
- Chạy robot v3.3.0 trên demo 1–2 tuần, đối chiếu nhật ký CSV với TradingView; đọc swap thật Pepperstone.
- Mục 43–44: bản strategy() cho Strategy Tester (vướng gói Basic 1 script), test chống nhìn trước tự động.
- Mục 47: CP VN để sau (dữ liệu OHLC đầy đủ, sửa s54, có thể tách bản riêng).
- Mục 49: robot mỗi ngày tự chọn 5 mã có cơ hội lời nhất, báo danh sách mỗi sáng.
- Tính lại tỷ lệ phân bổ 50/30/20 (BTC nhạy mốc nến 45').
- Mục 50 (11/12, người dùng chọn làm sau): TradingView mặc định Khung lướt = 45 phút cố định và Chế độ "Tự động theo mã" như robot, để biểu đồ 5'/15'/30' chỉ để nhìn, không đổi tín hiệu (hiện "Theo biểu đồ": biểu đồ 15' chuyển sang hệ 15' hệ số 4, SL 2, QC 90'); CP Mỹ/chỉ số tự tính nến ngày; sửa chữ "nên mở 45'" sai cho CP Mỹ ở bảng Gọn.
- s69 (11/12): khung nhỏ có quy chiếu riêng (cùng nguồn nến 5', sau phí + swap): 5' với mọi quy chiếu (15', 45', 3–4 giờ) đều lỗ hoặc ~0; 15' tốt nhất từng mã ngang chuẩn 45' nhưng sụt vốn gấp 2–4 lần (trừ ETH 15' hs3 SL2 QC 45'+4h +232R sụt 30R so với chuẩn +202R sụt 58R); cùng một bộ cho cả 3 mã 15' +388R < chuẩn 45' +543R → giữ 45' là khung quyết định, khung nhỏ chỉ để nhìn (mục 50–51). Dữ liệu 5': Binance BTC/ETH 5m, vàng gộp từ 1m parshant65-lang.
- s70 (11/12): lệnh mẹ 45' quyết định hướng + thoát, khung 15'/5' chỉ chọn điểm vào. (1) Chờ nhịp chỉnh khung nhỏ rồi mới vào: lời mỗi lệnh gần như không đổi, bỏ nhiều lệnh nên tổng R giảm (BTC +89–197R, ETH +22–145R, vàng +71–110R so với +230/+202/+111). (2) "Chờ tối đa 1 nến 45'" có vẻ hơn (BTC +297R) nhưng thực chất chỉ là vào trễ 45'; s70b trễ 5'–135' cho kết quả nhảy lung tung (ETH 30' +152, 45' +237, 60' +171) → nhiễu, không dùng. (3) Mẹ + 1–2 lệnh con khi khung nhỏ quay lại cùng hướng: tổng R tăng (BTC 5' +551R, vàng 5' +319R) nhưng lời TB mỗi lệnh ngang lệnh mẹ → bản chất là tăng rủi ro; tính cùng mức rủi ro thì BTC ~ngang, vàng hơn chút, ETH kém. Kết luận: chưa có lợi thế thật; có thể dùng lệnh con như cách nhồi lệnh nếu chấp nhận rủi ro cao hơn (mục 52).
- Mục 53 (11/12, người dùng chọn "Ghi chú, làm sau"): TV trên biểu đồ 5'/15' vẫn lấy lệnh 45' làm chuẩn: vẽ đường đảo chiều 45' bậc thang, nhãn MUA/BÁN/thoát 45' đúng nến nhỏ, chấm "vào đẹp" khi khung nhỏ quay lại cùng hướng (chỉ gợi ý vào tay/nhồi, robot không dùng), bảng "Lệnh 45': MUA từ HH:MM · thoát khi nến 45' đóng dưới X". Gộp với mục 50.
- Mục 54 (11/12, "Ghi chú, làm sau"): nhãn vào/đóng lệnh đang chèn nến, khó nhìn → dời nhãn xa nến 2–3 ATR, mũi tên mảnh chỉ đúng điểm vào/đóng, GIỮ NGUYÊN nội dung nhãn (người dùng: không rút gọn), nhãn liền nhau so le. Làm cùng đợt mục 50, 53.
- Mục 55 (11/12, "Ghi chú, làm sau"): thay mọi chữ viết tắt "QC" bằng "quy chiếu" trên TV (~15 chỗ), robot (4 thông báo), LOGIC.md, HUONG-DAN.md. Khi trao đổi với người dùng luôn viết đủ "quy chiếu". Làm cùng đợt mục 50, 53, 54.
- s71 (11/12): Thống kê kiểm chứng v3.3 (theo năm, kiểm độ bền, giới hạn): Claude Doc https://claude.ai/artifact/DGLTATkMwBpBNitewd4Tw6 (bản md: kiem-thu-bo-sung/s71_doc.md). Tổng 2020–11/2026 sau phí + swap: BTC +231,6R, ETH +198,7R, vàng +111,4R; mỗi mã 6/7 năm có lời; tỉ lệ thắng 31–35%, chuỗi thua dài nhất 12–18 lệnh. Số liệu thật sẽ lấy từ nhật ký CSV của robot khi chạy demo.
- s72–s73 (11/12): hệ thống ĐỘC LẬP 1'/5'/15' (21 bộ mỗi khung: Supertrend hs2/3/4 ± EMA200, phá kênh 20/55 ± EMA200, Bollinger/RSI2 bắt hồi, phá vùng mở phiên London/NY/00 UTC), 16 crypto + vàng + EUR/USD (EUR/USD chỉ có 2020–21 và 03–09/2026), sau phí + swap, lọc như mục 49. 1': 2/84 bộ có lời, trung vị −12.417R → loại. 5': 1/357 có lời (ETH phá vùng mở phiên NY +39R, lỗ 2020–25) → loại. 15': 28/357 có lời; qua lọc + dương cả 3 giai đoạn: 6, gần như toàn ETH (Supertrend hs4 + EMA200 +329R sụt 72R; hs3 + EMA200 +283R) + vàng phá kênh 55 + EMA200 +109R sụt 120R. EUR/USD âm hết. Kết quả: kiem-thu-bo-sung/s73_ket-qua.csv. Khung nhỏ chỉ ETH 15' đáng theo dõi (mục 56).
- s74 (11/12): vàng BÁN ngược quy chiếu: 2020–26 thêm vào +111R → +36R (kém mọi năm); Pepperstone 31/08–11/12 (vàng 4.450→3.648) 17 lệnh +0,1R. Giữ lọc. TV gói Basic chỉ ~4 ngày nến 1', 3,5 tuần 5', 3,5 tháng 15'.
- v3.4.0 (11/12 10:35, người dùng "Cứ làm ở 1' 5' 15' ra tín hiệu · độc lập với 45' · mình sẽ tự kiểm chứng"): TradingView Khung lướt thêm 1'/5' (Theo biểu đồ tự nhận), Supertrend hệ số 4, SL 2 ATR, chỉ vào lệnh cùng phía EMA200 cùng khung, không quy chiếu; bảng cảnh báo đỏ. 15' giữ nguyên. Robot chỉ đổi số. main = tv-v2 = b252f93, Release v3.4.0, TV bản lưu 184 tên "secPhan v3.4.0", biểu đồ PEPPERSTONE:XAUUSD 15' đã lưu bố cục. Trên vàng 4 ngày gần nhất: 1' 66 lệnh −23,8R; 5' 54 lệnh +0,5R (sau phí).

## 11/12 12:25 — v3.4.1 và các mục chờ "làm" (bảng ghi chú mục 57–67)
- v3.4.1 [hiển thị] (main=tv-v2=578e02e, Release v3.4.1, TV bản lưu 185): nhãn dời xa nến + mũi tên thẳng đứng, viết đủ "quy chiếu". Người dùng phàn nàn đã tự làm khi chưa bảo: mục ghi chú CHỈ làm khi người dùng nói rõ "làm".
- s75 (kiem-thu-bo-sung/s75.py + log): quy chiếu cho 1'/5'/15'. 15' hệ số 4: vàng 3 giờ +118R, BTC 4 giờ +239R, ETH EMA200 +329R; 5'/1' lỗ gần hết.
- Nguyên tắc đã chốt, chờ "làm" (mục 62, 63, 65, 66): ROBOT giữ 45' có lọc như cũ. TV: khung nào ra tín hiệu khung đó (kể cả 2–4 giờ); một ô "Lọc khung trên", mặc định tắt; khi bật: 15' vàng 3 giờ / BTC 4 giờ / ETH EMA200, 45'–1 giờ quy chiếu 3 giờ (crypto 4 giờ, ETH 45' không lọc), 2–4 giờ quy chiếu nến ngày, 1'/5' EMA200; đường/nhãn 45' trên biểu đồ nhỏ chỉ hiện khi bật lọc, màu khác. Bảng: dòng đầu khung nên mở (45'), Hướng ghi rõ tham chiếu khung nào, hướng các khung trên (1', 5', 15', 45', 3 giờ/4 giờ, Ngày; chỉ khung lớn hơn khung đang xem). TV không tính phí sàn, chỉ ghi chú số thống kê tính theo phí. Nhãn/mũi tên chỉ ngang (mục 57). Gộp nhóm 1. Khung còn ô Lọc. Chưa chốt: tham số Supertrend khi không lọc (đề xuất <30' hệ số 4 SL 2 ATR; ≥30' theo tham số 45' của mã). Mỗi lần build phải nêu "Ảnh hưởng tới robot".
- Mục 67 + YÊU CẦU LỊCH (người dùng muốn đặt ở project secPhan mới): HẰNG NGÀY 6:30 sáng giờ VN (người dùng 11/12 12:26), lọc danh sách mã (crypto, CP Mỹ, CP VN) theo 3 mốc toàn kỳ / 2 năm / 6 tháng có lời sau phí; cập nhật danh sách theo dõi TV phần "secPhan chọn" (phần "Đang có" giữ BTC, ETH, vàng + mã người dùng thêm); gửi kết quả. Bảng sàng lọc trong secPhan (bật/tắt, ~10–15 mã, lọc khung trên nếu tích ô lọc) làm cùng đợt khi người dùng bảo "làm".
- Lịch lọc mã: chạy lọc trên đám mây; sửa danh sách theo dõi TV cần Chrome trên Mac đang bật (TV không có API, Pine không sửa được danh sách). Máy tắt thì vẫn gửi kết quả, sửa TV lần sau.
- Người dùng 11/12 12:27: danh sách báo hằng ngày và phần "secPhan chọn" trên TV xếp THEO THỨ TỰ ƯU TIÊN. Đề xuất xếp theo R sau phí 6 tháng gần nhất, bằng nhau thì theo 2 năm; mỗi mã kèm hướng hiện tại và tín hiệu mới (chờ người dùng xác nhận cách xếp).

## 11/12 14:00 — tách 2 dự án
- Người dùng tách thành 2 dự án riêng: **secPhan** (chỉ báo TradingView) và dự án robot robPhan (kho GitHub phucduckhanh/robPhan, riêng tư). Bàn giao robot: robPhan/docs/TIEP-NOI.md.
- secPhan hiện v3.5.0 (main 8ed677c; phân tích 11/12 ở docs/NGHIEN-CUU.md commit e9bafba). NGUYÊN TẮC: khuyến nghị trên đồ thị chỉ dựa vào tín hiệu mua/bán, khối lượng, công cụ kỹ thuật; BỎ HẾT lợi nhuận, vốn, phí, kỳ vọng (mục 73, 75). Chờ "làm" một lượt mục 68–75 (bảng ghi chú): bỏ thống kê R/cỡ lệnh/vốn, SL = đường Supertrend lúc vào, xem lại toàn bộ thông số theo chuẩn kỹ thuật (chờ người dùng chốt từng chỉ số), đổi tên danh sách theo dõi thành "secPhan", sửa CLAUDE.md/README/LICH-SU/workflow cho secPhan độc lập.

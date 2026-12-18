# Nhật ký robPhan

File ghi chú duy nhất của nhánh robPhan. Phần 0: trao đổi (mới nhất ở trên). Phần A: trạng thái và việc chờ. Phần 1: đã thống nhất.

## Phần 0 — Trao đổi

### 18/12/2026 10:31 — đủ 5 loại mã, Việt Nam sau cùng
- Người dùng: «Sửa lại, việt nam là sau cùng, đủ 5 nhóm theo thứ tự đã thống nhất». Thứ tự đã thống nhất ở secPhan (16/12 22:11): Ngoại tệ/CFD → Vàng/bạc → Crypto → Cổ phiếu Mỹ + Chỉ số → Cổ phiếu VN sau cùng. Quy tắc cũ «chỉ lấy và lưu dữ liệu Việt Nam» đã bị thay (secPhan 16/12) bằng «đủ 5 loại, Việt Nam sau cùng».
- Đã sửa robot: ô Loại mã đủ 5 loại theo thứ tự trên (thêm Cổ phiếu VN: chỉ MUA, chỉ số hai chiều, tham chiếu Ngày); LOGIC.md mục 1 thành bảng 5 loại. Kiểm thử robot sẽ theo cùng thứ tự, Việt Nam sau cùng.

### 18/12/2026 10:21–10:30 — làm lại robPhan từ đầu, bản 1.0.0
- Người dùng mở thread «Xây robPhan». Chọn hướng: xây robot theo tín hiệu secPhan 2.1.0 (thay cho chạy demo bản cũ trước, hay làm danh sách chờ trên bản cũ).
- Kho riêng phucduckhanh/robPhan: kiểm qua GitHub API, chỉ có nhánh main ở 06cb91d, trùng đầu nhánh `robPhan` cũ; không tag, Release, issue, PR. Báo người dùng xoá được (người dùng tự xoá ở Settings).
- Người dùng: «Toàn bộ nhánh robPhan dọn sạch hoặc xoá tạo lại thành bản mới», «bắt đầu ver đầu tiên», «xoá hết cái cũ». Đã làm: xoá toàn bộ tệp cũ (robot theo secPhan 3.5.0, kiem-thu s1–s78, tài liệu chép từ secPhan); bản mới đánh số robPhan 1.0.0. Lịch sử git cũ vẫn còn trước commit dọn (Claude không được đẩy ép nhánh). Thử tạo tag lưu trữ `luu-tru-robPhan-v1` nhưng bị chặn đẩy tag.
- «ghi nhật ký lấy ver theo cùng ver của secPhan»: Claude hiểu là đánh số 2.1.0 theo secPhan, người dùng «Không đúng rồi», rồi «bắt đầu ver đầu tiên». Đang dùng: số bản A.B.C cùng cách của secPhan, robPhan đếm từ 1.0.0; nhật ký cùng cấu trúc NHAT-KY của secPhan. Chờ người dùng xác nhận.
- robPhan 1.0.0 viết lại `mt5/robPhan.mq5` (giữ phần vốn/rủi ro/thông báo/nhật ký lệnh/đóng lỗi thử lại từ robot cũ). Chưa dịch được trong môi trường Claude (không có MetaEditor).

## Phần A — Trạng thái và việc chờ

**Trạng thái (18/12/2026):** robPhan 1.0.0 trên nhánh, chưa dịch .ex5, chưa kiểm thử sau phí, chưa chạy demo Pepperstone. Logic: docs/LOGIC.md.

**Câu hỏi chờ người dùng chốt:**
1. Lọc tham chiếu: robot 1.0.0 mặc định TẮT cho khớp secPhan 2.1.0. Robot cũ (11/12, mục 60b secPhan) giữ lọc 3 giờ/4 giờ vì an toàn. Giữ tắt hay bật?
2. Hồ sơ theo mã (XAUUSD/ETH 45' 14/2) đo trên OANDA/Binance, robot chạy giá Pepperstone: dùng (mặc định) hay chỉ dùng theo loại?
3. SL bảo hiểm: k×ATR như robot cũ (vàng 3, crypto 2) hay 2,5 ATR cho cả 3 mã?
4. Kiểm thử sau phí + swap theo thứ tự 5 loại (Ngoại tệ/CFD → Vàng/bạc → Crypto → Mỹ + Chỉ số → Việt Nam sau cùng): bắt đầu khi người dùng nói «làm». Nguồn nến: Dukascopy (ngoại tệ, vàng/bạc, chỉ số), data.binance.vision (crypto), dữ liệu VN sẵn có của secPhan; không lưu nến vào kho.
5. Có viết hướng dẫn cài đặt/sử dụng robPhan 1.0.0 không?

**Việc chờ khác (từ robot cũ, chưa kiểm lại với logic mới):**
- Dời SL khi lệnh có lời (người dùng 11/12): kiểm các kiểu hoà vốn +1R/+1,5R, kéo theo k×ATR; lưu ý kéo sát đường Supertrend trong nến bị quét (robot cũ: +149R so với +425R).
- Vàng vào sớm khi nến nhấn chìm/búa + khối lượng > 1,5–2 lần MA20 + cùng tham chiếu (robot cũ: +20 đến +88R, crypto không lợi).
- Xem lại phân bổ 50/30/20 (BTC nhạy mốc nến 45').
- Lọc danh sách mã theo lợi nhuận sau phí + swap (chọn mã vào rổ, tỷ trọng).
- Dịch .ex5: workflow chỉ chạy tay và nằm trên nhánh robPhan (GitHub chỉ cho bấm chạy tay workflow có ở nhánh mặc định), nên dễ nhất là người dùng dịch bằng MetaEditor trên máy Windows.
- Chạy demo Pepperstone, đối chiếu lệnh với secPhan 2.1.0 trên TradingView (cùng mã, khung 45').

## Phần 1 — Đã thống nhất
- robPhan = robot MT5 tự giao dịch theo tín hiệu secPhan; phần vốn, rủi ro, phí, swap, phân bổ, kiểm thử sau phí ở đây (secPhan không có).
- Tài khoản: demo Pepperstone MT5 (bản MT5 riêng của Pepperstone, máy chủ Pepperstone-Demo, máy Windows bật liên tục). Tài khoản TradingView của Pepperstone không thấy lệnh MT5. Lệnh robot chốt tay được bằng app MT5 điện thoại.
- Thống kê cộng R từng lệnh sau phí + swap; chọn phương án lời cao nhất, kiểm theo năm và nhiều mốc nến.
- Bản đầu tiên của nhánh làm lại: robPhan 1.0.0 (18/12/2026), tag `robPhan-vX.Y.Z`.

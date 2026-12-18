# Kế hoạch robPhan 2.0.0 — theo tín hiệu secPhan 2.1.0 (18/12/2026)

Người dùng 18/12 10:22 (giờ VN) chọn: xây robPhan theo tín hiệu secPhan 2.1.0, giữ lớp vốn/rủi ro/thông báo của robot 1.0.0. **Chưa sửa mã**: chờ người dùng chốt các câu hỏi dưới và nói «làm».

## Nhật ký trao đổi (mới nhất ở trên)
- 18/12 10:22: mở thread «Xây robPhan»; chọn hướng «Theo tín hiệu secPhan 2.1.0» (thay cho chạy demo 1.0.0 trước, hay làm danh sách chờ trên 1.0.0). Ghi kế hoạch này.

## secPhan 2.1.0 khác robot 1.0.0 ở đâu
| Phần | robot 1.0.0 (= secPhan 3.5.0) | secPhan 2.1.0 (main, docs/LOGIC.md) |
|---|---|---|
| Vào lệnh | Supertrend 45' đảo chiều ở nến đã đóng | Như vậy, ở khung đang xem (khung nào cũng được) |
| Tham số Supertrend | Vàng 10/3, crypto 10/2 (hệ số theo dòng mã) | Hồ sơ theo mã trước: XAUUSD 45m 14/2, XAGUSD 45m 7/3, ETHUSDT 45m 14/2; rồi theo loại × khung (đợt 9): Crypto 45m 10/2,5, Mỹ + Chỉ số 4h 20/5; còn lại 10/3 |
| Lọc quy chiếu | Bật: 3 giờ (crypto 4 giờ, ETH không lọc) | Mặc định chỉ xem, không lọc (người dùng 11/12 mục 60b: robot giữ lọc) |
| Thoát | Supertrend đảo chiều hoặc chạm SL k×ATR | Supertrend đảo ở đóng nến; «Thoát theo mã → loại» (đợt 6–7): XAUUSD 45m, ETHUSDT 45m theo khung xem; BTC 45m (theo loại Crypto 45m–4h) thoát ở khung nhỏ hơn 1 bậc (15m): 2 nến 15m đã đóng ngược chiều, nến thứ hai còn lời |
| SL | Cố định k×ATR14 (vàng 3, crypto 2) | Đường Supertrend dời thuận chiều; chỉ là mức cảnh báo, không phải lệnh dừng ở sàn |
| TP | Không | Mức tham khảo (pivot/BB/Fibonacci hội tụ), không tự chốt |
| Vốn, phí, swap | Rủi ro tổng 3% chia 50/30/20, trần ký quỹ 50%, spread tối đa, báo điện thoại, nhật ký CSV | Không có (thuộc robPhan) |

## Câu hỏi cần người dùng chốt trước khi làm
1. **Khung giao dịch**: giữ 45' cho BTC, ETH, vàng (khung secPhan có số đo cho cả 3)? Có thêm mã khác không (bạc, cổ phiếu Mỹ 4h…)?
2. **Lọc quy chiếu**: robot giữ lọc 3 giờ/4 giờ như đã chốt 11/12, hay bỏ lọc cho giống secPhan 2.1.0 mặc định?
3. **Lệnh dừng ở sàn (SL thật)**: robot cần SL đặt ở sàn phòng mất kết nối. Đề xuất: SL = k×ATR như cũ (hoặc 2,5 ATR theo s78), thoát chính vẫn theo Supertrend đóng nến. Không dời SL sát đường Supertrend trong nến (s78: +149R so với +425R vì bị quét).
4. **Thoát khung nhỏ cho BTC** (15m, luật 2 nến): làm theo secPhan, hay chỉ thoát ở 45'? Cần kiểm thử sau phí trước.
5. **Dữ liệu kiểm thử**: CLAUDE.md của main ghi «chỉ lấy và lưu dữ liệu Việt Nam». Kiểm thử robot cần nến vàng/BTC/ETH (data.binance.vision, Dukascopy): lấy tạm để chạy, không lưu vào kho — được không?

## Các bước khi được «làm»
1. Kiểm thử Python (kiem-thu/, cộng R sau phí + swap, 2020–nay theo năm, 3 mốc nến 45'): robot 1.0.0 so với tham số 2.1.0 (từng phần: tham số Supertrend, bỏ/giữ lọc, thoát 15m BTC). Chỉ đưa vào robot phần nào hơn cả theo năm lẫn mốc nến. Lưu ý: số đo TV đợt 7/9 tính %, chưa trừ phí/swap, và trên nguồn OANDA/Binance, khác giá Pepperstone.
2. Sửa mt5/robPhan.mq5 → robPhan 2.0.0 (đổi nền tín hiệu); giữ lớp vốn/rủi ro/thông báo/nhật ký.
3. Build .ex5 (workflow chạy tay; lần trước dừng ngay, có thể do phút Actions) hoặc người dùng biên dịch bằng MetaEditor trên máy Windows.
4. Chạy demo Pepperstone, đối chiếu lệnh với secPhan 2.1.0 trên TradingView (cùng mã, khung 45').
5. Tag `robPhan-v2.0.0`, ghi docs/LICH-SU-ROBPHAN.md.

---

# Bàn giao dự án robot (11/12/2026)

Từ 11/12/2026 người dùng tách thành 2 dự án riêng: **secPhan** (chỉ báo TradingView, khuyến nghị kỹ thuật thuần, không lợi nhuận/vốn/phí) và **dự án robot** (kho này). Đọc trước: `README.md`, `docs/CHO-CHINH.md`, `docs/LOGIC.md`, `docs/NGHIEN-CUU.md`.

## Hiện trạng
- `mt5/robPhan.mq5` = robot secPhan 3.5.0 đổi tên, robPhan v1.0.0. Logic: Supertrend 45' dựng từ M15 theo mốc UTC, lọc quy chiếu Supertrend(10,3) 3 giờ (crypto 4 giờ, ETH không lọc), vàng hệ số 3 SL 3 ATR, crypto hệ số 2 SL 2 ATR, thoát khi Supertrend đổi chiều hoặc chạm SL; tổng rủi ro 3% vốn chia BTC 50 / ETH 30 / vàng 20; báo khi vốn < 50% gốc hoặc tụt 50% từ đỉnh; báo ✓ mỗi giờ; nhật ký CSV.
- Build .ex5: workflow chỉ chạy tay; trên kho riêng tư lần chạy thử dừng ngay từ đầu (có thể do phút Actions/Billing). Người dùng: "chưa build vội".
- Tài khoản: demo Pepperstone MT5 (cài bản MT5 riêng của Pepperstone, máy Windows). Chưa chạy robot trên demo, chưa so lệnh với TradingView.

## Quy tắc người dùng
- Trả lời tiếng Việt, viết đủ "quy chiếu" (không viết tắt).
- Thảo luận trước khi sửa: ghi chú, chỉ làm khi người dùng nói rõ "làm".
- Thống kê cộng R từng lệnh sau phí + swap; chọn theo phương án lợi nhuận cao nhất, kiểm nhiều mốc nến và theo năm.
- Không đưa tài khoản, mật khẩu, số dư thật vào kho.

## Ghi chú môi trường
- MT5: dùng bản MT5 riêng của Pepperstone (nút "Tải về MT5" trên trang Pepperstone); bản MetaQuotes không đăng nhập được demo Pepperstone. Máy chủ demo: Pepperstone-Demo. Robot chạy trên máy Windows bật liên tục.
- Lệnh robot có thể chốt tay bằng app MT5 điện thoại đăng nhập cùng tài khoản. Tài khoản TradingView của Pepperstone là loại riêng, không thấy lệnh MT5.
- Robot gửi báo push MT5 (✓ mỗi giờ, vốn < 50% gốc, tụt 50% từ đỉnh, lệnh ngược quy chiếu).
- Nguồn dữ liệu kiểm thử: vàng 1' kho công khai parshant65-lang (gold-xauusd-1m), crypto data.binance.vision, CP Mỹ eshaanmattoo/us_stocks. Nhạy mốc nến 45' (Pepperstone dịch mốc ~8 lần/năm).

## Tài liệu khác trong kho
- docs/BANG-GHI-CHU.md: bảng ghi chú chung (mục 1–75) chép từ secPhan; các mục nhóm Vốn/Robot là phần của dự án này.
- docs/LICH-LOC-MA.md: lịch lọc mã theo lợi nhuận (chuyển từ secPhan).
- Dự án chỉ báo TradingView: kho công khai phucduckhanh/secPhan. Khi secPhan xong sẽ nối sang đây để build robot theo.

## Việc chờ: xem `docs/CHO-CHINH.md` (SL 2,5 ATR, dời SL khi có lời, vàng vào sớm nến đảo chiều + khối lượng, phân bổ, so demo).

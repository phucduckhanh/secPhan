# secPhan

Chỉ báo TradingView độc lập **v2.1.1** của @phucduckhanh: BUY/SELL, SL theo Supertrend, TP động giữ dấu mốc đã chạm, bảng hướng 1m · 5m · 15m · 45m · tham chiếu theo loại mã; thoát theo mã → loại đo trên TradingView. Phân tích giá và hoạt động/khối lượng; không tính vốn, phí, đòn bẩy hay lợi nhuận tiền.

Mã Pine đã kiểm biên dịch gốc và đối chiếu đúng SHA256; phạm vi và giới hạn ở [biên bản 2.1.1](kiem-thu/chi-bao/native-2.1.1.json). Hồ sơ khảo sát chưa phải chứng nhận tối ưu ngoài mẫu.

- [Tải bản phát hành](https://github.com/phucduckhanh/secPhan/releases/latest) · [Mã Pine v6](tradingview/secPhan.pine) · [Hướng dẫn đầy đủ](docs/HUONG-DAN.md) (PDF kèm mỗi Release).
- [Logic và giới hạn](docs/LOGIC.md) · [Nguồn dữ liệu](docs/NGUON-DU-LIEU.md) · [Nhật ký thống nhất](docs/NHAT-KY.md) · [Lịch sử phiên bản](docs/LICH-SU.md).
- Giá BUY/SELL/SL/TP ở trục phải mặc định tắt, giá Supertrend có công tắc riêng mặc định bật. Màu BUY xanh dương/SELL hồng/SL cam/TP tím chàm; Supertrend xanh tăng/đỏ giảm. Hai bảng dùng chung cỡ chữ/độ rộng, mặc định độ rộng tự động vừa chữ.
- Mặc định ẩn lịch sử; bảng nhiều khung chỉ để xem, không tự lọc tín hiệu. Có công tắc1m riêng để đổi toàn bộ BUY/SELL/thoát/đảo chiều, mặc định tắt. LTF chỉ thoát sớm là lựa chọn khác, không dùng đồng thời với nguồn1m. Bảng hướng dẫn4 trang mặc định tắt. Thông số10/3 là mốc cơ sở, chưa được xác nhận tối ưu cho mọi nhóm.
- Nền bảng thông tin mặc định trong90%; tooltip trái giải thích công thức, phải đối chiếu số liệu và kịch bản có điều kiện. Hai bảng chọn rộng/cao dòng/cỡ chữ dùng chung hoặc chỉnh riêng hướng dẫn. Vùng hỗ trợ/kháng cự theo hạn mặc định tắt.
- [Danh mục31 cổ phiếu TV](docs/DANH-MUC-TV.md), chia15 nhóm; [1377 dòng thống kê](docs/KET-QUA-TV.md) trên51 nguồn/mã/khung. **Cá nhân hoá (khảo sát TV) mặc định bật**, có 4 hồ sơ Supertrend riêng theo mã và 2 ô theo loại (Mỹ + Chỉ số 4h 20/5, Crypto 45m 10/2,5; đợt 9, kiểm ngoài mẫu), tắt về tham số tay; ngoài phạm vi hồ sơ dùng cơ sở. Đây là hiệu chỉnh khảo sát, chưa chứng nhận tối ưu ngoài mẫu. [Công thức, phạm vi và việc nghiên cứu tiếp](docs/NGHIEN-CUU-TV.md); chỉ dữ liệuTV, VN để sau cùng.
- EMA50 xanh ngọc đậm, EMA200 nâu, nét2; mặc định có giá trục phải, có nút ẩn riêng. Nhãn khuyến nghị mặc định cách5 nến, trùng thì nối góc vuông về đúng giá.
- Giờ sàn và lịch phiên theo nguồn/sản phẩm; múi giờ tự theo giờ hè. [Phạm vi lịch chuẩn](docs/PHIEN-GIAO-DICH.md) · [Danh sách22 mã nguồn chuẩn](tradingview/secPhan-watchlist.txt).
- Dòng bản quyền mặc định trên phải: **secPhan ver X.Y.Z** (theo bản), tím trần; rê chuột xem email, Telegram. Có lựa chọn vị trí, không dùng logo ảnh trên chart.
- Kiểm tra và đóng gói: `python3 scripts/build.py --output out` (cần numpy, pandas). Đây là gói mã nguồn Pine, không phải tệp MT5. Biên dịch Pine phải thực hiện trong TradingView.

Kho hiện phát triển trên một nhánh `main`, với ba trục: logic sản phẩm secPhan/forPhan; TradingView hiển thị–alert–native compile; và nghiên cứu dữ liệu–comparison–walk-forward. Các tag/thư mục lưu trữ chỉ dùng để đối chiếu; robot MT5 không còn thuộc cấu trúc đang phát triển.

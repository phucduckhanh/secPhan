# forPhan

forPhan là nhánh phát triển độc lập, kế thừa các phần đã kiểm chứng của secPhan và các ý tưởng tối ưu từ nghiên cứu trước đó. secPhan vẫn được giữ làm đường cơ sở để so sánh; forPhan không phụ thuộc thời gian chạy vào secPhan.

Chỉ báo TradingView độc lập **v2.0.0** của @phucduckhanh: BUY/SELL, SL theo Supertrend, TP động giữ dấu mốc đã chạm, bảng hướng 1m · 5m · 15m · 45m · tham chiếu theo loại mã; thoát theo mã → loại đo trên TradingView. Phân tích giá và hoạt động/khối lượng; không tính vốn, phí, đòn bẩy hay lợi nhuận tiền.

Mã Pine đã kiểm biên dịch gốc và đối chiếu đúng SHA256; phạm vi và giới hạn ở [biên bản 2.0.0](kiem-thu/chi-bao/native-2.0.0.json). Hồ sơ khảo sát chưa phải chứng nhận tối ưu ngoài mẫu.

- [Tải bản phát hành](https://github.com/phucduckhanh/secPhan/releases/latest) · [Mã Pine v6](tradingview/secPhan.pine) · [Hướng dẫn đầy đủ](docs/HUONG-DAN.md) (PDF kèm mỗi Release).
- [Logic và giới hạn](docs/LOGIC.md) · [Nguồn dữ liệu](docs/NGUON-DU-LIEU.md) · [Nhật ký thống nhất](docs/NHAT-KY.md) · [Lịch sử phiên bản](docs/LICH-SU.md).
- Giá BUY/SELL/SL/TP ở trục phải mặc định tắt, giá Supertrend có công tắc riêng mặc định bật. Màu BUY xanh dương/SELL hồng/SL cam/TP tím chàm; Supertrend xanh tăng/đỏ giảm. Hai bảng dùng chung cỡ chữ/độ rộng, mặc định độ rộng tự động vừa chữ.
- Mặc định ẩn lịch sử; bảng nhiều khung chỉ để xem, không tự lọc tín hiệu. Có công tắc1m riêng để đổi toàn bộ BUY/SELL/thoát/đảo chiều, mặc định tắt. LTF chỉ thoát sớm là lựa chọn khác, không dùng đồng thời với nguồn1m. Bảng hướng dẫn4 trang mặc định tắt. Thông số10/3 là mốc cơ sở, chưa được xác nhận tối ưu cho mọi nhóm.
- Nền bảng thông tin mặc định trong90%; tooltip trái giải thích công thức, phải đối chiếu số liệu và kịch bản có điều kiện. Hai bảng chọn rộng/cao dòng/cỡ chữ dùng chung hoặc chỉnh riêng hướng dẫn. Vùng hỗ trợ/kháng cự theo hạn mặc định tắt.
- [Danh mục31 cổ phiếu TV](docs/DANH-MUC-TV.md), chia15 nhóm; [1377 dòng thống kê](docs/KET-QUA-TV.md) trên51 nguồn/mã/khung. **Cá nhân hoá (khảo sát TV) mặc định bật**, có4 hồ sơ ST riêng, tắt về tham số tay; ngoài phạm vi hồ sơ dùng cơ sở. Đây là hiệu chỉnh khảo sát, chưa chứng nhận tối ưu ngoài mẫu. [Công thức, phạm vi và việc nghiên cứu tiếp](docs/NGHIEN-CUU-TV.md); chỉ dữ liệuTV, VN để sau cùng.
- EMA50 xanh ngọc đậm, EMA200 nâu, nét2; mặc định có giá trục phải, có nút ẩn riêng. Nhãn khuyến nghị mặc định cách5 nến, trùng thì nối góc vuông về đúng giá.
- Giờ sàn và lịch phiên theo nguồn/sản phẩm; múi giờ tự theo giờ hè. [Phạm vi lịch chuẩn](docs/PHIEN-GIAO-DICH.md) · [Danh sách22 mã nguồn chuẩn](tradingview/secPhan-watchlist.txt).
- Dòng bản quyền mặc định trên phải: **secPhan ver X.Y.Z** (theo bản), tím trần; rê chuột xem email, Telegram. Có lựa chọn vị trí, không dùng logo ảnh trên chart.
- Kiểm tra và đóng gói: `python3 scripts/build.py --output out` (cần numpy, pandas). Đây là gói mã nguồn Pine, không phải tệp MT5. Biên dịch Pine phải thực hiện trong TradingView.

Giữ nguyên mọi bản cũ: tag `secPhan-1.0.0`…`secPhan-1.10.0`, `v1.0.0`…`v3.5.0` (bản cũ trước khi xây lại); từ 2.0.0 tag `vX.Y.Z` theo SemVer; nhánh `luu-tru-v1` (toàn bộ kho bản 1.10.0 trước khi dọn cho 2.0.0) và `luu-tru-v3`; thư mục `docs/luu-tru/` (tài liệu 1.x ở `docs/luu-tru/1.x/`), `nghien-cuu/luu-tru/`, `kiem-thu/luu-tru/`, `tradingview/luu-tru/`, `backups/`. Robot MT5 ở nhánh `robPhan`; nhánh `forPhan` cho dự án forPhan (tách từ 2.0.0).

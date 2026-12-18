# Hướng dẫn cho Claude khi sửa kho secPhan (3 sản phẩm: secPhan, forPhan, robPhan)

- Người dùng viết tiếng Việt; trả lời tiếng Việt. ĐỌC `NHAT-KY.md` (gốc kho) TRƯỚC: Quy ước chung, Trạng thái 3 sản phẩm, Phần 0 (mới nhất ở trên), rồi mục của sản phẩm đang làm. `NHAT-KY.md` là file ghi chú DUY NHẤT của cả kho (từ 18/12/2026 gộp cả 3 sản phẩm): không tạo file ghi chú/tiếp nối/kế hoạch riêng, kể cả trong thư mục sản phẩm.
- Một nhánh `main`, 3 thư mục độc lập (người dùng chọn 18/12/2026): `secPhan/` (chỉ báo TradingView), `forPhan/` (chỉ báo TradingView thế hệ mới, từ secPhan 2.0.0), `robPhan/` (robot MT5 xây mới hoàn toàn); `du-lieu/` dữ liệu dùng chung. Sửa sản phẩm này không tự đổi sản phẩm kia; muốn dùng lại thì chép có chủ đích và ghi «Học từ».
- Mỗi bản của mỗi sản phẩm độc lập, đánh số A.B.C riêng (sửa nhỏ C, thêm chức năng B, đổi nền A), ghi dòng `Học từ: <sản phẩm> vX.Y.Z — <điều đã học>` (hoặc `Học từ: không`) trong LICH-SU của sản phẩm và ghi chú phát hành. Tag: secPhan `vX.Y.Z` (bản 1.x giữ `secPhan-1.x`), forPhan `forPhan-vX.Y.Z`, robPhan `robPhan-vX.Y.Z`. Tag cũ v2.4.0, v3.2.0–v3.5.0 đã có: tới số trùng thì hỏi người dùng.
- Thảo luận và ghi vào `NHAT-KY.md` trước; chỉ làm khi người dùng nói rõ "làm"/"triển khai". Mỗi trao đổi ghi thêm vào Phần 0 (mới nhất ở trên), mở đầu bằng nhãn [chung]/[secPhan]/[forPhan]/[robPhan].
- Giữ mọi bản cũ: không xoá Release/tag cũ (`secPhan-1.x`, `v1.0.0`…`v3.5.0`, `luu-tru-v1` 1.10.0, `luu-tru-v2` 2.0.0, `luu-tru-v3` 3.5.0 cũ có robot MT5 cũ, `luu-tru-tv-v2`, `luu-tru-wip-350`). Kho ngay trước khi gộp 3 thư mục: commit `c9cc9ed`. Bản lưu mới tạo dạng tag, không thêm nhánh.
- PR của Claude tự gộp vào main khi CI xanh (người dùng 18/12/2026 07:16). Hướng dẫn/PDF: hỏi người dùng khi xây bản mới, không tự làm mặc định.
- Thay đổi chỉ hiển thị: ghi "[hiển thị]" trong tên commit.
- Không đưa thông tin tài khoản, mật khẩu, số dư thật vào kho. Dữ liệu nghiên cứu/kiểm thử: đủ 5 loại mã theo thứ tự Ngoại tệ/CFD → Vàng/bạc → Crypto → Cổ phiếu Mỹ + Chỉ số → Cổ phiếu VN sau cùng.

## secPhan (`secPhan/`)
- Chỉ báo TradingView độc lập, phân tích kỹ thuật thuần: KHÔNG vốn, phí sàn, lợi nhuận tiền. Mã `secPhan/tradingview/secPhan.pine`; kiểm tra và đóng gói `python3 secPhan/scripts/build.py --output out`.
- Đổi số bản ở indicator("secPhan vX.Y.Z"), chữ "secPhan ver X.Y.Z" trong bảng, dòng Phiên bản trong `secPhan/docs/LOGIC.md`, `secPhan/README.md`; thêm mục vào `secPhan/docs/LICH-SU.md` (có dòng «Học từ»). Release tự tạo khi gộp vào main.
- Trước mỗi bản: so mã với bản trước và kiểm danh sách «Đã ưng — kiểm trước mỗi bản» (NHAT-KY.md Phần A) trên chart TV; ghi kết quả vào Phần 0.
- Pine sát trần 100.256 token biên dịch của TV: thêm gì phải rút chữ/gom hàm trước.
- Không xuất bản script lên TradingView. Gói TradingView Basic chỉ lưu được 1 script, nay là «secPhan X.Y.Z» (đổi tên theo số bản mỗi lần dán): dán đè script này, không ghi đè script khác. TV chỉ 1 phiên/tài khoản: làm trên Chrome của người dùng hoặc hỏi trước.

## forPhan (`forPhan/`)
- Chỉ báo TradingView độc lập, bắt đầu từ secPhan 2.0.0; secPhan là đường cơ sở để so sánh. Không phát hành `forPhan-v1.0.0` khi cổng phát hành chưa đủ 4 biên nhận (biên dịch TV, OHLC thô đúng nguồn, so sánh với secPhan, walk-forward). Chi tiết: mục forPhan trong NHAT-KY.md.

## robPhan (`robPhan/`)
- Robot MT5 xây mới hoàn toàn (18/12/2026), dựa trên secPhan và forPhan; phần vốn, rủi ro, phí, swap, phân bổ, kiểm thử sau phí ở đây. Mục tiêu hiệu quả và lợi nhuận cao nhất, đo sau phí + swap, kiểm ngoài mẫu. Chưa dùng tiền thật trước khi chạy demo. Chi tiết: mục robPhan trong NHAT-KY.md.

# secPhan

Bộ công cụ giao dịch của @phucduckhanh, gồm **2 sản phẩm dùng chung một logic**:

| Sản phẩm | Dùng cho | Tệp cần tải (trong Releases → Assets) |
|---|---|---|
| **Chỉ báo secPhan** | **TradingView** (xem tín hiệu, giao dịch tay) | `secPhan-vX.Y.Z-TradingView.txt` |
| **Robot secPhan** | **MetaTrader 5** (tự giao dịch, máy tính Windows hoặc macOS) | `secPhan-vX.Y.Z-MT5.ex5` |

👉 **Tải bản mới nhất: [Releases → secPhan mới nhất](https://github.com/phucduckhanh/secPhan/releases/latest)**

📘 **Hướng dẫn cài đặt và sử dụng chi tiết (TradingView + MT5, Mac + Windows, đọc tín hiệu, cảnh báo điện thoại, cài đặt robot, nâng cấp, sự cố): [docs/HUONG-DAN.md](docs/HUONG-DAN.md)**

### Cài vào TradingView
Mở tệp `...-TradingView.txt`, chọn hết, chép. Trên TradingView mở **Pine Editor**, dán đè, bấm **Save**, rồi **Add to chart**. Nếu biểu đồ đang có bản cũ thì gỡ bản cũ.

## Cài robot secPhan (MT5)

Robot chạy trong **MetaTrader 5 bản máy tính** (Windows hoặc macOS). Bản MT5 trên điện thoại, iPad và bản tải từ App Store **không chạy được robot**.

Robot chỉ giao dịch khi MT5 đang mở và máy có mạng. Máy tắt hoặc ngủ là robot dừng. Muốn chạy liên tục thì dùng một máy luôn bật hoặc VPS.

**Luôn chạy thử trên tài khoản demo trước khi dùng tiền thật.**

### Bước 1: Tải tệp robot
Vào [Releases → secPhan mới nhất](https://github.com/phucduckhanh/secPhan/releases/latest), tải tệp `secPhan-vX.Y.Z-MT5.ex5` trong mục Assets.

### Bước 2a: Cài MT5 trên Windows
1. Tải MT5 từ trang của sàn bạn dùng (Pepperstone, Exness…) hoặc từ [metatrader5.com](https://www.metatrader5.com), rồi cài như phần mềm bình thường.
2. Mở MT5 và đăng nhập tài khoản: **File → Login to Trade Account**, chọn đúng máy chủ (server) của sàn.

### Bước 2b: Cài MT5 trên macOS
1. Tải bộ cài **MetaTrader 5 cho Mac** (tệp `MetaTrader5.pkg`) từ [metatrader5.com](https://www.metatrader5.com/en/terminal/help/start_advanced/install_mac) hoặc từ trang của sàn. **Không dùng bản trên App Store.** Bộ cài tự cài kèm Wine, là lớp giả lập để chạy bản Windows nên robot vẫn chạy được.
2. Cần macOS 10.15.7 trở lên, máy chip Intel hay Apple M1/M2/M3… đều được.
3. Mở MT5 và đăng nhập tài khoản như trên Windows.
4. Cách khác: chạy bản Windows của MT5 trong máy ảo Windows (Parallels), rồi làm như Bước 2a.

### Bước 3: Chép robot vào MT5 (Windows và macOS giống nhau)
1. Trong MT5 chọn **File → Open Data Folder**, rồi mở thư mục **MQL5 → Experts**.
2. Chép tệp `secPhan-vX.Y.Z-MT5.ex5` vào thư mục đó.
   - Trên Mac, thư mục này nằm trong `~/Library/Application Support/net.metaquotes.wine.metatrader5/drive_c/Program Files/MetaTrader 5/MQL5/Experts`. Trong Finder chọn **Go → Go to Folder** rồi dán đường dẫn.
3. Trong MT5, cửa sổ **Navigator** (Ctrl+N, trên Mac ⌘N): chuột phải **Expert Advisors → Refresh**. Robot **secPhan** sẽ hiện ra.

### Bước 4: Bật robot
1. **Tools → Options → Expert Advisors**: tích **Allow algorithmic trading**.
2. Mở biểu đồ BTCUSD, ETHUSD, XAUUSD (khung nào cũng được, để nguyên cài đặt mặc định: robot tự dựng nến 45' từ M15 theo giờ UTC; quy chiếu BTC 4 giờ, vàng 3 giờ, ETH không lọc; cổ phiếu/chỉ số chỉ MUA), giống chỉ báo TradingView.
3. Kéo **secPhan** từ Navigator thả vào biểu đồ. Ở tab **Common** tích **Allow Algo Trading**. Ở tab **Inputs**:
   - **Tổng rủi ro của rổ**: mặc định 3% vốn hiện có, chia BTC 50 / ETH 30 / vàng 20 cho các mã đang có lệnh (một mã có lệnh thì dùng cả 3%). Khi số mã có lệnh đổi, robot tự đóng bớt hoặc thêm lệnh cùng SL cho đúng phần.
   - **Mã nhận diện**: giữ giống nhau trên mọi biểu đồ để chia vốn chung.
   - **Lô nhỏ nhất rủi ro quá … lần**: mặc định 2. Vốn nhỏ thì robot bỏ lệnh và báo.
   - Không giới hạn lỗ ngày. Robot báo về điện thoại khi vốn dưới 50% vốn gốc hoặc tụt 50% từ đỉnh (vẫn chạy tiếp), báo "secPhan ✓" mỗi giờ, báo tín hiệu ngược quy chiếu để vào tay.
   - **Cho phép đặt lệnh**: tắt để robot chỉ báo tín hiệu.
4. Bấm **OK**, rồi bật nút **Algo Trading** trên thanh công cụ (nút xanh).
5. Góc trái trên biểu đồ hiện trạng thái robot. Mở tab **Experts** ở cửa sổ Toolbox để xem nhật ký. Bật thông báo về điện thoại: **Tools → Options → Notifications**, nhập MetaQuotes ID của app MT5 trên điện thoại.

### Cập nhật bản mới
Tải tệp `.ex5` mới, chép đè vào **MQL5 → Experts**, gỡ robot khỏi biểu đồ rồi kéo vào lại. Robot và chỉ báo TradingView luôn cùng số phiên bản.

---

## Cấu trúc kho
| Thư mục | Nội dung |
|---|---|
| `tradingview/secPhan.pine` | Chỉ báo secPhan (Pine Script v6) đang chạy trên TradingView |
| `mt5/secPhan.mq5` | Robot secPhan cho MT5 (MQL5), dùng chung logic với bản TradingView |
| `docs/HUONG-DAN.md` | Hướng dẫn cài đặt và sử dụng chi tiết |
| `docs/LOGIC.md` | Đặc tả logic giao dịch chung, là "nguồn gốc" cho cả hai bản |
| `docs/` | Lịch sử phiên bản, danh sách chờ, kết quả nghiên cứu |
| `kiem-thu/` | Mã kiểm thử Python (dữ liệu lấy từ kho công khai) |

## Quy tắc đồng bộ TradingView ↔ MT5
- Sửa **hiển thị** (nhãn, màu, bảng): chỉ sửa `tradingview/`, ghi `[hiển thị]` trong tên commit.
- Sửa **logic** (điều kiện vào lệnh, SL, TP, dời SL, bộ lọc, quản lý vốn): sửa `docs/LOGIC.md`, `tradingview/` và `mt5/` trong **cùng một commit**.
- Kiểm tra tự động trên GitHub chặn commit đổi `tradingview/` mà không đổi `mt5/`, trừ khi tên commit có `[hiển thị]`.
- Phiên bản bắt đầu từ 1.0.0 (09/12/2026). Mỗi lần sửa ra một bộ cùng số phiên bản cho cả TradingView và MT5 (A.B.C: A đổi nền lớn, B thêm chức năng, C sửa lỗi), mỗi phiên bản một Release "secPhan vX.Y.Z". GitHub kiểm tra hai bản phải cùng số.

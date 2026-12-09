# secPhan

Bộ công cụ giao dịch của @phucduckhanh, gồm **2 sản phẩm dùng chung một logic**:

| Sản phẩm | Dùng cho | Tệp cần tải (trong Releases → Assets) |
|---|---|---|
| **Chỉ báo secPhan** | **TradingView** (xem tín hiệu, giao dịch tay) | `secPhan-vX.Y.Z-TradingView.txt` |
| **Robot secPhan** | **MetaTrader 5** (tự giao dịch trên máy Windows) | `secPhan-vX.Y.Z-MT5.ex5` |

👉 **Tải bản mới nhất: [Releases → secPhan mới nhất](https://github.com/phucduckhanh/secPhan/releases/latest)**

### Cài vào TradingView
Mở tệp `...-TradingView.txt`, chọn hết, chép. Trên TradingView mở **Pine Editor**, dán đè, bấm **Save**, rồi **Add to chart**. Nếu biểu đồ đang có bản cũ thì gỡ bản cũ.

### Cài vào MT5 (Windows)
Trong MT5: **File → Open Data Folder → MQL5 → Experts**, chép tệp `...-MT5.ex5` vào. Khởi động lại MT5 (hoặc chuột phải Expert Advisors → Refresh), kéo robot vào biểu đồ, tích **Allow Algo Trading** và bật nút **Algo Trading**. Chạy thử trên tài khoản demo trước.

---

## Cấu trúc kho
| Thư mục | Nội dung |
|---|---|
| `tradingview/secPhan.pine` | Chỉ báo secPhan v1.0.0 (Pine Script v6) đang chạy trên TradingView |
| `mt5/secPhan.mq5` | Robot secPhan cho MT5 (MQL5), dùng chung logic với bản TradingView |
| `docs/LOGIC.md` | Đặc tả logic giao dịch chung, là "nguồn gốc" cho cả hai bản |
| `docs/` | Lịch sử phiên bản, danh sách chờ, kết quả nghiên cứu |

## Quy tắc đồng bộ TradingView ↔ MT5
- Sửa **hiển thị** (nhãn, màu, bảng): chỉ sửa `tradingview/`, ghi `[hiển thị]` trong tên commit.
- Sửa **logic** (điều kiện vào lệnh, SL, TP, dời SL, bộ lọc, quản lý vốn): sửa `docs/LOGIC.md`, `tradingview/` và `mt5/` trong **cùng một commit**.
- Kiểm tra tự động trên GitHub chặn commit đổi `tradingview/` mà không đổi `mt5/`, trừ khi tên commit có `[hiển thị]`.
- Phiên bản bắt đầu từ 1.0.0 (09/12/2026, tiếp nối bản 2.8.9 cũ). Mỗi lần sửa ra một bộ cùng số phiên bản cho cả TradingView và MT5 (A.B.C: A đổi nền lớn, B thêm chức năng, C sửa lỗi), mỗi phiên bản một Release "secPhan vX.Y.Z". GitHub kiểm tra hai bản phải cùng số.

# secPhan

Bộ công cụ giao dịch riêng tư của @phucduckhanh. Kho này để riêng tư, không công khai mã.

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
- Phiên bản bắt đầu lại từ 1.0.0 (09/12/2026, tiếp nối bản 2.8.9 cũ). Số A.B.C: A đổi nền lớn, B thêm chức năng, C sửa lỗi; chỉ đổi số khi người dùng bảo.

## Lấy robot đã build
Mọi bản mới nhất ở **[Releases → secPhan mới nhất](https://github.com/phucduckhanh/secPhan/releases/latest)**, mục Assets (GitHub tự cập nhật mỗi lần sửa):
- Robot MT5: [secPhan.ex5](https://github.com/phucduckhanh/secPhan/releases/download/robot-moi-nhat/secPhan.ex5)
- Chỉ báo TradingView: [secPhan-tradingview.txt](https://github.com/phucduckhanh/secPhan/releases/download/robot-moi-nhat/secPhan-tradingview.txt) (mở, chép hết, dán vào Pine Editor, Save, Add to chart)

Cài vào MT5 trên Windows: File → Open Data Folder → MQL5 → Experts, chép `secPhan.ex5` vào, khởi động lại MT5 (hoặc bấm chuột phải Expert Advisors → Refresh), kéo "secPhan" vào biểu đồ, tích "Allow Algo Trading" và bật nút Algo Trading trên thanh công cụ.

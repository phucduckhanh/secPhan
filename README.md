# secPhan

Bộ công cụ giao dịch riêng tư của @phucduckhanh. Kho này để riêng tư, không công khai mã.

| Thư mục | Nội dung |
|---|---|
| `tradingview/secPhan.pine` | Chỉ báo secPhan v2.8.9 (Pine Script v6) đang chạy trên TradingView |
| `mt5/secPhan.mq5` | Robot secPhan cho MT5 (MQL5), dùng chung logic với bản TradingView |
| `docs/LOGIC.md` | Đặc tả logic giao dịch chung, là "nguồn gốc" cho cả hai bản |
| `docs/` | Lịch sử phiên bản, danh sách chờ, kết quả nghiên cứu |

## Quy tắc đồng bộ TradingView ↔ MT5
- Sửa **hiển thị** (nhãn, màu, bảng): chỉ sửa `tradingview/`, ghi `[hiển thị]` trong tên commit.
- Sửa **logic** (điều kiện vào lệnh, SL, TP, dời SL, bộ lọc, quản lý vốn): sửa `docs/LOGIC.md`, `tradingview/` và `mt5/` trong **cùng một commit**.
- Kiểm tra tự động trên GitHub chặn commit đổi `tradingview/` mà không đổi `mt5/`, trừ khi tên commit có `[hiển thị]`.
- Tên phiên bản giữ cố định v2.8.9 cho tới khi người dùng bảo đổi.

## Lấy robot đã build
Mỗi lần sửa `mt5/`, GitHub tự dịch ra `secPhan.ex5`: vào tab **Actions** → lần chạy "Build robot MT5" mới nhất → mục **Artifacts** → tải `secPhan-mt5`. Chép `secPhan.ex5` vào MT5: File → Open Data Folder → MQL5 → Experts, rồi khởi động lại MT5 và kéo robot vào biểu đồ (bật Algo Trading).

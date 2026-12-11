# Hai lịch cần đặt lại ở project secPhan (chuyển từ project cũ, 11/12/2026)

Dữ liệu và script: thư mục du-lieu-vn/ trong kho này (bản sao ở OneDrive > Claude > secPhan > du-lieu-vn) (chép vào thư mục chung của project mới trước khi chạy, ví dụ /mnt/project-files/secphan/du-lieu-vn).

## 1. "Thu dữ liệu VN cuối phiên" — 15:10 giờ VN, thứ Hai–thứ Sáu (CRON_TZ=Asia/Ho_Chi_Minh 10 15 * * 1-5)
Chạy python3 <thư mục du-lieu-vn>/scripts/thu_vn.py (timeout ~15 phút, chạy từ /tmp). Script lưu khớp lệnh từng giao dịch (Vietcap trading.vietcap.com.vn), nước ngoài mua/bán + room + sổ lệnh cuối phiên, nối nến 1' (services.entrade.com.vn) vào du-lieu-vn. Ngày nghỉ thì ghi nhận và thôi. Chép bản mới sang OneDrive > Claude > secPhan > du-lieu-vn nếu máy Mac đang kết nối. Chỉ nhắn khi có lỗi nguồn hoặc số khớp lệnh bất thường. Không sửa code. Cần host được phép: trading.vietcap.com.vn, services.entrade.com.vn, dchart-api.vndirect.com.vn.

## 2. "Lọc danh sách mã" — 6:04 sáng giờ VN hằng ngày (CRON_TZ=Asia/Ho_Chi_Minh 4 6 * * *)
(0) Tích luỹ nến 1' cổ phiếu VN (Entrade, dự phòng VNDirect, kèm User-Agent trình duyệt) vào du-lieu-vn/m1 và fut/VN30F1M, bỏ trùng, không ghi đè. (1) Cập nhật dữ liệu mã theo dõi và ứng viên (crypto data.binance.vision, CP VN từ kho tích luỹ, CP Mỹ nến ngày từ kho công khai). (2) Lọc mã. (3) Xếp thứ tự ưu tiên, kèm hướng hiện tại và tín hiệu mới nhất. (4) Nếu Chrome trên Mac kết nối thì cập nhật danh sách theo dõi TradingView phần "secPhan chọn" (giữ phần "Đang có"). (5) Báo ngắn gọn tiếng Việt. Không đăng nhập tài khoản chứng khoán, không đặt lệnh, không sửa code.
LƯU Ý NGUYÊN TẮC MỚI (mục 73, 75): secPhan bỏ hết lợi nhuận. Lịch cũ lọc theo "cộng R sau phí ở 3 mốc toàn kỳ / 2 năm / 6 tháng" — cần người dùng chốt lại tiêu chí lọc cho secPhan (kỹ thuật, ví dụ xu hướng rõ, khối lượng) trước khi đặt lịch; tiêu chí theo lợi nhuận thuộc robPhan.

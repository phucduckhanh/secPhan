# Lịch lọc mã cho robot (chuyển từ secPhan, 11/12/2026)

Theo nguyên tắc mới, lọc mã theo lợi nhuận thuộc robPhan (secPhan chỉ lọc theo tiêu chí kỹ thuật). Chưa đặt lịch; làm khi người dùng bảo.

## Mô tả lịch cũ (secPhan, 6:04 sáng giờ VN hằng ngày)
1. Cập nhật dữ liệu mã theo dõi và ứng viên: crypto data.binance.vision (15'), CP Mỹ nến ngày kho công khai eshaanmattoo/us_stocks, CP VN từ kho tích luỹ (secPhan/du-lieu-vn).
2. Lọc mã theo 3 mốc toàn kỳ / 2 năm / 6 tháng đều có lời sau phí + swap (cộng R từng lệnh, khung 45', quy chiếu 3 giờ, crypto 4 giờ).
3. Xếp ưu tiên theo R sau phí 6 tháng gần nhất, bằng nhau thì theo 2 năm; kèm hướng hiện tại và tín hiệu mới.
4. Báo ngắn gọn tiếng Việt. Không đăng nhập tài khoản, không đặt lệnh, không sửa code.

## Áp cho robot (cần thảo luận)
- Dùng kết quả để chọn mã đưa vào rổ và tỉ trọng rủi ro (hiện BTC 50 / ETH 30 / vàng 20, mục 3 CHO-CHINH).
- Mã kiểm thử liên quan: kiem-thu/2026-12/s67.py, s68.py (lọc altcoin, CP Mỹ), s73.py.

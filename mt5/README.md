# Robot secPhan cho MT5 (v3.4.1)

`secPhan.mq5` là Expert Advisor chạy đúng logic v3.x trong `docs/LOGIC.md`, cùng số phiên bản với chỉ báo TradingView. Hướng dẫn cài đặt và từng ô cài đặt: [docs/HUONG-DAN.md](../docs/HUONG-DAN.md) mục 5–8.

Tóm tắt:
- Lướt trong phiên: nến 45' dựng từ M15 của sàn theo mốc giờ UTC, Supertrend(10, hệ số theo dòng mã), lọc quy chiếu Supertrend(10,3) 3 giờ (crypto 4 giờ, ETH không lọc). Cổ phiếu, chỉ số: nến ngày, chỉ MUA. Khung biểu đồ nào cũng được.
- Vào lệnh thị trường khi nến lướt đóng, SL bảo hiểm đặt sẵn trên sàn (vàng 3 ATR, crypto 2 ATR). Thoát khi Supertrend đổi chiều hoặc chạm SL. Không chốt từng phần, không TP.
- Tổng rủi ro 3% vốn hiện có cho cả rổ, chia BTC 50 / ETH 30 / vàng 20 (mã khác 20) cho các mã đang có lệnh; 3% là trần cứng; chia lại khối lượng khi số mã có lệnh đổi.
- Không giới hạn lỗ ngày, không dừng khi sụt vốn. Báo về điện thoại khi vốn dưới 50% vốn gốc hoặc tụt 50% từ đỉnh, báo "secPhan ✓" mỗi giờ, báo tín hiệu ngược quy chiếu để vào tay.
- Bỏ lệnh khi spread > 0,25 ATR, ký quỹ dùng > 50% vốn, hoặc lô nhỏ nhất rủi ro quá 2 lần mức.
- Chỉ coi lệnh đã vào/đã đóng khi máy chủ xác nhận; đóng chưa xong thì không mở chiều ngược và thử lại mỗi phút.
- Nhật ký lệnh CSV (thư mục Common › Files) để đối chiếu giá khớp, trượt giá, phí, swap với TradingView.
- Chỉ chạy tài khoản hedging. Trong Strategy Tester, giờ dữ liệu mặc định GMT+2/+3 như Pepperstone.

Chạy demo Pepperstone ít nhất 1–2 tuần trước khi dùng tiền thật. Dùng một tài khoản riêng cho robot.

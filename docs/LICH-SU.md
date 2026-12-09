# Lịch sử phiên bản secPhan

secPhan gồm hai sản phẩm dùng chung một logic (docs/LOGIC.md): chỉ báo TradingView (`tradingview/secPhan.pine`) và robot MT5 (`mt5/secPhan.mq5`). Mỗi lần sửa ra một bộ cùng số phiên bản cho cả hai.

Đánh số `A.B.C`: A đổi nền lớn, B thêm chức năng, C sửa lỗi/chỉnh nhỏ. Bản đầu tiên là 1.0.0 (09/12/2026).

- **1.1.0** (09/12/2026): sửa logic theo kiểm thử vàng nến 1 phút 01/2020–11/2026 (NGHIEN-CUU.md). Thêm cách chốt lời "SL kéo theo ATR" (mặc định, 3 ATR, cả lệnh đóng một lần; TP1–TP4 để tham khảo; vẫn chọn được 4 TP); khung dưới 4 giờ chỉ vào lệnh khi H4 và ngày cùng hướng (EMA50); TradingView cảnh báo khi xem vàng/ngoại tệ/CFD ở khung dưới 1 giờ. Robot MT5: một lệnh không TP, kéo SL mỗi nến mới. Kết quả kiểm thử: khung 15 phút −0,05R/lệnh (2020–23); H4 SL kéo +0,20R / +0,35R (2020–23 / 2024–26); "quét SL rồi đánh ngược" lỗ ở mọi khung nên không thêm.
- **1.0.0** (09/12/2026): bản đầu tiên. Tín hiệu MUA/BÁN theo xu hướng (EMA 21/50/200, khung lớn, nhịp hồi về EMA21, nến xác nhận, RSI, lọc DMI, điểm setup ≥ 60); SL theo đỉnh/đáy 10 nến, 4 TP (1 / 1,5 / 2 / 3R, mỗi TP chốt 1/4, dời SL); quản lý vốn: rủi ro 1%/lệnh, giới hạn lỗ ngày 3%, robot dừng khi sụt 15% từ đỉnh; cổ phiếu VN (bước giá, trần/sàn theo sàn, T+2 cho lệnh MUA); MUA bật đáy (VIX Fix + khối lượng, mặc định tắt); hiển thị: nhãn lệnh đang chạy thẳng hàng theo giá, lệnh đã qua 2 dòng có ngày (rê chuột xem đủ), TP xanh lá như bảng giá (TP1 đậm nhất), TP đã chạm xanh lá sẫm, SL cam, BÁN hồng sẫm, "Đảo chiều trong khuyến nghị" tím nhạt; mặc định vẽ 20 lệnh cũ.

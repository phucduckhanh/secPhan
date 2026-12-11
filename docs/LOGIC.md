# Đặc tả logic secPhan

Phiên bản: v1.2.1 (11/12/2026; 1.0.0 xây mới từ đầu, 1.0.1 lấy giao diện 3.5.0, 1.1.0 chốt lãi theo 1' và vùng theo từng nến, 1.2.0 mặc định chốt theo khung xem, 1.2.1 nhãn đúng giá/sát nến và tên khung kiểu TradingView; bản cũ v1.0.0–v3.5.0 ở nhánh `luu-tru-v3`, Releases cũ, `docs/luu-tru/` và `tradingview/luu-tru/`).

secPhan là chỉ báo TradingView **phân tích kỹ thuật thuần**: không vốn, không phí sàn, không lợi nhuận tiền. Chỉ dựa vào giá, khối lượng và công cụ kỹ thuật chuẩn với tham số sách. Căn cứ chọn công cụ: `nghien-cuu/` và báo cáo https://claude.ai/artifact/VK5vXZc6265NsYqtbvKtS8 (dữ liệu VN 2012–2026). Mọi trao đổi, phản biện, thống nhất: `docs/NHAT-KY.md` (mục 77–101).

## 1. Tín hiệu (việc 1: một khung độc lập)
- Supertrend(10, 3) trên chính khung đang xem, nến đã đóng. Chuyển tăng → **MUA**, chuyển giảm → **BÁN**. Vào ở giá đóng nến tín hiệu, mỗi lúc một lệnh.
- Hệ số 3 cho mọi mã (thử 2 / 2,5 / 3 / 3,5 / 4 trên nến ngày, 45', 1 giờ, 15': 3 cân bằng và bền nhất; `nghien-cuu/ket-qua/he_so.txt`). Chỉnh tay được.
- Chiều lệnh mặc định Cả hai (cổ phiếu VN: BÁN = bán hàng đang có).
- ★ khi động lượng Squeeze (BB 20/2 trong Keltner 20/1,5) cùng hướng tín hiệu: lọc duy nhất cải thiện ở cả nến ngày lẫn 45'.
- Căn cứ hiện trong tooltip: Squeeze, MACD 12/26/9, khối lượng/MA20, RSI 14, EMA 50 so EMA 200, khung trên. Không dùng ADX (làm kết quả xấu đi ở mọi khung).
- Chấm điểm mua/bán đẹp trong xu hướng: RSI 14 thoát 30 (70), hoặc WaveTrend(10,21) cắt lên dưới −53 (cắt xuống trên +53).

## 2. Khung trên (việc 2, tuỳ chọn)
- Tắt (mặc định) / Hiện / Lọc. Tích từng khung 15', 45', 1 giờ, 4 giờ, Ngày, Tuần; mặc định tích 45'. Chỉ khung lớn hơn khung đang xem có tác dụng.
- Hướng khung trên = Supertrend(10,3) nến khung trên ĐÃ ĐÓNG (không vẽ lại). Lọc: chỉ vào khi mọi khung đã tích cùng hướng; tín hiệu bị lọc vẽ ▲/▼ mờ kèm lý do.

## 3. SL và thoát
- SL = đường Supertrend, dời theo giá, chỉ dời theo hướng có lợi. Nến đóng qua đường → thoát hết (cùng nến vào lệnh ngược).
- Thoát sớm theo khung dưới khi đang lời: Supertrend(10,3) khung dưới đổi chiều (chạm 1 lần) → chờ; nến khung dưới thứ 2 vẫn ngược → báo thoát ở giá đóng nến đó; quay lại thì huỷ. Từ 1.2.0 (người dùng 11/12 23:12): MẶC ĐỊNH TẮT, chốt theo Supertrend khung xem; chốt theo khung nhỏ là tuỳ chọn CHƯA HOÀN THIỆN: chọn tay 1 / 2 / 3 / 5 / 15 hoặc «Theo loại mã» (ma trận 2026, nghien-cuu/ket-qua/ma_tran_ngoai.txt + ma_tran_ltf.txt): Crypto, vàng/bạc, CP Mỹ → khung xem (vàng khung 15' → 5'); Ngoại tệ → 5'; CP VN → 2' (khung ≤ 30'), 5' (45'), 1' (≥ 1 giờ, D). Bảng có dòng «Chốt lãi»: đang theo khung xem (chưa chọn, kèm gợi ý theo mã) hay khung nhỏ bao nhiêu phút.
- Chưa báo thoát sớm khi xu hướng + khối lượng khoẻ (mục 86): động lượng Squeeze cùng hướng và đang mạnh lên, khối lượng ≥ MA20, khung trên đã tích cùng hướng. Đường Supertrend luôn có hiệu lực.

## 4. Mục tiêu kỳ vọng
- Một mục tiêu, tính lại mỗi nến: vùng có ≥ 2 công cụ cách nhau ≤ 0,5 ATR trong các ứng viên đỉnh/đáy xoay (5/5, 12 gần nhất), dải Bollinger 20/2, đỉnh/đáy 52 nến, Fibonacci 1,272 / 1,618 (từ đáy/đỉnh 20 nến trước khi vào tới giá thuận nhất). Không có vùng trùng thì lấy ứng viên gần nhất cách ≥ 1 ATR; không có thì giá ± 3 ATR. Mục tiêu chỉ dời theo hướng lệnh; giá vượt thì dời lên mức kế tiếp. Chỉ để tham khảo, không phải lệnh bán.
- Vùng từ giá vào tới mục tiêu chia 5 phần bằng nhau, màu nhạt dần, vạch chấm mờ. Tỉ lệ đạt = phần cao nhất giá đã chạm (k/5).

## 5. Trạng thái từng nến
Chờ tín hiệu · Giữ · Giữ – SL đã qua giá vào · Giữ – xu hướng + KL khoẻ · Cảnh báo: khung dưới đảo chiều, chờ nến xác nhận · Cân nhắc chốt ⅓ (đã tới mục tiêu mà xu hướng/KL không còn khoẻ) · Thoát.

## 6. Cổ phiếu VN: T+2 (cả hai chiều)
- Mũi tên T0 (nến vào), T1 (nến đầu ngày giao dịch kế tiếp), T2 (nến đầu phiên chiều 13:00 ngày giao dịch thứ hai; biểu đồ ngày: nến ngày thứ hai). Thoát trước T2 → "Thoát – chưa bán được (T+2)", báo lại khi tới T2.

## 7. Hiển thị và thông báo
- Giao diện theo 3.5.0 (chỉ hiển thị, logic không đổi): màu MUA xanh dương / BÁN hồng sẫm / SL cam / mục tiêu xanh lá. Nhãn vào lệnh đặt ngoài SL, cách xa nến, đường chấm + mũi tên ngang chỉ đúng giá vào; nhãn đóng ✓/✕ ngoài vùng nến của cả lệnh, mũi tên chỉ đúng giá đóng.
- Lệnh đang chạy: vùng SL (giá vào → đường Supertrend của từng nến) và 5 phần mục tiêu (giá vào → mục tiêu của từng nến) tô theo TỪNG NẾN: SL dời / mục tiêu tính lại thì vùng đổi ngay ở nến đó. 5 phần phân biệt bằng màu đậm (gần giá vào) nhạt dần, không ghi chữ; vạch chấm mờ mảnh ở giá vào, ranh giới 5 phần và mục tiêu. Vùng SL luôn cam.
- Cột khuyến nghị bên phải như 3.5.0 (cách nến hiện tại 18 nến): Mục tiêu / MUA-BÁN / SL theo thứ tự giá tự nhiên, mỗi nhãn đặt đúng giá (kiểu nhãn chỉ trái), mũi tên ngang thẳng (MUA/BÁN chỉ về nến vào lệnh, SL và Mục tiêu chỉ vào mép vùng). Nhãn SL luôn màu cam, ghi "SL giá (%)". Chỉ khi hai mức trùng/quá gần mới giãn nhãn và nối góc vuông. Không mũi tên chéo.
- Nhãn vào/đóng không chèn nến, không chèn nhau: đặt ngoài 20 nến trước và SL; nến kế tiếp (20 nến, kể cả khi lệnh đã đóng) chạm vào thì dời xa thêm; nhãn cùng phía gần nhau (< 30 nến) thì giãn 1,8 lần khoảng đệm; mũi tên vẫn chỉ đúng giá.
- Lệnh đã qua: giữ hình vùng theo từng nến, mờ. Đường SL (Supertrend), vạch vùng và mục tiêu vẽ dạng BẬC THANG theo từng nến, không nối chéo. SL đã qua giá vào thì không tô cam đè vùng mục tiêu.
- Giới hạn tính toán (gói Basic): chỉ tính 2500 nến gần nhất; khung dưới 1' chỉ tính 5000 nến 1' gần nhất; khung trên nhỏ hơn khung đang xem không tải.
- Bảng tiêu đề xanh dương, dòng xen kẽ, cỡ chữ chọn được; dòng bản quyền "secPhan vX.Y.Z · © @phucduckhanh". Thông số ẩn khỏi dòng trạng thái. Menu cài đặt: 1. Hiển thị, 2. Lệnh và thoát, 3. Khung trên (lựa chọn) trước; 4. Thông số (Supertrend, khoảng cách cột nhãn, số lệnh giữ, đòn bẩy) ở cuối.
- Bảng gọn 9 dòng (rê chuột xem đủ, chữ ngắn để không tràn bảng; dòng Lệnh: giá vào → mục tiêu): tiêu đề, Hướng, Lệnh, Trạng thái, Thoát khi, Đã qua, Giờ, Ký quỹ, T+2.
- Lệnh đã qua (giữ 20): % giá đổi, số bước giá, đạt k/5, lý do thoát. Không ghi tiền.
- Ký quỹ chỉ để xem: VN 1:1, vàng/crypto/ngoại tệ 1:100, cổ phiếu Mỹ 1:5, mã khác 1:10; chỉnh tay được.
- Thông báo: MUA/BÁN (đóng nến), THOÁT (trong nến), tới T2.

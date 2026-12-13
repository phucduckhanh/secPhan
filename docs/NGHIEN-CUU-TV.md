# Nghiên cứu secPhan trên dữ liệu TradingView

Ưu tiên dữ liệuTV sẵn có theo các nhóm đã thống nhất; VN ghi chú để nghiên cứu sau cùng. Các mã theo dõi EURUSD/XAUUSD/XAGUSD/ETH/BTC là điểm kiểm ban đầu; bổ sung đại diện cổ phiếu Mỹ và phân ngành để tách ngành→nhóm→mã→khung.

Không xuất đượcCSV với Basic nên dùng indicator nghiên cứu riêng trên chính chart: số liệu tổng hợp hiện trong bảng/tooltip, không tải thêmOHLC hoặc dùngAPI ngoài. Không Publish hoặc ghi đè scriptcloud khác. Mỗi kết quả phải ghi đúngprefix:ticker, khung, khoảng thời gian, số mẫu, công thức và giả định. Các cửa sổ đã xem chỉ là khảo sát, không tự gọi ngoài mẫu mới hoặc tối đa lợi nhuận.

`tradingview_research.pine` so9 ứng viên, BUY/SELL kỹ thuật hai chiều (cổ phiếu/quỹ chỉBUY). CùngSL2ATR/TP3ATR của benchmark đã đóng, vào mở nến kế, giữ tối đa12 giờ giao dịch theo số nến (chart ngày20 phiên),1 vị trí/mô hình. GapSL lấy giá mở bất lợi; cùngnến chạmSL/TP tínhSL trước. Chỉ là mô hình thử điểm vào, không mô phỏng đầy đủ TP động/thoátsecPhan hoặc lợi nhuận tài khoản. Chưa tính chi phí/khả năngkhớp/quyềnbán.

Thu hẹpEMA không tự xác nhận đảo chiều; MA vàST cùng dựa vào giá. Phân biệt lọc cứng làm bỏ tín hiệu với cảnh báo sớm vẫn giữ điểm chuẩn. Chỉ điều chỉnh mặc định riêng khi đủ mẫu, ổn định nhiều giai đoạn và không chọn theo một cửa sổ đẹp.

Đã đọc trực tiếp số liệu thanh khoản31 cổ phiếu trênTV, kết thúc16:35:55 ngày13/12/2026: [danh mục TV theo nhóm](DANH-MUC-TV.md), [biên bản nguồn](kiem-chung-1.4.0/tv-liquidity-2026-12-13.json). Đây là đoAVG30 trên giao diện, chưa phải thống kê lệnh hoặc kết luận ổn định60 phiên. Bộ sàng lọc ban đầu dùnggiá×AVG30 (xấp xỉ), không gọi là giá trị giao dịch bình quân thực.

Mục tiêu tối ưu riêng theo loại thị trường → ngành → nhóm → mã → nguồn TV/khung/phiên. Tôn chỉ là đo và điều chỉnh tham số từng chỉ số, vào sát nhịp và giảm nhiễu; đối chiếu cùng công thức vào/thoát, số lần đảo sai, độ trễ, cơ hội bỏ lỡ, biên thuận/nghịch, kỳ vọng biến động giá/ATR và sụt giảm. Chỉ chọn riêng khi cải thiện bền qua nhiều giai đoạn, tham số lân cận và đủ mẫu. Chưa đủ thì kế thừa mức nhóm đã kiểm hoặc giữ mốc chuẩn có ghi rõ. Chỉ dùng dữ liệu TV; không nghiên cứu tích hợp tài khoản/sàn khác. Nến, giá và KL cùng nguồn; tín hiệu xác nhận dùng nến đã đóng.

Kết quả chiến lượcTV: đang thu thập, chưa công bố xếp hạng lợi nhuận. Không gánmã nào là cao nhất từ KL hoặc mức tăng giá quá khứ.

`tradingview_profiles.pine` đo 9 cấu hình Supertrend: ATR7/10/14 × hệ số2/3/4. Quy tắc thống nhất: quyết định ở nến đóng, vào/thoát mở nến kế, thoát khi ST đổi chiều; TP không ép chốt. Cổ phiếu cơ sở BUY/THOÁT theo sản phẩm, mã khác hai chiều. Thống kê ba đoạn70/15/15, bỏ lệnh cắt ranh giới và chưa thoát; chuẩn hoá theoATR14 lúc tín hiệu vào. PF tính trên các biến động đã chuẩn hoá, sụt giảm chỉ theo lệnh đóng, không phải tài khoản. Đo thêm đảo lỗ trong3 nến, MFE/MAE và thanh khoản60 phiên trên chart1D. Cửa sổ đã quan sát là khảo sát; chỉ chọn trên tập xác nhận rồi ghi riêng kết quả giữ lại, không xem toàn lưới giữ lại rồi gọi ngoài mẫu chưa đụng.

Hai công cụ nghiên cứu tách khỏi chỉ báo chính để giữ tải và không tự thay tín hiệu. Mỗi lần thay tham số sản phẩm phải kèm mã nguồn phép thử, khoảng dữ liệu, số lệnh, nguồn, kiểm sai/nhịp bỏ lỡ và lý do chọn; chưa đủ thì ghi chờ, không gán tối ưu. Không lấy kết quả9 cấu hìnhST làm bằng chứng mọi chỉ số còn lại đã được tối ưu.

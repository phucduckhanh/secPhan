# robPhan — robot MT5 cho secPhan

Tách từ kho `phucduckhanh/secPhan` ngày 11/12/2026 theo quyết định của chủ kho:
- **secPhan** = chỉ báo TradingView độc lập, khuyến nghị chỉ dựa vào tín hiệu mua/bán của chỉ số, khối lượng và công cụ phân tích kỹ thuật (không vốn, rủi ro %, phí, kỳ vọng).
- **robPhan** = robot MT5 tự giao dịch: phần vốn, rủi ro, phí, swap, phân bổ, kiểm thử có phí nằm ở đây. Khi secPhan hoàn thiện, robot sẽ build theo logic tín hiệu của secPhan (liên kết sang kho này).

## Nội dung
- `mt5/secPhan.mq5`: robot hiện tại (bản 3.5.0, logic 45' có lọc quy chiếu; xem `docs/LOGIC.md`).
- `.github/workflows/build-mt5.yml`: build .ex5 bằng GitHub Actions.
- `kiem-thu/`: mã kiểm thử Python (cộng R sau phí + swap).
- `docs/`: logic, hướng dẫn, nghiên cứu, lịch sử (bản chép lúc tách).
- `docs/CHO-CHINH.md`: các vấn đề phân tích để chỉnh robot sau.

## Phiên bản
Bắt đầu từ **robPhan v1.0.0** (11/12/2026) = robot của secPhan 3.5.0 (logic 45' có lọc quy chiếu, rủi ro tổng 3% chia 50/30/20), đổi tên thành robPhan, đánh số độc lập với secPhan. Lịch sử bản cũ (secPhan 1.0.0–3.5.0) xem `docs/LICH-SU.md`.

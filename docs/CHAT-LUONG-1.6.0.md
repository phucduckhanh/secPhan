# Kiểm chứng secPhan 1.6.0

Trên nền 1.5.1 ([CHAT-LUONG-1.5.1.md](CHAT-LUONG-1.5.1.md)); không đổi tín hiệu.

- Dòng 15 «Giờ biến động»: hệ số 24 giờ theo nhóm lấy từ [nghien-cuu/ket-qua/dot3/](../nghien-cuu/ket-qua/dot3/) (trung bình các mã cùng nhóm). Giờ VN đổi từ giờ sàn bằng chênh lệch `hour(timenow)` nên tự theo giờ hè Mỹ. Các dòng Đầy đủ tiêu chí dời xuống 16–19, khoảng chừa watermark ở dòng 20 (bảng 21 dòng).
- `showGood = goodIn == "Bật" or (goodIn == "Tự động" and cls != 3)`.
- Kiểm thử hợp đồng `test_160_research_defaults`.

Biên bản biên dịch gốc: [native-1.6.0.json](../kiem-thu/chi-bao/native-1.6.0.json).

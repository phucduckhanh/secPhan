# Hướng dẫn cho Claude khi sửa kho secPhan

- Người dùng viết tiếng Việt; trả lời tiếng Việt. ĐỌC docs/NHAT-KY.md Phần 1 TRƯỚC (các điểm đã thống nhất).
- secPhan (từ 1.0.0, 11/12/2026) là chỉ báo TradingView độc lập, phân tích kỹ thuật thuần: KHÔNG vốn, phí sàn, lợi nhuận tiền. Robot MT5 ở kho robPhan; `mt5/` ở đây là bản cũ, không sửa.
- Thảo luận và ghi vào docs/NHAT-KY.md trước; chỉ làm khi người dùng nói rõ "làm"/"triển khai". Mỗi trao đổi ghi thêm vào NHAT-KY.md.
- Giữ mọi bản cũ để đối chiếu (nhánh luu-tru-v3, Releases/tag v1.0.0–v3.5.0, tradingview/luu-tru/, docs/luu-tru/, backups/). Không xoá Release/tag cũ.
- Số phiên bản A.B.C (sửa nhỏ C, thêm chức năng B, đổi nền A): đổi ở indicator("secPhan vX.Y.Z"), chữ "secPhan X.Y.Z" trong bảng, dòng Phiên bản trong docs/LOGIC.md; thêm dòng vào docs/LICH-SU.md. Release tự tạo với tag `secPhan-X.Y.Z` (không dùng tag vX.Y.Z để không trùng bản cũ).
- Thay đổi chỉ hiển thị: ghi "[hiển thị]" trong tên commit.
- Không xuất bản script lên TradingView. Gói TradingView Basic chỉ lưu được 1 script (đang dùng cho bitPhan): không ghi đè script khác của người dùng.
- Không đưa thông tin tài khoản, mật khẩu, số dư thật vào kho. Chỉ lấy và lưu dữ liệu Việt Nam.

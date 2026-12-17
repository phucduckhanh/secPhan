# Hướng dẫn cho Claude khi sửa kho secPhan

- Người dùng viết tiếng Việt; trả lời tiếng Việt. ĐỌC docs/NHAT-KY.md TRƯỚC: Phần 0 (ghi chú mới), Phần A (trạng thái), Phần 1 (đã thống nhất). docs/NHAT-KY.md là file ghi chú DUY NHẤT (từ 16/12/2026): không tạo file ghi chú/tiếp nối/kế hoạch riêng.
- secPhan (từ 1.0.0, 11/12/2026) là chỉ báo TradingView độc lập, phân tích kỹ thuật thuần: KHÔNG vốn, phí sàn, lợi nhuận tiền. Robot MT5 ở kho robPhan; mã MT5 cũ chỉ còn ở nhánh luu-tru-v3 / luu-tru-v1.
- Thảo luận và ghi vào docs/NHAT-KY.md trước; chỉ làm khi người dùng nói rõ "làm"/"triển khai". Mỗi trao đổi ghi thêm vào Phần 0 của NHAT-KY.md (mới nhất ở trên).
- Giữ mọi bản cũ để đối chiếu (nhánh luu-tru-v3, luu-tru-v1 = bản 1.10.0 trước khi dọn cho 2.0.0, Releases/tag v1.0.0–v3.5.0, tradingview/luu-tru/, docs/luu-tru/, backups/). Không xoá Release/tag cũ.
- Số phiên bản A.B.C (sửa nhỏ C, thêm chức năng B, đổi nền A): đổi ở indicator("secPhan vX.Y.Z"), chữ "secPhan X.Y.Z" trong bảng, dòng Phiên bản trong docs/LOGIC.md; thêm dòng vào docs/LICH-SU.md. Release tự tạo với tag `secPhan-X.Y.Z` (không dùng tag vX.Y.Z để không trùng bản cũ).
- Thay đổi chỉ hiển thị: ghi "[hiển thị]" trong tên commit.
- Không xuất bản script lên TradingView. Gói TradingView Basic chỉ lưu được 1 script (đang dùng cho bitPhan): không ghi đè script khác của người dùng.
- Không đưa thông tin tài khoản, mật khẩu, số dư thật vào kho. Chỉ lấy và lưu dữ liệu Việt Nam.

# Hướng dẫn cho Claude khi sửa kho secPhan

- Người dùng viết tiếng Việt; trả lời tiếng Việt. ĐỌC docs/NHAT-KY.md TRƯỚC: Phần 0 (ghi chú mới), Phần A (trạng thái), Phần 1 (đã thống nhất). docs/NHAT-KY.md là file ghi chú DUY NHẤT (từ 16/12/2026): không tạo file ghi chú/tiếp nối/kế hoạch riêng.
- secPhan (từ 1.0.0, 11/12/2026) là chỉ báo TradingView độc lập, phân tích kỹ thuật thuần: KHÔNG vốn, phí sàn, lợi nhuận tiền. Robot MT5 ở nhánh `robPhan` của kho này (chép từ kho riêng robPhan 17/12/2026, lịch sử riêng, không gộp vào main); mã MT5 cũ chỉ còn ở nhánh luu-tru-v3 / luu-tru-v1.
- Thảo luận và ghi vào docs/NHAT-KY.md trước; chỉ làm khi người dùng nói rõ "làm"/"triển khai". Mỗi trao đổi ghi thêm vào Phần 0 của NHAT-KY.md (mới nhất ở trên).
- Giữ mọi bản cũ để đối chiếu (nhánh luu-tru-v3, luu-tru-v1 = bản 1.10.0 trước khi dọn cho 2.0.0, robPhan = robot MT5, forPhan = dự án mới tách từ 2.0.0, Releases/tag v1.0.0–v3.5.0, tradingview/luu-tru/, docs/luu-tru/, backups/). Không xoá Release/tag cũ.
- Số phiên bản A.B.C (sửa nhỏ C, thêm chức năng B, đổi nền A): đổi ở indicator("secPhan vX.Y.Z"), chữ "secPhan X.Y.Z" trong bảng, dòng Phiên bản trong docs/LOGIC.md; thêm dòng vào docs/LICH-SU.md. Từ 2.0.0 (người dùng chọn 17/12/2026) theo chuẩn GitHub/SemVer: Release tự tạo với tag `vX.Y.Z`; bản 1.x giữ tag `secPhan-1.x`. Tag cũ v2.4.0, v3.2.0–v3.5.0 đã có: tới số trùng thì hỏi người dùng, không xoá tag cũ.
- Trước mỗi bản: so mã với bản trước và kiểm danh sách «Đã ưng — kiểm trước mỗi bản» (docs/NHAT-KY.md Phần A) trên chart TV; ghi kết quả kiểm vào Phần 0.
- Thay đổi chỉ hiển thị: ghi "[hiển thị]" trong tên commit.
- Không xuất bản script lên TradingView. Gói TradingView Basic chỉ lưu được 1 script, nay là «secPhan 2.0.0» (thay bitPhan từ 11/12/2026): mỗi bản dán đè script này, không ghi đè script khác.
- Không đưa thông tin tài khoản, mật khẩu, số dư thật vào kho. Chỉ lấy và lưu dữ liệu Việt Nam.
- Một kho, nhiều dự án theo nhánh (17/12/2026): `main` = secPhan (tag `vX.Y.Z`); `forPhan` = dự án forPhan tách từ 2.0.0 (tag `forPhan-vX.Y.Z`); `robPhan` = robot MT5 (tag `robPhan-vX.Y.Z`); bản lưu: `luu-tru-v1` (1.10.0), `luu-tru-v2` (2.0.0), `luu-tru-v3` (3.5.0 cũ). Các nhánh chạy độc lập, không tự gộp; workflow của secPhan chỉ chạy trên main và claude/**. Làm forPhan/robPhan thì đọc ghi chú của chính nhánh đó.

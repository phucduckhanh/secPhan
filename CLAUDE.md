# Hướng dẫn cho Claude khi sửa nhánh robPhan

- Nhánh `robPhan` của kho phucduckhanh/secPhan = robot MT5 robPhan. Lịch sử riêng, không gộp vào `main` (secPhan) hay `forPhan`.
- Người dùng viết tiếng Việt; trả lời tiếng Việt, viết đủ «tham chiếu», «Supertrend» (không viết tắt).
- ĐỌC docs/NHAT-KY.md TRƯỚC: Phần 0 (trao đổi mới nhất ở trên), Phần A (trạng thái, việc chờ), Phần 1 (đã thống nhất). Đây là file ghi chú DUY NHẤT của nhánh: không tạo file ghi chú/tiếp nối/kế hoạch riêng. Mỗi trao đổi ghi thêm vào Phần 0.
- robPhan bắt đầu lại từ 1.0.0 ngày 18/12/2026 (bản cũ đã xoá khỏi nhánh, chỉ còn trong lịch sử git trước commit dọn). Số phiên bản A.B.C như secPhan (sửa nhỏ C, thêm chức năng B, đổi nền A): đổi `#define ROBPHAN_VER`, `#property version`, dòng Phiên bản trong docs/LOGIC.md; thêm dòng vào docs/LICH-SU.md. Tag/Release `robPhan-vX.Y.Z`.
- Tín hiệu theo secPhan (nhánh main, docs/LOGIC.md). Khi secPhan ra bản mới: so khác biệt, ghi vào Phần 0, hỏi người dùng có đưa vào robot không.
- Phần vốn, rủi ro, phí, swap, phân bổ, kiểm thử sau phí thuộc robPhan (secPhan không có).
- Bàn và ghi nhật ký trước; chỉ sửa mã khi người dùng nói rõ «làm»/«triển khai». Khi làm bản mới: hỏi có cập nhật hướng dẫn không, không tự làm.
- Không đưa thông tin tài khoản, mật khẩu, số dư thật vào kho.

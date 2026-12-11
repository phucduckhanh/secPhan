# Hướng dẫn cho Claude khi sửa kho secPhan

> CẬP NHẬT 11/12/2026: secPhan giờ là dự án độc lập chỉ cho TradingView; robot MT5 chuyển sang kho riêng tư phucduckhanh/robPhan. ĐỌC docs/TIEP-NOI.md TRƯỚC (nguyên tắc mới: chỉ khuyến nghị kỹ thuật, bỏ hết lợi nhuận/vốn/phí). Các quy tắc bên dưới về bộ TV + MT5 cùng số và mq5 sẽ sửa khi người dùng bảo "làm" mục 74; trong lúc chờ, không sửa mt5/ ở kho này.
- Người dùng viết tiếng Việt; trả lời tiếng Việt.
- Phiên bản hiện tại v1.0.0 (đánh số lại 09/12/2026). Mỗi lần sửa ra một BỘ cùng số phiên bản cho cả TradingView và MT5 (người dùng chốt 09/12): sửa lỗi/chỉnh nhỏ tăng C, thêm chức năng tăng B, đổi nền lớn tăng A. Đổi số ở 3 chỗ: indicator("secPhan vX.Y.Z") và các chữ "secPhan vX.Y.Z" trong Pine, SECPHAN_VER và #property version (dạng A.BC) trong mq5, dòng Phiên bản trong docs/LOGIC.md; thêm một dòng vào docs/LICH-SU.md. GitHub tự tạo Release "secPhan vX.Y.Z". Không xuất bản script lên TradingView (luôn riêng tư).
- Mỗi thay đổi LOGIC phải sửa cùng lúc: docs/LOGIC.md, tradingview/secPhan.pine, mt5/secPhan.mq5 (khi đã có). Sau khi sửa, so tín hiệu hai bản trên cùng dữ liệu (PEPPERSTONE) trước khi báo xong.
- Thay đổi chỉ hiển thị: ghi "[hiển thị]" trong tên commit.
- Sau khi sửa Pine: lưu lên TradingView (Pine Editor, Add to chart, gỡ bản cũ, lưu bố cục) và chép bản sao vào OneDrive > Claude > secPhan.
- Không đưa thông tin tài khoản, mật khẩu, số dư thật vào kho.

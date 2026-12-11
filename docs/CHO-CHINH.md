# Robot: các vấn đề chờ chỉnh (từ secPhan, 11/12/2026)

Nguồn: bảng ghi chú secPhan mục 72 và docs/NGHIEN-CUU.md phần "Phân tích 11/12/2026".

1. SL: 2,5 ATR cho cả 3 mã đạt +452R (sụt vàng 30, BTC 42, ETH 51R) so với hiện tại +425R (vàng 3 ATR, crypto 2 ATR); SL 1 ATR +476R nhưng sụt gấp đôi. Cần kiểm theo năm trước khi đổi (kiem-thu/2026-12/s78.py).
2. Vàng vào sớm khi có nến nhấn chìm/búa + khối lượng > 1,5–2 lần MA20 + cùng quy chiếu: +20 đến +88R; crypto không lợi (s76.py, s77.py).
3. Phân bổ 50/30/20 (BTC/ETH/vàng) cần xem lại vì BTC rất nhạy mốc nến 45' (s58).
4. Chưa chạy robot trên demo Pepperstone; cần so lệnh robot với TradingView.
5. Chờ quyết: lệnh con khi khung nhỏ quay lại cùng hướng (s70), ETH 15' Supertrend hệ số 4 + EMA200 (s73).
6. Người dùng 11/12 13:58: khi lệnh đã có lời thì dời SL theo cho phù hợp để khó bị lỗ hơn. Cần kiểm thử các kiểu (dời về hoà vốn khi đạt +1R / +1,5R; kéo SL theo k×ATR hoặc theo đường Supertrend sau khi có lời; khoá một phần lời). Lưu ý kết quả đã có: kéo SL sát đường Supertrend và thoát khi chạm trong nến làm tổng R giảm mạnh (s78: +149R so với +425R) vì bị quét; chốt một phần ở TP (s60) cũng giảm lời. Chọn mức dời vừa đủ xa, kiểm theo năm và nhiều mốc nến trước khi đưa vào robot.
7. Người dùng 11/12 14:09: lọc danh sách mã theo lợi nhuận (cộng R sau phí + swap, khung 45', quy chiếu 3h/4h) chuyển về robPhan. Lịch "Lọc danh sách mã" cũ của secPhan lọc theo cách này, trái nguyên tắc secPhan mới (chỉ tiêu chí kỹ thuật). Khi làm robPhan: đặt lịch lọc riêng cho robot (chọn mã đưa vào rổ, tỉ trọng rủi ro), dùng dữ liệu và script trong OneDrive > Claude > secPhan > du-lieu-vn và LICH-CHUYEN.md (phần mô tả lịch cũ).

# Kết quả TV đợt 9 — tham số Supertrend theo loại × khung, chọn ngoài mẫu (18/12/2026)

Người dùng 00:22 «Nghiên cứu tối ưu nhất». Đo trên TradingView, VN sau cùng. **Chưa sửa secPhan.pine.**

## Cách đo

- Script `nghien-cuu/dot9/tradingview_dot9.pine` (sinh bởi `tao_dot9.py`; Untitled indicator, không Save/Publish, đã gỡ sau khi đo). 28 bộ: chu kỳ ATR 7/10/14/20 × hệ số 1,5/2/2,5/3/3,5/4/5; cơ sở 10/3 (khớp đợt 8: EURUSD 1D 117 lệnh).
- 40 mã đợt 7 × 15m/45m/4h/1D (VN chỉ 1D), 5.000 nến; vào/ra theo Supertrend đảo; cổ phiếu chỉ mua. **17 lượt, 0 lỗi.**
- Luật khoá trước khi đo: chọn bộ có hệ số lời/lỗ gộp cao nhất ở nửa 1 (≥ 15 lệnh/mã); nhận nếu ở nửa 2 (ngoài mẫu) hơn 10/3 cả hệ số lời/lỗ gộp lẫn tổng % gộp, và tổng % tốt hơn ở ≥ 2/3 số mã.

## Kết quả

Số liệu: `nghien-cuu/ket-qua/dot9/tong_hop.txt`.

| Loại × khung | Chọn ở nửa 1 | Nửa 2: chọn / 10/3 (hệ số lời/lỗ, tổng %) | Mã tốt hơn | Kết luận |
|---|---|---|---|---|
| Mỹ + Chỉ số 4h | 20/5 | 2,16 / 1,47; 620 / 452 | 6/8 | **ĐẠT** |
| Crypto 45m | 10/2,5 | 1,32 / 1,16; 180 / 82 | 6/8 | **ĐẠT** |
| Vàng/bạc 45m | 7/3 | 1,07 / 1,02; 14 / 5 | 3/4 | đạt sát ngưỡng |
| Mỹ + Chỉ số 45m | 7/5 | 0,98 / 0,90; −6 / −47 | 6/8 | đạt nhưng vẫn lỗ |
| 13 loại × khung còn lại | — | thua hoặc không đủ | — | giữ 10/3 |

- Bộ tốt nhất nửa 1 thường tụt mạnh ở nửa 2 (Ngoại tệ 15m và 1D: 10/5 đứng cuối bảng nửa 2). Tối ưu tham số theo quá khứ phần lớn là khớp nhiễu; 10/3 bền.
- Tham khảo: hệ số rộng (3,5–5) hơn 10/3 ở cả hai nửa với Mỹ 4h và VN 1D; hệ số hẹp (2–2,5) ở Ngoại tệ 45m, Crypto 45m. Hợp lý: cổ phiếu có xu hướng dài cần dừng rộng, FX/crypto trong ngày đảo nhanh.

## Đề xuất (chờ người dùng chốt)

- Chỉ đổi mặc định ở 2 ô đạt rõ: **Mỹ + Chỉ số 4h → 20/5**, **Crypto 45m → 10/2,5**; còn lại giữ 10/3 (Vàng/bạc 45m chênh quá nhỏ, Mỹ 45m vẫn lỗ). Bốn hồ sơ cá nhân hoá theo mã giữ nguyên.
- Giới hạn: một lần chia đôi; khung 15m/45m chỉ phủ vài tháng. Nên đo lại trên dữ liệu mới (cuốn chiếu) trước khi phát hành.

# Kết quả TV đợt 8 — bộ lọc VÀO lệnh trên tín hiệu Supertrend (18/12/2026)

Người dùng 00:07 «Nghiên cứu nguyên tắc và phân tích để tìm ra phương án tối ưu hơn»; chọn «Đo ngay, ngắt phiên Chrome». Đo trên TradingView, VN sau cùng. **Chưa sửa secPhan.pine.**

## Cách đo

- Script `nghien-cuu/dot8/tradingview_dot8.pine` (Untitled indicator, không Save/Publish, đã gỡ khỏi chart sau khi đo). 8 mã/lượt qua `request.security`, kết quả trả về qua `runtime.error` ở nến cuối; không lưu từng lệnh.
- 40 mã đợt 7 (Ngoại tệ 8, Vàng/bạc 4, Crypto 8, Mỹ + Chỉ số 8, VN 8 chỉ 1D) × 15m/45m/4h/1D, 5.000 nến, khung chart = khung đo. **19 lượt, 140 mã×khung, 0 lỗi.**
- Cơ sở: Supertrend (3, 10) đảo → vào, đảo lần sau → ra (giữ tới lần đảo kế, không TP/SL); cổ phiếu/quỹ chỉ mua. Biến thể: chỉ vào khi bộ lọc cùng chiều, không thì đứng ngoài tới lần đảo sau; 9–10 đổi tham số Supertrend.
- Chỉ số: số lệnh, % lệnh dương, tổng % thay đổi giá theo chiều lệnh, hệ số lời/lỗ; hai nửa thời gian chia ở giữa khoảng dữ liệu.
- Luật khoá trước khi đo: biến thể thắng ở loại × khung khi tốt hơn cơ sở cả tổng % lẫn hệ số lời/lỗ ở ≥ 2/3 số mã (mã cần ≥ 30 lệnh cơ sở) VÀ cùng chiều ở cả hai nửa (đọc là: quá nửa số mã tốt hơn ở nửa 1 và quá nửa ở nửa 2).

## Kết quả

Số liệu đủ: `nghien-cuu/ket-qua/dot8/tong_hop.txt`. Chỉ 10/190 phép thử đạt luật (≈ 5%, mức có thể do may rủi):

| Biến thể | Đạt ở loại × khung | Ghi chú |
|---|---|---|
| 1 ADX > 20 | 0/19 | Bỏ ~½ lệnh, mất phần lớn lời (Vàng/bạc 1D: 419 → −18) |
| 2 EMA200 cùng phía | 2/19 (Crypto 4h, Ngoại tệ 45m) | Hệ số lời/lỗ thường tăng nhưng tổng % giảm ở Mỹ, VN, Vàng/bạc 4h |
| 3 RSI > 50 | 0/19 | Gần như trùng cơ sở: lúc Supertrend đảo RSI hầu như đã cùng chiều |
| 4 CCI > 0 | 1/19 (Mỹ 15m) | Như trên |
| 5 Stoch > 50 | 2/19 (Ngoại tệ 15m, Vàng/bạc 15m) | Chênh rất nhỏ (tổng 12 → 13, 47 → 57) |
| 6 RSI + CCI + Stoch (điểm E) | 2/19 (Ngoại tệ 15m, Vàng/bạc 15m) | Như 5 |
| 7 KL ≥ MA20 | 1/19 (Crypto 4h) | TVC GOLD/SILVER không có khối lượng |
| 8 Choppiness < 61,8 | 0/19 | Gần như trùng cơ sở |
| 9 Supertrend 10/4 | 1/19 (Mỹ 4h) | Ít lệnh hơn, lệch mạnh theo mã (Crypto 1D tổng gấp đôi nhờ DOGE, BNB) |
| 10 Supertrend 14/2 | 1/19 (Crypto 45m) | Gấp đôi số lệnh, thường kém hơn |

## Kết luận

- Không bộ lọc VÀO nào tốt hơn cơ sở một cách ổn định theo loại hoặc theo khung. Các ô «đạt» rải rác, không nối thành quy luật (ví dụ EMA200 đạt Crypto 4h nhưng thua Crypto 15m, Mỹ 1D/4h).
- RSI/CCI/Stoch/Choppiness tại lúc Supertrend đảo gần như luôn đã cùng chiều nên lọc thêm chỉ bỏ vài lệnh; không đáng thêm vào chỉ báo.
- ADX và EMA200 bỏ khoảng một nửa lệnh; lời của Supertrend dựa vào vài nhịp dài nên bỏ lệnh thường bỏ luôn nhịp lớn.
- **Người dùng chốt 18/12 00:21:** giữ phần VÀO của secPhan như 2.0.0 (không thêm bộ lọc). Hướng còn lại đáng đo nếu muốn tiếp: dùng EMA200/ADX chỉ để HIỂN THỊ bối cảnh (không chặn tín hiệu), hoặc quay lại phần thoát/TP theo từng loại.

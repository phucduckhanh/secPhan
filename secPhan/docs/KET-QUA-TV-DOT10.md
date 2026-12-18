# Kết quả TV đợt 10 — cách thoát của 2 ô Supertrend theo loại (18/12/2026)

Việc chờ (2) từ 18/12 07:37: 2.1.0 cho 2 ô Supertrend theo loại (Mỹ + Chỉ số 4h 20/5, Crypto 45m 10/2,5) thoát theo khung xem, đè quy tắc thoát theo mã → loại của đợt 7. Người dùng 18/12 12:17 chọn «Làm cả 3, gộp một bản». Đo trên TradingView (Chrome người dùng).

## Cách đo

- Script `nghien-cuu/dot10/tradingview_dot10.pine` (sinh bởi `nghien-cuu/tao_dot10.py` từ đúng `tradingview/secPhan.pine` 2.1.1; Untitled, không Save/Publish, đã gỡ). 5.000 nến; ghi mỗi lệnh (giờ vào, % theo chiều lệnh) ra Pine logs. Script đo chỉ đổi: cho phép hồ sơ theo loại khi chọn «Tự động: nhỏ hơn 1 bậc».
- Biến thể: **K** = thoát theo khung xem (đúng 2.1.1); **L** = nhỏ hơn 1 bậc (45m → 15m, 4h → 1h; 2 nến xác nhận, còn lời); **R** = quy tắc đợt 7 (chọn K hoặc L theo symRules/typeRules của mã); **O** = 2.0.0 (tắt Cá nhân hoá: 10/3 + đợt 7).
- Mã: Crypto BINANCE BTC/ETH/SOL/BNB/XRP/DOGE/ADA/LINK USDT 45m (ETH có hồ sơ riêng 14/2, chỉ ghi tham khảo); Mỹ + Chỉ số BATS SPY/QQQ/NVDA/AAPL/MSFT/AMZN/META/TSLA 4h. **48 lượt, 0 lỗi**; nến con phủ đủ từ nến đầu.
- Luật khoá trước khi xem số (ghi trong `nghien-cuu/dot10/tong_hop.py`): (1) loại × khung như đợt 7: L tốt hơn K ở ≥ 2/3 mã → nhỏ hơn 1 bậc, K ở ≥ 2/3 → khung xem, còn lại giữ khung xem; (2) đổi ô sang R chỉ khi R hơn K tổng % gộp ở **cả hai nửa** thời gian và hệ số lời/lỗ gộp; (3) cảnh báo nếu O hơn cách được chọn ở cả hai nửa.

## Kết quả

Số liệu: `nghien-cuu/ket-qua/dot10/tom_tat.json` → `tong_hop.md/json`.

| Ô | Cách | lệnh | tổng % | lời/lỗ | nửa 1 | nửa 2 |
|---|---|---|---|---|---|---|
| Crypto 45m (7 mã) | K khung xem (2.1.1) | 1013 | +368 | 1,40 | +217 | +151 |
| | L nhỏ hơn 1 bậc | 1014 | +345 | 1,40 | +163 | +182 |
| | R đợt 7 | 1014 | +356 | 1,41 | +173 | +183 |
| | O 2.0.0 | 803 | +254 | 1,33 | +128 | +126 |
| Mỹ + Chỉ số 4h (8 mã) | K khung xem (2.1.1) | 309 | +1.626 | 2,77 | +950 | +676 |
| | L nhỏ hơn 1 bậc | 309 | +507 | 1,77 | +308 | +199 |
| | R đợt 7 | 309 | +1.591 | 2,83 | +908 | +683 |
| | O 2.0.0 | 680 | +1.385 | 1,87 | +918 | +468 |

- Crypto 45m: L tốt hơn K ở 3/7 mã (chưa rõ → giữ khung xem). R hơn K ở nửa 2 nhưng thua ở nửa 1 → không đạt luật (2).
- Mỹ + Chỉ số 4h: K tốt hơn L ở 8/8 mã. R chỉ khác K ở AMZN (đợt 7 chọn nhỏ hơn 1 bậc); với 20/5, AMZN khung xem +89% so với nhỏ hơn 1 bậc +55%, thua cả hai nửa.
- Cả 2 ô: K hơn O (2.0.0) ở cả hai nửa → hồ sơ Supertrend theo loại của 2.1.0 vẫn đứng, không cảnh báo.

## Kết luận

Giữ thoát theo khung xem cho 2 ô theo loại (như 2.1.0–2.1.1); 2.1.2 chỉ ghi «đợt 10 xác nhận» trong tooltip. Giới hạn: một lần chia đôi; dữ liệu trùng phần lớn với đợt 9 (đo cách nhau vài giờ), nên vẫn nên đo lại cuốn chiếu khi có thêm vài tuần dữ liệu mới.

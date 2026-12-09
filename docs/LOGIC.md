# Đặc tả logic secPhan (dùng chung TradingView và MT5)

Tài liệu này là "nguồn gốc" của logic giao dịch. `tradingview/secPhan.pine` và `mt5/secPhan.mq5` phải làm đúng như mô tả dưới đây. Sửa logic thì sửa tài liệu này trước, rồi sửa cả hai bản trong cùng một commit.

Phiên bản: v2.4.0 (09/12/2026: bản TradingView; robot MT5 đang làm lại theo logic v2.x, tới khi xong robot cũ vẫn chạy logic v1.1.0 ở phần dưới).

## Logic v2.x (TradingView)

Căn cứ: kiểm thử vàng 1 phút 2020–11/2026 và BTC/USD Bitstamp 1 phút 06/2018–12/2026, có phí (vàng 0,3 USD/oz, BTC 0,06%), mã ở kiem-thu/2026-12 (s1–s6, lib2). Báo cáo: docs/NGHIEN-CUU.md.

1. Xu hướng ngày: nến ngày ĐÃ ĐÓNG gần nhất `close > EMA50(ngày)` thì chỉ MUA, `<` thì chỉ BÁN (`request.security(..., "D", close[1] / ta.ema(close, 50)[1], lookahead_on)`). Tắt được.
2. Supertrend `ta.supertrend(3, 10)` trên khung biểu đồ (khuyên 1 giờ, hoặc 4 giờ).
3. MUA: nến đóng làm Supertrend chuyển từ giảm sang tăng và xu hướng ngày tăng. BÁN ngược lại. Vào ở giá đóng nến tín hiệu.
4. SL bảo hiểm: `giá vào ∓ 3 × ATR(14)` của nến tín hiệu; 1R = khoảng này. Chạm trong nến thì đóng ở SL (nến mở vượt SL thì đóng ở giá mở).
5. Thoát chính: nến đóng làm Supertrend đổi chiều ngược lệnh, đóng ở giá đóng nến đó. Cùng nến có tín hiệu ngược chiều thì vào lệnh mới.
6. Tùy chọn (mặc định tắt): chạm 1R thì chốt 1/2 và dời SL về giá vào.
7. Khối lượng: vốn × % rủi ro / (1R × hợp đồng 1 lot), làm tròn xuống theo bước khối lượng.
8. Chỉ một lệnh mỗi lúc. Thống kê bảng = mọi lệnh đã đóng trên các nến đã tải, chưa trừ phí.

Kết quả kiểm thử (lời TB mỗi lệnh 2020–23 / 2024–26): vàng 1 giờ +0,10R / +0,39R (~60 lệnh/năm), BTC 1 giờ +0,29R / +0,13R (~80–100 lệnh/năm), vàng 4 giờ +0,20R / +0,60R, BTC 4 giờ +0,65R / +0,24R. Tỷ lệ thắng 32–52%. Khung 15 phút không có lợi thế.

### Bổ sung v2.1.0
9. Cặp khung (mục "Cặp khung"): "Tự động theo mã" = cổ phiếu dùng Tuần → Ngày (xu hướng tuần = Supertrend tuần, quyết định nến ngày), mọi mã khác Ngày → 1 giờ; chọn tay được "Ngắn: Ngày → 1 giờ", "Dài: Tuần → Ngày", "Tự chọn". Tín hiệu luôn tính trên nến khung QUYẾT ĐỊNH đã đóng (`request.security(..., lookahead_on)` với `[1]`): xem khung nhỏ hơn thì tín hiệu hiện khi nến khung quyết định đóng; xem khung lớn hơn chỉ có bảng. Tùy chọn 15 phút (mặc định tắt): quyết định nến 15 phút, cần 4 giờ và 1 giờ cùng chiều.
10. Chiều lệnh "Tự động": cổ phiếu chỉ MUA (BÁN lỗ ở 8/9 mã cổ phiếu khi thử), mã khác cả hai.
11. Độ mạnh tín hiệu (chỉ chấm, không đổi lệnh trừ khi bật "Chỉ vào lệnh MẠNH"): ★ nếu khối lượng nến tín hiệu > SMA20 khối lượng; ★ nếu MUA có `đỉnh 50 nến trước − giá vào < 2 ATR` (BÁN: `giá vào − đáy 50 nến < 2 ATR`). ★★ MẠNH, ★ VỪA, · YẾU. Kiểm thử (s8, s9): ★★ tốt nhất ở vàng/BTC 1 giờ và 4 giờ (vàng 1 giờ +0,13R/+0,73R, BTC 4 giờ +1,40R/+0,65R mỗi lệnh), không sao kém nhất; né lệnh gần kháng cự lại làm kém đi. Mặc định vẫn vào mọi lệnh vì tổng R cao nhất.

### Bổ sung v2.2.0
12. Lệnh ngược xu hướng ngày (tùy chọn "Tự động/Bật/Tắt", Tự động = chỉ crypto khi khung quyết định 4 giờ và cặp khung Ngày → …): cho MUA khi ngày dưới EMA50 nếu Supertrend(10,3) nến ngày ĐÃ ĐÓNG đang TĂNG; cho BÁN ngược lại. Kiểm thử s10: BTC 4 giờ lệnh ngược +0,32R/+0,51R, tổng +75,6R/+25,9R (gốc +67,8R/+14,8R); vàng lệnh ngược lỗ. s11: bộ lọc nhanh hơn (EMA20/EMA10 ngày, Supertrend 4 giờ/ngày) không hơn EMA50 ngày.

### Bổ sung v2.3.0
13. Tham số tối ưu theo mã (mặc định bật): vàng/bạc lọc EMA100 ngày; crypto khung 1 giờ Supertrend hệ số 2; crypto khung 4 giờ hệ số 2,5, SL 2 ATR, không lọc ngày; cổ phiếu và chỉ số nến ngày (Tuần → Ngày) hệ số 3,5, SL 2 ATR, không lọc tuần, chỉ MUA.

### Bổ sung v2.4.0: quản lý vốn cho tài khoản ký quỹ
14. Cỡ lệnh = vốn × % rủi ro / (1R × hợp đồng 1 lot), làm tròn xuống theo bước khối lượng. Nếu nhỏ hơn lô nhỏ nhất: rủi ro của lô nhỏ nhất ≤ `minLotX` (mặc định 2) lần mức đặt thì vào lô nhỏ nhất (báo vượt mức), quá thì bỏ lệnh.
15. Mặc định 1% vốn HIỆN CÓ mỗi lệnh (lãi kép), tối đa 12 lệnh mở trên mọi mã (robot đếm; TradingView chỉ ghi chú), dừng vào lệnh mới khi lỗ ngày 3%. Ký quỹ ước = khối lượng × hợp đồng × giá / đòn bẩy (Pepperstone SCB: vàng, chỉ số, ngoại tệ 1:200; crypto 1:10; cổ phiếu 1:20).
16. Căn cứ (kiem-thu/2026-12 s15–s18, 01/2020–11/2026, đã trừ phí qua đêm ước tính): rổ vàng 1 giờ + BTC 1 giờ + 17 cổ phiếu Mỹ, 1%/lệnh, tối đa 12 lệnh: +62%/năm, sụt vốn 24%; 1,5%: +97%/năm, sụt 33%; 2%: sụt 55%; 3%: sụt 78%. Nhồi lệnh khi đang lời và vào lại khi xu hướng tiếp diễn không tốt hơn nên không dùng.

## Logic v1.x (robot MT5 hiện tại, sẽ thay)

## 1. Chỉ báo (tính trên nến đã đóng)
| Tên | Công thức | Mặc định |
|---|---|---|
| EMA nhanh / chậm / xu hướng | EMA(close) | 21 / 50 / 200 |
| ATR | RMA (Wilder) của True Range | 14 |
| ATR trung bình | SMA(ATR, 100) | |
| RSI | Wilder (RMA) | 14 |
| DMI | +DI, −DI kiểu Wilder (RMA) | 14 |
| Khung lớn | ≤15m → H1; ≤1h → H4; ≤4h → D1; ≤1D → W1; còn lại MN1 | tự chọn |
| EMA khung lớn | EMA(close, 50) của khung lớn, lấy nến khung lớn ĐÃ ĐÓNG trước nến hiện tại | 50 |

- `htfUp` = close khung lớn (nến đã đóng) > EMA khung lớn; `htfDn` ngược lại.
- `bodyPct` = |close − open| / (high − low) × 100.
- `volOk` = 0,7 × ATRtb < ATR < 2,0 × ATRtb.
- `lowWin` / `highWin` = đáy thấp nhất / đỉnh cao nhất của 5 nến gần nhất (tính cả nến tín hiệu).
- `swingLo` / `swingHi` = đáy / đỉnh của 10 nến gần nhất.

## 2. Điều kiện tín hiệu MUA (BÁN đối xứng)
1. Nhịp hồi: `lowWin ≤ EMA21 + 0,1 ATR`.
2. Nến xác nhận: nến tăng, `close > EMA21`, `close > high[1]`, `bodyPct ≥ 50`.
3. `EMA21 > EMA50`.
4. Điểm setup ≥ 60 (mục 3).
5. Lọc DMI (bật mặc định): `+DI > −DI`.
6. Khung dưới 4 giờ (từ v1.1.0, bật mặc định): nến H4 và nến ngày ĐÃ ĐÓNG gần nhất đều có `close > EMA50` của khung đó (BÁN: đều `<`).
7. Không có lệnh đang chạy; đã qua > 3 nến kể từ tín hiệu trước; chưa chạm giới hạn lỗ ngày; trong phiên nếu bật lọc phiên (mặc định tắt).
- BÁN: `highWin ≥ EMA21 − 0,1 ATR`; nến giảm, `close < EMA21`, `close < low[1]`; `EMA21 < EMA50`; `−DI > +DI`. Nếu cùng nến có cả MUA và BÁN thì lấy MUA.
- Cổ phiếu VN: mặc định báo cả MUA và BÁN như sàn quốc tế (nhãn "BÁN"); lệnh MUA vẫn theo T+2 (chỉ TradingView).

## 2b. MUA bật đáy (từ v1.1.0)
- Williams VIX Fix: `wvf = (highest(close, 22) − low) / highest(close, 22) × 100`. Vùng hoảng loạn: `wvf ≥ SMA20(wvf) + 2 × độ lệch chuẩn 20 (tổng thể)` hoặc `wvf ≥ 0,85 × highest(wvf, 50)`.
- Điều kiện: nến trước trong vùng hoảng loạn, nến tín hiệu đã ra khỏi vùng, `close > close[1]`, và `max(vol/SMA20(vol)[1], vol[1]/SMA20(vol)[2]) ≥ 1,5` (0 = không xét). MT5 dùng tick volume.
- Chỉ xét khi không có MUA/BÁN theo xu hướng trên cùng nến; vẫn qua bộ lọc chung (một lệnh một lúc, nghỉ 3 nến, phiên, lỗ ngày, rủi ro). SL/TP như mục 4.
- Mặc định: TẮT ở cả TradingView và MT5 (từ v1.1.1, người dùng chốt: còn nghiên cứu). Nhãn TradingView ghi mẫu nến nếu có (nhấn chìm, búa + xác nhận, sao mai), chỉ để tham khảo.
- Kiểm thử 09/12/2026 (mô phỏng, phí đã trừ): VN 30 mã khung ngày +0,20R/lệnh (402 lệnh), crypto D +0,17R, crypto H4 +0,06R, vàng (PAXG) H4 +0,14R; VN âm năm 2019, 2022, 2026.

## 3. Điểm setup (0–100)
| Thành phần | Điểm |
|---|---|
| Xu hướng khung lớn cùng chiều | 25 |
| EMA xếp đủ 21 > 50 > 200 (BÁN ngược) / chỉ 21 > 50 | 20 / 10 |
| Giá cùng phía EMA200 | 10 |
| Nhịp hồi sâu chạm EMA50 / chỉ chạm EMA21 | 10 / 5 |
| Thân nến ≥ 70% / ≥ 50% | 15 / 10 |
| RSI trong vùng (MUA 45–70, BÁN 30–55) | 10 |
| `volOk` | 10 |

## 4. Vào lệnh, SL, TP
- Giá vào = close nến tín hiệu (MT5: vào lệnh thị trường ngay khi nến mới mở; SL/TP vẫn tính từ close nến tín hiệu).
- SL thô: MUA `swingLo − 0,2 ATR`, BÁN `swingHi + 0,2 ATR`. Khoảng cách `R = |close − SL thô|`, kẹp trong [0,7 ATR; 2,5 ATR].
- TP1..TP4 = giá vào ± 1R / 1,5R / 2R / 3R.
- **Cách chốt lời mặc định (từ v1.1.0): SL kéo theo ATR.** Giữ cả lệnh. Sau mỗi nến đóng kể từ nến sau nến tín hiệu: `best` = giá cao nhất (MUA) / thấp nhất (BÁN) từ lúc vào; `SL = max(SL, best − 3 × ATR)` (BÁN: `min(SL, best + 3 × ATR)`), ATR của chính nến vừa đóng; SL mới có hiệu lực từ nến sau. Chạm SL thì đóng hết. TP1..TP4 chỉ để tham khảo (vẫn ghi đã chạm). Kết quả lệnh = (giá SL − giá vào) / R.
- Cách cũ "4 TP" (chọn được): chốt 1/4 khối lượng ở mỗi TP. Chạm TP1: dời SL về giá vào. Chạm TP2: dời SL lên TP1. TP3 giữ SL ở TP1. TP4 đóng hết.
- Kiểm thử vàng nến 1 phút 01/2020–11/2026, phí 0,3 USD/oz: khung 15 phút không có lợi thế (−0,05R/lệnh 2020–23); H4 SL kéo +0,20R (2020–23) / +0,35R (2024–26); H1 có lọc H4 + ngày, SL kéo +0,10R / +0,20R. Khuyên dùng vàng ở H4.
- Trong một nến chạm cả SL và TP thì tính SL trước (thận trọng).

## 5. Quản lý vốn (người dùng chốt 09/12/2026)
- Rủi ro mỗi lệnh: 1% vốn (chỉnh được). Khối lượng = tiền rủi ro / tiền lỗ của 1 lot khi chạm SL, làm tròn xuống theo bước khối lượng.
- Lot nhỏ nhất vẫn vượt rủi ro: TradingView mặc định vẫn báo (có cảnh báo); MT5 mặc định bỏ qua lệnh đó (tiền thật).
- **Giới hạn lỗ trong ngày (giờ VN): mặc định 3% vốn, chỉnh được, 0 = tắt.** Chạm thì ngừng vào lệnh mới tới hết ngày.
- **Không giới hạn số lệnh mỗi ngày, không dừng theo số lệnh thua.**
- TradingView tính lỗ ngày theo R đã chốt × % rủi ro; MT5 tính theo số dư thực (equity so với đầu ngày).

## 6. Chỉ có ở MT5
- Tự đọc equity để tính khối lượng; nạp/rút tiền tự tính lại.
- Dừng hẳn khi equity sụt quá X% từ đỉnh (mặc định 15%, 0 = tắt).
- Bỏ qua tín hiệu khi spread > 0,15 ATR hoặc ký quỹ cần > 50% ký quỹ trống.
- SL kéo: một lệnh duy nhất không đặt TP; robot sửa SL khi có nến mới (ATR tính RMA 14 như TradingView).
- Cách 4 TP: chia lệnh thành tối đa 4 lệnh con (mỗi lệnh một TP). Nếu khối lượng ít hơn 4 bước thì chỉ mở cho các TP đầu.

# Đặc tả logic robPhan

Phiên bản: v1.0.0 (18/12/2026). Tín hiệu theo secPhan 2.1.0 (nhánh `main`, docs/LOGIC.md).

## 1. Loại mã
5 loại như secPhan, theo thứ tự đã thống nhất (cổ phiếu Việt Nam sau cùng). Tự nhận theo tên/đường dẫn/đồng tiền của mã trên sàn, chỉnh tay được ở ô Loại mã.

| Thứ tự | Loại | Ví dụ trên MT5 | Chiều tự động | Khung tham chiếu (khi bật lọc) | SL tự động |
|---|---|---|---|---|---|
| 1 | Ngoại tệ/CFD/khác | EURUSD | Hai chiều | 3 giờ | 3 ATR |
| 2 | Vàng/bạc | XAUUSD, XAGUSD | Hai chiều | 3 giờ | 3 ATR |
| 3 | Crypto | BTCUSD, ETHUSD | Hai chiều | 4 giờ | 2 ATR |
| 4 | Cổ phiếu Mỹ + Chỉ số | NAS100, US500, cổ phiếu Mỹ | Cổ phiếu chỉ MUA; chỉ số hai chiều | Ngày | 2 ATR |
| 5 | Cổ phiếu Việt Nam | mã tính bằng VND, VNINDEX, VN30 | Cổ phiếu chỉ MUA; chỉ số hai chiều | Ngày | 2 ATR |

Khung giao dịch > 1 giờ thì tham chiếu Ngày. Pepperstone MT5 không có cổ phiếu Việt Nam; loại này để khớp secPhan khi có sàn MT5 cho mã Việt Nam.

## 2. Khung và nến
- Khung giao dịch chọn ở ô (15', 30', **45' mặc định**, 1 giờ, 4 giờ, Ngày). Dưới Ngày: dựng từ nến M15 của sàn theo mốc giờ UTC (Pepperstone GMT+2/+3 theo giờ hè Mỹ), để mốc nến gần TradingView. Ngày: nến D1 của sàn.
- Chỉ xét nến đã đóng. Khi bật robot chỉ ghi nhận nến cũ, không vào lệnh theo tín hiệu cũ.
- Lưu ý: cổ phiếu Mỹ 4 giờ trên TradingView neo theo giờ mở phiên, robot neo theo UTC nên có thể lệch.

## 3. Supertrend (như Cá nhân hoá của secPhan 2.1.0)
| Điều kiện | Supertrend ATR / hệ số |
|---|---|
| Hồ sơ theo mã, khung 45': XAUUSD, ETHUSD | 14 / 2 |
| Hồ sơ theo mã, khung 45': XAGUSD | 7 / 3 |
| Mỹ + Chỉ số, khung 4 giờ | 20 / 5 |
| Crypto, khung 45' | 10 / 2,5 |
| Còn lại, hoặc tắt Cá nhân hoá | 10 / 3 (ô chỉnh tay) |

- Như secPhan: hồ sơ chỉ dùng khi không bật lọc tham chiếu và đúng chiều (cổ phiếu chỉ MUA, mã khác hai chiều).
- Hồ sơ theo mã đo trên OANDA:XAUUSD, OANDA:XAGUSD, BINANCE:ETHUSDT; giá Pepperstone khác nguồn. Tắt ô «Dùng hồ sơ theo mã» thì vàng 45' dùng 10/3, ETH 45' dùng 10/2,5 (theo loại).
- Supertrend và ATR tính như TradingView (ATR = RMA, khởi đầu SMA).

## 4. Vào lệnh
- MUA khi Supertrend đảo lên ở nến đã đóng, BÁN khi đảo xuống. Lệnh thị trường ngay sau khi nến đóng. Một mã một chiều; đảo chiều = đóng lệnh cũ (đã xác nhận đóng) rồi vào chiều mới.
- Chiều: cổ phiếu chỉ MUA (đảo xuống = thoát); chỉ số và mã khác hai chiều. Chỉnh tay được.
- Lọc tham chiếu (mặc định TẮT, như secPhan chỉ xem): bật thì chỉ vào khi Supertrend(10,3) khung tham chiếu đã đóng cùng chiều. Khung tham chiếu: khung giao dịch > 1 giờ → Ngày; Crypto 4 giờ; Mỹ + Chỉ số Ngày; còn lại 3 giờ. Bật lọc thì Cá nhân hoá tắt (Supertrend 10/3) như secPhan. Tín hiệu bị lọc gửi thông báo «vào tay».

## 5. SL và thoát
- SL bảo hiểm đặt trên sàn lúc vào: giá vào ∓ k×ATR14 khung giao dịch; tự động vàng/bạc, ngoại tệ k = 3, mã khác k = 2 (ô chỉnh tay mặc định 2,5). secPhan dùng đường Supertrend làm SL tham khảo, không phải lệnh dừng ở sàn; robot cần SL thật phòng mất kết nối.
- Thoát khi Supertrend khung giao dịch đổi chiều ở nến đóng, hoặc chạm SL.
- Chưa làm: «Thoát theo khung nhỏ» của secPhan. Ở khung 45' với vàng, BTC, ETH secPhan 2.1.0 cũng thoát theo khung xem (có hồ sơ thì không dùng khung nhỏ), nên không khác. TP của secPhan chỉ tham khảo, robot không chốt theo TP.

## 6. Vốn và rủi ro
- Tổng rủi ro 3% vốn hiện có (trần cứng) chia theo tỷ trọng các mã đang có lệnh: BTC 50, ETH 30, vàng 20, mã khác 20. Rủi ro tính từ giá vào tới SL.
- Chia lại khối lượng khi số mã có lệnh đổi (lệch > 25%). Bỏ lệnh khi spread > 0,25 ATR, tổng ký quỹ > 50% vốn, hoặc lô nhỏ nhất rủi ro quá 2 lần mức.
- Chỉ chạy tài khoản hedging. Lệnh chỉ coi là vào/đóng khi máy chủ xác nhận; đóng lỗi thử lại mỗi phút.

## 7. Thông báo và nhật ký
- Thông báo MT5 về điện thoại: vào/đóng lệnh, vốn dưới 50% vốn gốc, tụt 50% từ đỉnh, «robPhan ✓» mỗi giờ (giờ Việt Nam), tín hiệu bị lọc tham chiếu.
- Nhật ký CSV chung (Common › Files, `robPhan-nhatky-<tài khoản>.csv`): giá tín hiệu, giá gửi, giá khớp, trượt giá, spread, SL, phí, swap, lời/lỗ, lý do đóng.

## 8. Giới hạn
- Chưa kiểm thử sau phí + swap với tham số secPhan 2.1.0; chưa dịch và chưa chạy demo.
- Số đo của secPhan (TV đợt 7, 9) tính theo %, chưa trừ phí/swap, trên nguồn OANDA/Binance.

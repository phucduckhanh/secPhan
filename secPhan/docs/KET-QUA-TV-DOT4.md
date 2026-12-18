# Kết quả TV đợt 4 — so sánh các lựa chọn của secPhan 1.7.0 (17/12/2026)

Góp ý (13) ngày 16/12: «Với tất cả các sự lựa chọn, làm thống kê, so sánh hiệu quả … đưa ra khuyến nghị mặc định». Đo trên TradingView (tài khoản Basic, Untitled indicator, không Save/Publish), khung 45m, 2.500 nến, 12 mã theo 4 nhóm. VN không đo được (TV Basic chỉ có HOSE 1D, không có nến trong ngày).

Script: `nghien-cuu/tao_dot4.py` sinh 4 bản từ đúng `tradingview/secPhan.pine` 1.7.0, chỉ đổi mặc định của một lựa chọn:

- **A gốc** — mặc định 1.7.0 (thoát khi Supertrend khung xem đảo, đóng nến).
- **B 1m vào** — tích «1m cho BUY» + «1m cho SELL» (vào khi ST 1m đảo cùng chiều ST khung xem).
- **C thoát nhỏ hơn 1 bậc** — «Thoát theo khung nhỏ: Tự động» (45m → 15m, nến thứ 2 xác nhận, chỉ khi còn lời).
- **D thoát sớm** — «Khung nhỏ cùng đảo ngược lệnh: Thoát sớm (cả khi lỗ)» (≥ 2 khung 1m/5m/15m bật, nhỏ hơn khung xem, cùng ngược lệnh).

Thước đo (không vốn/phí): % lệnh dương; TB = trung bình thay đổi giá mỗi lệnh (giá thoát − giá vào)/giá vào × chiều; «thoát đúng» = 10 nến sau khi thoát giá đi tiếp ngược lệnh. Số liệu gốc: `nghien-cuu/ket-qua/dot4/{A,B,C,D}.txt`.

## Toàn bộ 2.500 nến (A, C, D)

| Nhóm (mã) | A gốc: dương · TB | C thoát nhỏ: dương · TB | D thoát sớm: dương · TB |
|---|---|---|---|
| Ngoại tệ (EURUSD, GBPUSD, USDJPY) | 38% · +0,011% | **53% · +0,023%** | 41% · +0,029% |
| Vàng/bạc (XAUUSD, XAGUSD) | 35% · **+0,171%** | **51%** · +0,088% | 36% · +0,032% |
| Crypto (BTC, ETH, SOL Binance) | 44% · +0,529% | **56% · +0,534%** | 45% · +0,451% |
| Mỹ (SPY, NVDA, AAPL, MSFT BATS) | 35% · **−0,096%** | **50%** · −0,202% | 31% · −0,180% |

Theo mã: C tăng % lệnh dương ở 12/12 mã (+8 đến +20 điểm). TB của C tốt hơn A ở EURUSD, GBPUSD, SOL, SPY; kém hơn ở XAU, XAG, BTC, ETH, NVDA, AAPL, MSFT (thoát sớm khi còn lời nên cắt bớt nhịp dài). Lần thoát theo khung nhỏ có TB dương ở mọi mã, còn các lệnh vẫn thoát theo ST thì âm hơn. D không cải thiện rõ: «thoát đúng» của lần thoát sớm 40–67%, gần may rủi.

Lưu ý: C có ít lệnh hơn A ở XAUUSD (62 so 102) và ETHUSDT (54 so 91); chưa rõ nguyên nhân, cần kiểm trước khi đổi mặc định cho hai mã này.

## B 1m vào — chỉ có số trong vùng có nến 1m

TV Basic chỉ trả khoảng 10.000 nến 1m: Ngoại tệ/Vàng từ 07–08/12, Crypto từ 10/12, Mỹ từ 10/11. Mỗi mã 4–12 lệnh. So với A cùng khoảng: Ngoại tệ 20–44% dương (A 25–43%), Vàng/bạc 25–30% (A 18–38%), Crypto 20–60% (A 25–75%), Mỹ 0–33% (A 0–50%); TB phần lớn âm. Mẫu quá nhỏ, chưa thấy cải thiện.

## Khuyến nghị mặc định (chờ người dùng chốt, chưa sửa Pine)

| Lựa chọn | Ngoại tệ | Vàng/bạc | Crypto | Mỹ + Chỉ số | Cổ phiếu VN |
|---|---|---|---|---|---|
| Thoát theo khung nhỏ (C) | **Tự động nhỏ hơn 1 bậc** (dương và TB đều tốt hơn) | Tắt (TB kém) — hoặc bật nếu ưu tiên số lệnh đúng | **Tự động** (dương +12 điểm, TB ngang) | Tắt (TB kém) — hoặc bật nếu ưu tiên số lệnh đúng | Tắt (chưa đo được) |
| Khung nhỏ cùng đảo (D) | Tắt (có thể «Chỉ cảnh báo») | Tắt | Tắt | Tắt | Tắt |
| 1m vào (B) | Tắt | Tắt | Tắt | Tắt | Tắt |

Giới hạn: một khung 45m, 2.500 nến (Ngoại tệ/Vàng từ cuối 08/2026, Crypto từ 30/09, Mỹ từ 11/2025), mỗi mã 36–102 lệnh, chưa có đoạn ngoài mẫu mới. Không phải bằng chứng tối ưu.

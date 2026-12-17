# Kết quả TV đợt 5 — 27 mô hình giá và mô hình nến (17/12/2026)

Người dùng 17/12: «cờ, cua… chỉ là ví dụ, phải nghiên cứu các mô hình phổ biến», «đo theo khung hiện tại, khung nào cũng đo», «mô hình nến là quan trọng, giữ cả», «phải kiểm tra và so sánh để lựa chọn phương án tối ưu». Kết quả này là căn cứ cho mặc định «Theo nhóm» của secPhan 1.10.0.

## Cách đo

- Đo trên TradingView (Basic, Untitled indicator, không Save/Publish), script `nghien-cuu/dot5/tradingview_dot5.pine`, đọc Pine logs. 2.500 nến mỗi mã×khung.
- **52 mã×khung:** OANDA EURUSD, GBPUSD, USDJPY (Ngoại tệ), OANDA XAUUSD, XAGUSD (Vàng/bạc), BINANCE BTC/ETH/SOLUSDT (Crypto), BATS SPY, NVDA, AAPL, MSFT (Mỹ) × 15m/45m/4h/1D; HOSE FPT, VCB, HPG, VNM 1D (VN, TV Basic chỉ có 1D). XAUUSD 1D lỗi dữ liệu nền, bỏ.
- **27 mô hình:** 11 mô hình giá (cờ, đỉnh/đáy đôi, vai-đầu-vai và ngược, tam giác tăng/giảm/cân, nêm tăng/giảm, chữ nhật), 5 harmonic (AB=CD, Gartley, Dơi, Bướm, Cua), 11 mô hình nến (nhấn chìm, harami, nến trong phá, búa/người treo cổ, búa ngược/sao băng, doji chuồn chuồn/bia mộ, đường xuyên/mây đen, nhíp, sao mai/hôm, ba lính/ba quạ, marubozu).
- **Cách chấm 1 (hướng):** sau 10 nến giá đi đúng chiều mô hình không; so với **nền** = tỉ lệ mọi nến của cùng mã×khung đi cùng chiều sau 10 nến (thị trường đang tăng thì «tăng» tự nhiên đúng nhiều hơn).
- **Cách chấm 2 (mục tiêu/huỷ):** trong 30 nến giá chạm mục tiêu sách giáo khoa trước hay chạm điểm huỷ trước; tính bằng R (1R = khoảng tới điểm huỷ); hết giờ tính theo giá đóng; nến chạm cả hai tính thua. Mô hình nến: mục tiêu và huỷ đối xứng 1R.
- **Đánh giá:** TỐT = cả hai cách vượt nền rõ (z ≥ 1,5, chênh ≥ 2 điểm; KQ TB ≥ +0,05R); khá = một trong hai; kém = cả hai thua nền rõ; ít mẫu = dưới 30.
- Lần đo 1 có lỗi: búa/người treo cổ và búa ngược đặt điểm huỷ quá sát (RR ~5,9) → sửa thành 1R đối xứng và đo lại toàn bộ (lần 2, số liệu dưới đây).

## Kết luận

1. **Mô hình nến: ngang nền ở mọi nhóm và khung**, dù mẫu rất lớn (3.000–37.000 lần/mô hình). Chênh so nền −3…+2 điểm, KQ TB quanh 0R. Ngoại lệ nhỏ: Marubozu khá ở Mỹ và VN, Harami khá ở VN, Ba lính/Ba quạ khá ở Vàng/bạc. Vẫn giữ đủ 11 mô hình nến trong secPhan (người dùng: «giữ cả»), bật xem ở «Tất cả» / «Chỉ mô hình nến».
2. **Mô hình giá có lợi thế nhỏ, phụ thuộc nhóm:** chênh +3…+10 điểm, +0,1…+0,3R ở nơi tốt; nơi khác ngang nền. Khung 1D tốt hơn khung nhỏ.
3. **Harmonic** ít mẫu; chỉ Bướm (Ngoại tệ) và Gartley (Crypto) vượt nền; AB=CD ngang/thua nền mọi nơi.

## Bộ mô hình theo nhóm (mặc định «Theo nhóm (khuyến nghị)» của 1.10.0)

Chọn mô hình có đánh giá TỐT/khá **và** KQ TB cách 2 > 0 trong nhóm:

| Nhóm | Mô hình bật | Căn cứ (chênh cách 1 / KQ TB cách 2, mẫu) |
|---|---|---|
| Ngoại tệ/CFD | Bướm | +21 điểm / +0,28R (51) TỐT |
| Vàng/bạc | Tam giác tăng, Ba lính/Ba quạ | +9đ/+0,22R (254) TỐT; +6đ/+0,18R (90) khá |
| Crypto | Đỉnh đôi, Tam giác cân, Nêm tăng, Gartley | +0,13R (352); +0,09R (1199); +0,13R (300); +12đ/+0,15R (50) |
| Mỹ + Chỉ số | Cờ, Đáy đôi, VĐV ngược, Tam giác cân, Nêm giảm, Chữ nhật, Marubozu | Tam giác cân +3đ/+0,12R (1289) TỐT; còn lại khá +0,05…+0,19R |
| CP VN | Cờ, Tam giác giảm, Tam giác cân, Harami, Marubozu | chỉ 1D, 4 mã: +0,06…+0,58R; mẫu nhỏ, tham khảo |

Ngoài nhóm hoặc muốn xem hết: chọn «Tất cả», «Chỉ mô hình giá», «Chỉ mô hình nến». Mọi mô hình vẫn được chấm trên chart đang xem (khung nào cũng đo) và hiện «% đúng · TB R» ở nhãn và dòng «Mô hình».

## Số liệu

- Bảng đầy đủ (theo nhóm, theo khung, ma trận nhóm×mô hình, khung×mô hình): [nghien-cuu/ket-qua/dot5/tong_hop.md](../nghien-cuu/ket-qua/dot5/tong_hop.md), JSON: `tong_hop.json`; dữ liệu thô `dot5.json`; tổng hợp bằng `nghien-cuu/dot5/tong_hop.py`.
- Giới hạn: 2.500 nến mỗi mã×khung (TV Basic); VN chỉ 1D và 4 mã; lợi thế mô hình giá nhỏ, là tham khảo, không phải tín hiệu vào lệnh. Không đổi BUY/SELL/SL/TP.

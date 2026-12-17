# Kết quả TV đợt 6 — đo lại mọi lựa chọn của secPhan 1.10.0 (17/12/2026)

Người dùng 12:26: «Bạn đo lại hết và cho nhận xét, khuyến nghị». Chỉ đo, chưa sửa Pine.

## Cách đo

- Một script đo duy nhất sinh từ đúng `tradingview/secPhan.pine` 1.10.0 (`nghien-cuu/tao_dot6.py`): ghi mỗi lệnh (giờ vào, % thay đổi giá theo chiều lệnh, kiểu thoát). Lựa chọn đổi bằng ô cài đặt, không sửa logic. Untitled indicator, không Save/Publish.
- Nguồn TV: OANDA (EURUSD, GBPUSD, USDJPY, XAUUSD, XAGUSD), BINANCE (BTC/ETH/SOLUSDT), BATS (SPY, NVDA, AAPL, MSFT) × 15m/45m/4h/1D; HOSE (FPT, VCB, HPG, VNM) 1D. 2.500 nến mỗi mã×khung. **383 lượt**, không lỗi.
- So mỗi lựa chọn với **A = mặc định 1.10.0** trên cùng mã×khung: số mã×khung tốt/kém hơn (tổng %), % lệnh dương, hệ số lời/lỗ (tổng % lệnh dương / tổng % lệnh âm). Không vốn/phí. 1m (B, X) chỉ so trong vùng có nến 1m (~3–4 tuần, TV Basic).
- Số liệu: `nghien-cuu/ket-qua/dot6/tom_tat.txt`, bảng đầy đủ `tong_hop.md` (sinh bởi `nghien-cuu/dot6/tong_hop.py`).

## Kết quả từng lựa chọn

| Lựa chọn (mặc định) | Thử | Kết quả | Kết luận |
|---|---|---|---|
| Thoát theo khung nhỏ: **Theo nhóm** | Theo khung xem mọi nhóm (= cách của ≤1.7.x) | Ngoại tệ kém 10/12, % dương 55%→36%. Crypto lẫn lộn: 4h kém 3/3, 1D tốt 3/3 (nhịp dài bị cắt sớm), 15m 2/3 tốt | Giữ Theo nhóm; Crypto 1D nên theo khung xem |
| | Nhỏ hơn 1 bậc mọi nhóm | Vàng kém 6/8, Mỹ kém 9/16, VN kém 3/4; nhưng **khung 15m tốt 6/6** (XAU, XAG, SPY, NVDA, AAPL, MSFT) | Giữ; ở 15m nên nhỏ hơn 1 bậc cho mọi nhóm |
| Khung nhỏ cùng đảo: **Tắt** | Thoát sớm (cả khi lỗ) | Ngoại tệ kém 10/12, Crypto kém 9/12; Vàng tốt 5/8; **VN tốt 4/4** (1D) | Giữ Tắt; VN đáng cân nhắc (mẫu 4 mã) |
| Lọc vào theo khung tham chiếu: **tắt** | Bật | Số lệnh còn ~40%; hệ số lời/lỗ tăng ở mọi nhóm (1,09→1,35; 1,46→2,29; 1,26→1,47; 1,85→2,25; 2,34→4,05) nhưng tổng % thấp hơn ở đa số mã | Giữ tắt; bật nếu muốn ít lệnh, chắc hơn |
| Hoãn thoát khi còn khoẻ: **bật** | Tắt | Gần như không đổi | Giữ |
| 1m cho BUY/SELL: **tắt** | Bật | % dương giảm ở Ngoại tệ, Vàng, Crypto | Giữ tắt |
| 1m cho thoát: **tắt** | Bật | % dương tăng mạnh (Mỹ 21%→68%, Vàng 37%→69%); tổng % tốt hơn Mỹ 7/8, Vàng 3/4; Crypto kém 5/6. Chỉ ~3–4 tuần, 8–37 lệnh/mã | Chưa đủ dài để đổi mặc định |
| Cá nhân hoá: **bật** | Tắt | Kém 3/3 hồ sơ (XAU, XAG, ETH 45m) | Giữ |
| Chiều tín hiệu cổ phiếu: **Theo sản phẩm (chỉ BUY)** | Cả hai chiều | Mỹ kém 12/16, VN kém 3/4 | Giữ |

## Mặc định 1.10.0 theo nhóm × khung (A)

- Tổng % dương ở mọi mã: Vàng/bạc (mọi khung), Mỹ 4h và 1D, VN 1D, Crypto 15m và 45m.
- Yếu: **Mỹ 15m** (0/4 mã dương, lời/lỗ 0,50), Mỹ 45m (2/4), **Crypto 4h** (1/3, lời/lỗ 0,86), Ngoại tệ 4h (1/3).

## Nhận xét, khuyến nghị

1. Mặc định hiện tại là tốt nhất trong các lựa chọn đã có; không lựa chọn nào thắng rõ A ở mọi nhóm.
2. Nên tinh chỉnh «Theo nhóm» (chờ «làm»): Crypto 1D thoát theo khung xem; khung 15m thoát nhỏ hơn 1 bậc cho mọi nhóm.
3. Chọn khung xem theo nhóm: Mỹ dùng 4h/1D (tránh 15m); Crypto tránh 4h.
4. Lọc khung tham chiếu: tăng chất lượng lệnh, giảm số lệnh: lựa chọn cho ai muốn ít lệnh.
5. 1m cho thoát và Thoát sớm cho VN: có dấu hiệu tốt nhưng mẫu nhỏ, chưa đổi.
6. So các bản: 1.8.0 = 1.9.0 = 1.10.0 về lệnh; ≤1.7.x tương đương «thoát theo khung xem»: kém hơn 1.10.0 ở Ngoại tệ, bằng ở Vàng/Mỹ/VN, lẫn lộn ở Crypto.

Giới hạn: 2.500 nến; 2–4 mã mỗi nhóm; tổng % chịu ảnh hưởng lệnh lớn (vd SOL 1D) nên dùng thêm số mã tốt/kém và hệ số lời/lỗ.

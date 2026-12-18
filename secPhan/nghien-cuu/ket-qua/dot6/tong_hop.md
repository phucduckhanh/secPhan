# Đợt 6 — tổng hợp (sinh bởi nghien-cuu/dot6/tong_hop.py)

So mỗi lựa chọn với A = mặc định 1.10.0 trên cùng mã×khung (TV, 2.500 nến). «Tốt/kém» = số mã×khung có tổng % thay đổi giá theo chiều lệnh cao/thấp hơn A. «Lời/lỗ» = tổng % lệnh dương / tổng % lệnh âm (gộp). «Trung vị chênh» = trung vị (tổng % lựa chọn − tổng % A) theo mã×khung. B, X chỉ so trong vùng có nến 1m (khoảng 3–4 tuần gần nhất).

## Theo nhóm

| Lựa chọn | Nhóm | Mã×khung | Tốt | Kém | Lệnh A→LC | % dương A→LC | Lời/lỗ A→LC | Trung vị chênh (điểm %) |
|---|---|---:|---:|---:|---|---|---|---:|
| Thoát theo khung xem (mọi nhóm) | Ngoại tệ | 12 | 2 | 10 | 761→752 | 55%→36% | 1.09→0.97 | -1.63 |
| Thoát theo khung xem (mọi nhóm) | Vàng/bạc | 8 | 0 | 0 | 512→512 | 40%→40% | 1.46→1.46 | +0.00 |
| Thoát theo khung xem (mọi nhóm) | Crypto | 12 | 6 | 5 | 702→696 | 54%→40% | 1.26→2.40 | +2.78 |
| Thoát theo khung xem (mọi nhóm) | Mỹ | 16 | 0 | 0 | 622→622 | 39%→39% | 1.85→1.85 | +0.00 |
| Thoát theo khung xem (mọi nhóm) | VN | 4 | 0 | 0 | 128→128 | 48%→48% | 2.34→2.34 | +0.00 |
| Thoát nhỏ hơn 1 bậc (mọi nhóm) | Ngoại tệ | 12 | 1 | 0 | 761→760 | 55%→55% | 1.09→1.09 | +0.00 |
| Thoát nhỏ hơn 1 bậc (mọi nhóm) | Vàng/bạc | 8 | 2 | 6 | 512→478 | 40%→57% | 1.46→1.31 | -12.10 |
| Thoát nhỏ hơn 1 bậc (mọi nhóm) | Crypto | 12 | 0 | 1 | 702→664 | 54%→55% | 1.26→1.24 | +0.00 |
| Thoát nhỏ hơn 1 bậc (mọi nhóm) | Mỹ | 16 | 7 | 9 | 622→622 | 39%→53% | 1.85→1.45 | -4.69 |
| Thoát nhỏ hơn 1 bậc (mọi nhóm) | VN | 4 | 1 | 3 | 128→128 | 48%→55% | 2.34→2.10 | -26.97 |
| Thoát sớm khi khung nhỏ cùng đảo | Ngoại tệ | 12 | 2 | 10 | 761→762 | 55%→52% | 1.09→1.06 | -0.40 |
| Thoát sớm khi khung nhỏ cùng đảo | Vàng/bạc | 8 | 5 | 3 | 512→518 | 40%→41% | 1.46→1.57 | +6.44 |
| Thoát sớm khi khung nhỏ cùng đảo | Crypto | 12 | 3 | 9 | 702→702 | 54%→51% | 1.26→1.23 | -4.10 |
| Thoát sớm khi khung nhỏ cùng đảo | Mỹ | 16 | 8 | 8 | 622→622 | 39%→38% | 1.85→1.80 | -1.25 |
| Thoát sớm khi khung nhỏ cùng đảo | VN | 4 | 4 | 0 | 128→129 | 48%→47% | 2.34→2.77 | +12.77 |
| Lọc vào theo khung tham chiếu | Ngoại tệ | 12 | 4 | 8 | 761→320 | 55%→59% | 1.09→1.35 | -0.35 |
| Lọc vào theo khung tham chiếu | Vàng/bạc | 8 | 3 | 5 | 512→196 | 40%→42% | 1.46→2.29 | -6.04 |
| Lọc vào theo khung tham chiếu | Crypto | 12 | 5 | 7 | 702→282 | 54%→53% | 1.26→1.47 | -10.07 |
| Lọc vào theo khung tham chiếu | Mỹ | 16 | 7 | 9 | 622→309 | 39%→41% | 1.85→2.25 | -1.96 |
| Lọc vào theo khung tham chiếu | VN | 4 | 2 | 2 | 128→62 | 48%→56% | 2.34→4.05 | -11.37 |
| Tắt hoãn thoát khi còn khoẻ | Ngoại tệ | 12 | 6 | 6 | 761→760 | 55%→58% | 1.09→1.09 | -0.00 |
| Tắt hoãn thoát khi còn khoẻ | Vàng/bạc | 8 | 0 | 0 | 512→512 | 40%→40% | 1.46→1.46 | +0.00 |
| Tắt hoãn thoát khi còn khoẻ | Crypto | 12 | 5 | 5 | 702→702 | 54%→56% | 1.26→1.20 | +0.00 |
| Tắt hoãn thoát khi còn khoẻ | Mỹ | 16 | 0 | 0 | 622→622 | 39%→39% | 1.85→1.85 | +0.00 |
| Tắt hoãn thoát khi còn khoẻ | VN | 4 | 0 | 0 | 128→128 | 48%→48% | 2.34→2.34 | +0.00 |
| 1m cho BUY + SELL | Ngoại tệ | 6 | 0 | 6 | 128→147 | 57%→35% | 1.46→0.93 | -0.87 |
| 1m cho BUY + SELL | Vàng/bạc | 4 | 3 | 1 | 105→110 | 37%→34% | 0.65→0.65 | +0.77 |
| 1m cho BUY + SELL | Crypto | 6 | 3 | 3 | 112→127 | 54%→36% | 1.73→1.40 | +2.26 |
| 1m cho BUY + SELL | Mỹ | 8 | 4 | 4 | 108→133 | 21%→26% | 0.17→0.23 | +0.63 |
| 1m cho thoát | Ngoại tệ | 6 | 2 | 4 | 128→130 | 57%→68% | 1.46→1.42 | -0.44 |
| 1m cho thoát | Vàng/bạc | 4 | 3 | 1 | 105→105 | 37%→69% | 0.65→0.97 | +5.19 |
| 1m cho thoát | Crypto | 6 | 1 | 5 | 112→114 | 54%→75% | 1.73→1.53 | -6.58 |
| 1m cho thoát | Mỹ | 8 | 7 | 1 | 108→108 | 21%→68% | 0.17→0.41 | +7.47 |
| Tắt Cá nhân hoá | Vàng/bạc | 2 | 0 | 2 | 170→130 | 35%→32% | 1.29→1.10 | -9.99 |
| Tắt Cá nhân hoá | Crypto | 1 | 0 | 1 | 90→52 | 51%→60% | 2.21→1.76 | -30.74 |
| Cả hai chiều (cổ phiếu) | Mỹ | 16 | 4 | 12 | 622→1237 | 39%→36% | 1.85→1.11 | -27.75 |
| Cả hai chiều (cổ phiếu) | VN | 4 | 1 | 3 | 128→253 | 48%→42% | 2.34→1.43 | -17.59 |

## Theo khung

| Lựa chọn | Khung | Mã×khung | Tốt | Kém | Lệnh A→LC | % dương A→LC | Lời/lỗ A→LC | Trung vị chênh (điểm %) |
|---|---|---:|---:|---:|---|---|---|---:|
| Thoát theo khung xem (mọi nhóm) | 15m | 12 | 2 | 4 | 590→590 | 47%→37% | 1.06→1.11 | +0.00 |
| Thoát theo khung xem (mọi nhóm) | 45m | 12 | 2 | 3 | 715→711 | 45%→39% | 1.31→1.28 | +0.00 |
| Thoát theo khung xem (mọi nhóm) | 4h | 12 | 0 | 6 | 667→662 | 46%→37% | 1.30→1.22 | -0.82 |
| Thoát theo khung xem (mọi nhóm) | 1D | 16 | 4 | 2 | 753→747 | 53%→43% | 1.75→2.68 | +0.00 |
| Thoát nhỏ hơn 1 bậc (mọi nhóm) | 15m | 12 | 6 | 0 | 590→592 | 47%→54% | 1.06→1.16 | +0.80 |
| Thoát nhỏ hơn 1 bậc (mọi nhóm) | 45m | 12 | 3 | 5 | 715→636 | 45%→53% | 1.31→1.19 | +0.00 |
| Thoát nhỏ hơn 1 bậc (mọi nhóm) | 4h | 12 | 1 | 5 | 667→669 | 46%→53% | 1.30→1.08 | +0.00 |
| Thoát nhỏ hơn 1 bậc (mọi nhóm) | 1D | 16 | 1 | 9 | 753→755 | 53%→59% | 1.75→1.57 | -5.92 |
| Thoát sớm khi khung nhỏ cùng đảo | 15m | 12 | 9 | 3 | 590→593 | 47%→46% | 1.06→1.25 | +2.99 |
| Thoát sớm khi khung nhỏ cùng đảo | 45m | 12 | 4 | 8 | 715→714 | 45%→42% | 1.31→1.19 | -3.29 |
| Thoát sớm khi khung nhỏ cùng đảo | 4h | 12 | 3 | 9 | 667→670 | 46%→44% | 1.30→1.29 | -2.52 |
| Thoát sớm khi khung nhỏ cùng đảo | 1D | 16 | 6 | 10 | 753→756 | 53%→51% | 1.75→1.75 | -1.84 |
| Lọc vào theo khung tham chiếu | 15m | 12 | 5 | 7 | 590→299 | 47%→45% | 1.06→1.13 | -0.73 |
| Lọc vào theo khung tham chiếu | 45m | 12 | 4 | 8 | 715→251 | 45%→46% | 1.31→1.47 | -0.35 |
| Lọc vào theo khung tham chiếu | 4h | 12 | 6 | 6 | 667→269 | 46%→49% | 1.30→2.25 | -0.73 |
| Lọc vào theo khung tham chiếu | 1D | 16 | 6 | 10 | 753→350 | 53%→58% | 1.75→2.15 | -20.81 |
| Tắt hoãn thoát khi còn khoẻ | 15m | 12 | 3 | 3 | 590→590 | 47%→47% | 1.06→1.05 | +0.00 |
| Tắt hoãn thoát khi còn khoẻ | 45m | 12 | 2 | 2 | 715→714 | 45%→46% | 1.31→1.32 | +0.00 |
| Tắt hoãn thoát khi còn khoẻ | 4h | 12 | 5 | 1 | 667→667 | 46%→48% | 1.30→1.31 | +0.00 |
| Tắt hoãn thoát khi còn khoẻ | 1D | 16 | 1 | 5 | 753→753 | 53%→56% | 1.75→1.72 | +0.00 |
| 1m cho BUY + SELL | 15m | 12 | 7 | 5 | 324→340 | 43%→34% | 0.75→0.89 | +0.80 |
| 1m cho BUY + SELL | 45m | 12 | 3 | 9 | 129→177 | 44%→31% | 0.71→0.52 | -0.81 |
| 1m cho thoát | 15m | 12 | 8 | 4 | 324→331 | 43%→66% | 0.75→0.92 | +2.57 |
| 1m cho thoát | 45m | 12 | 5 | 7 | 129→126 | 44%→79% | 0.71→0.91 | -0.37 |
| Tắt Cá nhân hoá | 45m | 3 | 0 | 3 | 260→182 | 41%→40% | 1.60→1.30 | -14.80 |
| Cả hai chiều (cổ phiếu) | 15m | 4 | 3 | 1 | 137→276 | 30%→37% | 0.50→0.74 | +3.82 |
| Cả hai chiều (cổ phiếu) | 45m | 4 | 1 | 3 | 160→316 | 35%→36% | 0.91→0.87 | -13.50 |
| Cả hai chiều (cổ phiếu) | 4h | 4 | 0 | 4 | 172→340 | 40%→36% | 1.62→1.07 | -37.69 |
| Cả hai chiều (cổ phiếu) | 1D | 8 | 1 | 7 | 281→558 | 50%→39% | 2.68→1.35 | -72.17 |

## A — mặc định 1.10.0 theo nhóm × khung

| Nhóm | Khung | Lệnh | % dương | Lời/lỗ | Mã có tổng % dương |
|---|---|---:|---:|---:|---:|
| Ngoại tệ | 15m | 181 | 55% | 1.31 | 2/3 |
| Ngoại tệ | 45m | 185 | 53% | 1.23 | 2/3 |
| Ngoại tệ | 4h | 199 | 51% | 1.05 | 1/3 |
| Ngoại tệ | 1D | 196 | 62% | 1.07 | 2/3 |
| Vàng/bạc | 15m | 114 | 40% | 1.25 | 2/2 |
| Vàng/bạc | 45m | 170 | 35% | 1.29 | 2/2 |
| Vàng/bạc | 4h | 108 | 48% | 1.98 | 2/2 |
| Vàng/bạc | 1D | 120 | 38% | 1.30 | 2/2 |
| Crypto | 15m | 158 | 57% | 1.56 | 3/3 |
| Crypto | 45m | 200 | 54% | 1.95 | 3/3 |
| Crypto | 4h | 188 | 46% | 0.86 | 1/3 |
| Crypto | 1D | 156 | 59% | 1.34 | 2/3 |
| Mỹ | 15m | 137 | 30% | 0.50 | 0/4 |
| Mỹ | 45m | 160 | 35% | 0.91 | 2/4 |
| Mỹ | 4h | 172 | 40% | 1.62 | 4/4 |
| Mỹ | 1D | 153 | 52% | 2.96 | 4/4 |
| VN | 1D | 128 | 48% | 2.34 | 4/4 |

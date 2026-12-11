# Hướng dẫn cài đặt và sử dụng secPhan v3.5.0

secPhan gồm hai phần dùng chung một logic (xem [LOGIC.md](LOGIC.md)):

| Phần | Chạy ở đâu | Tệp (GitHub › Releases › Assets) | Dùng để |
|---|---|---|---|
| **Chỉ báo secPhan** | TradingView: web, app máy tính Mac/Windows, app điện thoại | `secPhan-vX.Y.Z-TradingView.txt` | Xem tín hiệu, nhận cảnh báo, vào lệnh tay |
| **Robot secPhan** | MetaTrader 5 bản máy tính (Windows, hoặc Mac qua Wine/Parallels) | `secPhan-vX.Y.Z-MT5.ex5` | Tự vào và thoát lệnh, báo về điện thoại |

👉 Tải bản mới nhất: [Releases › secPhan mới nhất](https://github.com/phucduckhanh/secPhan/releases/latest)

Mục lục: [1. Cách secPhan giao dịch](#1-cách-secphan-giao-dịch) · [2. Cài chỉ báo TradingView](#2-cài-chỉ-báo-tradingview) · [3. Đọc biểu đồ và bảng](#3-đọc-biểu-đồ-và-bảng) · [4. Cảnh báo về điện thoại](#4-cảnh-báo-về-điện-thoại) · [5. Cài robot MT5](#5-cài-robot-mt5) · [6. Cài đặt robot](#6-cài-đặt-robot-tab-inputs) · [7. Vận hành hằng ngày](#7-vận-hành-hằng-ngày) · [8. Nâng cấp](#8-nâng-cấp-bản-mới) · [9. Xử lý sự cố](#9-xử-lý-sự-cố)

> secPhan là công cụ hỗ trợ phân tích, **không phải lời khuyên đầu tư**. Luôn chạy thử trên tài khoản demo trước khi dùng tiền thật.

---

## 1. Cách secPhan giao dịch

- **Khung lướt 45 phút**: khi một nến 45' đóng làm Supertrend(10) đổi chiều thì có tín hiệu MUA (chuyển tăng) hoặc BÁN (chuyển giảm).
- **Lọc quy chiếu**: chỉ vào lệnh khi Supertrend(10,3) của khung lớn (vàng 3 giờ, BTC 4 giờ) cùng chiều. **ETH không lọc** (kiểm thử cho lời cao hơn).
- **SL bảo hiểm** đặt ngay khi vào: vàng 3 ATR, crypto 2 ATR. **Thoát** khi Supertrend 45' đổi chiều ngược lại hoặc chạm SL. Giữ cả lệnh; TP1–TP3 (1R, 2R, 3R) chỉ để tham khảo.
- **Chiều lệnh**: vàng, crypto, ngoại tệ, cổ phiếu VN hai chiều; cổ phiếu Mỹ và chỉ số chỉ MUA.
- **Quản lý vốn (robot)**: tổng rủi ro 3% vốn hiện có, chia BTC 50 / ETH 30 / vàng 20 cho các mã **đang có lệnh**. Ví dụ chỉ BTC có lệnh thì BTC dùng cả 3%. BTC và vàng cùng có lệnh thì BTC 50/70 × 3% ≈ 2,14%, vàng ≈ 0,86%. Không giới hạn lỗ ngày.

| Mã | Khung lướt | Quy chiếu | Supertrend | SL | Kiểm thử 2020–11/2026 (cộng R sau phí) |
|---|---|---|---|---|---|
| Vàng XAUUSD | 45' | 3 giờ | 10 / 3 | 3 ATR | +102R, sụt lớn nhất 20R |
| BTCUSD | 45' | 4 giờ | 10 / 2 | 2 ATR | +170R (tuỳ mốc nến +111 đến +251R), sụt 42R |
| ETHUSD | 45' | không lọc | 10 / 2 | 2 ATR | +193R, sụt 67R |
| CP Mỹ, chỉ số | Ngày | không | 10 / 3,5 | 2 ATR | chỉ MUA +437R (2012–26) |
| CP Việt Nam | Ngày | không | 10 / 3 | 2 ATR | hai chiều +2.200R (2012–26) |

**R** là một đơn vị rủi ro, tức khoảng cách từ giá vào tới SL. Rủi ro 3% thì +2R là lời 6% vốn, −1R là lỗ 3%. secPhan thắng khoảng 30–40% số lệnh và kiếm lời chủ yếu từ vài lệnh chạy xa. Vì vậy chuỗi 5–10 lệnh SL liền nhau là chuyện bình thường. Kiểm thử rổ BTC + ETH + vàng với tổng rủi ro 3%: khoảng +111%/năm nhưng **có lúc sụt vốn 52%**. Nếu thấy mức sụt đó quá lớn, giảm tổng rủi ro (2% thì khoảng +78%/năm, sụt 37%).

---

## 2. Cài chỉ báo TradingView

Cách cài giống nhau trên Mac và Windows, dù dùng app TradingView hay trình duyệt. Gói Basic chỉ lưu được một script riêng, nên mỗi khi có bản mới thì dán đè lên chính script đó. Script luôn để **riêng tư**, không xuất bản.

### Cài lần đầu
1. Tải `secPhan-vX.Y.Z-TradingView.txt` từ Releases. Mở tệp, bấm **Cmd+A** (Windows: Ctrl+A), rồi **Cmd+C** (Ctrl+C).
2. Trên TradingView, mở một biểu đồ và bấm **Pine Editor** ở cạnh dưới.
3. Bấm vào vùng soạn thảo, **Cmd+A** rồi **Cmd+V** để dán đè.
4. Bấm **Save** (Cmd+S) và đặt tên `secPhan vX.Y.Z`.
5. Bấm **Add to chart**.
6. Trên biểu đồ bấm **Cmd+S** (Ctrl+S) để lưu bố cục.

### Biểu đồ nên dùng
- Chọn nguồn **PEPPERSTONE** (BTCUSD, ETHUSD, XAUUSD) để khớp sàn đặt lệnh. Exness không có dữ liệu trên TradingView.
- Khung **45 phút** (gõ `45` trên biểu đồ rồi Enter). Bảng ghi "nên mở 45'" khi khung đang xem khác khuyến nghị.
- Cổ phiếu VN và Mỹ: khung **Ngày**.

### Cài đặt chỉ báo (nhấp đúp vào tên chỉ báo trên biểu đồ)
| Nhóm | Ô | Mặc định | Khi nào đổi |
|---|---|---|---|
| 1. Khung | Chế độ | Tự động theo khung biểu đồ | Biểu đồ dưới Ngày thì lướt, từ Ngày trở lên thì nến ngày |
| | Khung lướt | Theo biểu đồ | Biểu đồ 1'/5'/15'/30'/1 giờ thì lướt đúng khung đó, khung khác thì 45'. 1' và 5' (từ v3.4) độc lập với 45': Supertrend hệ số 4, SL 2 ATR, chỉ vào lệnh cùng phía EMA200 của chính khung đó; kiểm thử sau phí lỗ, bảng ghi cảnh báo đỏ, dùng để tự kiểm chứng |
| | Khung quy chiếu | Tự động theo mã | "Không lọc" để vào mọi tín hiệu |
| 2. Tín hiệu | Tham số theo dòng mã | Bật | Tắt nếu muốn tự chỉnh hệ số và SL |
| | Chiều lệnh | Tự động | Chỉ MUA / Chỉ BÁN / Cả hai |
| 3. Chốt lãi, phí | Chốt một nửa ở TP2 | Tắt | Kiểm thử cho thấy giữ cả lệnh lời hơn |
| 4. Khối lượng | Vốn tài khoản | 0 | Nhập số vốn (vd 1000) để bảng có dòng **Cỡ lệnh** |
| | Rủi ro mỗi lệnh | 3% | Vào tay một mã thì có thể giảm xuống, vd 1–1,5% |
| 5. Hiển thị | Kiểu bảng | **Gọn** | "Đầy đủ" để xem thêm quy chiếu, ngày, vol, thống kê, cỡ lệnh |
| | Mũi tên + thông báo tín hiệu ngược quy chiếu | Bật | Tắt nếu không muốn vào tay các lệnh ngược quy chiếu |
| | Hiện bảng hướng dẫn | Tắt | Bật để xem tóm tắt 5 dòng mã, giờ giao dịch, quản lý vốn |

Trên app TradingView điện thoại cũng chỉnh được: bấm vào tên chỉ báo › biểu tượng bánh răng.

---

## 3. Đọc biểu đồ và bảng

### Ký hiệu trên biểu đồ
| Ký hiệu | Ý nghĩa |
|---|---|
| Nhãn xanh dương **▲ MUA** / hồng sẫm **▼ BÁN** | Tín hiệu vào lệnh: giá vào, giờ, trạng thái giờ giao dịch, SL, TP1–TP3, vol, cỡ lệnh |
| Cột nhãn bên phải (TP3/TP2/TP1, MUA/BÁN, SL) | Lệnh đang chạy, mũi tên chỉ đúng mức giá |
| Khung mờ "✓ +2,3R" / "✕ −1,0R" | Lệnh đã đóng và kết quả tính theo R |
| Tam giác nhỏ tím nhạt ▲/▼ sát nến | Tín hiệu ngược quy chiếu. Tài khoản chính và robot **không** vào. Ai muốn bắt thì vào tay bằng tài khoản khác. Rê chuột để xem giá vào, SL. Dấu ✕ tím nhỏ là lúc lệnh ảo đó đóng, rê chuột xem kết quả ±R |
| Nhãn tím **△ MUA / ▽ BÁN ngược quy chiếu** ở cột bên phải | Lệnh ngược quy chiếu đang theo dõi: mũi tên ngang chỉ đúng giá vào và SL, như cột khuyến nghị |
| Chấm xám nhỏ | Tín hiệu bị bỏ vì vol thấp hoặc chưa đủ ★★ (chỉ khi bật các bộ lọc đó). Rê chuột để xem lý do |
| ★★ / ★ / · | Độ mạnh: vol trên trung bình 20 nến; giá gần hoặc vượt đỉnh/đáy 50 nến |
| Đường Supertrend | Nến 45' đóng qua đường này thì thoát lệnh |

### Bảng Gọn (mặc định, vừa màn hình điện thoại)
| Dòng | Cho biết |
|---|---|
| Tiêu đề | Mã, khung lướt, chiều lệnh cho phép |
| **Hướng** | Quy chiếu ▲/▼ và chiều Supertrend 45'. Ghi "nên mở 45'" nếu khung đang xem không đúng khuyến nghị |
| **Lệnh** | Lệnh đang chạy: giá vào · SL · TP1. Không có lệnh thì ghi "Chờ tín hiệu" |
| **Giờ** | ▶ trạng thái hiện tại (nghỉ / không mạnh / **mạnh** / **mạnh nhất**) và giờ giao dịch của mã theo giờ Việt Nam. Chỉ để ghi chú, không lọc lệnh |
| **Tổng** | Tổng R sau phí, % thắng, số lệnh trên dữ liệu đang tải |

### Bảng Đầy đủ
Gồm: Khuyên dùng (✓ khi đúng khung), Quy chiếu, Khung lướt, Ngày (tham khảo), Giờ giao dịch, Vol, Lệnh, SL · TP, Thoát khi, Thống kê, Tổng, MUA · BÁN, Cỡ lệnh, Ngược quy chiếu (ảo), Tham số, Cảnh báo.

### Giờ giao dịch (giờ Việt Nam)
| Mã | Mở cửa | Mạnh | Mạnh nhất |
|---|---|---|---|
| Vàng, ngoại tệ | 24/5 (nghỉ ~04:00–05:00 và cuối tuần) | 14:00–02:00 | 19:00–23:00 (tin Mỹ 19:30/20:30) |
| Crypto | 24/7 | 14:00–02:00 | 19:00–23:00 |
| CP Mỹ | 21:30–04:00 (giờ hè Mỹ 20:30–03:00) | 30 phút kế | 30 phút đầu và cuối phiên |
| CP Việt Nam | 9:00–11:30, 13:00–14:45 (HNX/UPCOM 15:00) | 9:15–9:45, 14:15–14:30 | 9:00–9:15, 14:30–15:00 |

Trước tin lớn của Mỹ (Fed, CPI, việc làm) nên cân nhắc trước khi vào lệnh tay.

---

## 4. Cảnh báo về điện thoại

### Cảnh báo TradingView
Cảnh báo nằm trên máy chủ TradingView theo tài khoản. Tạo ở một máy thì mọi thiết bị đăng nhập cùng tài khoản đều nhận, kể cả khi máy tính tắt.
1. Mở biểu đồ mã cần theo dõi ở khung 45', có sẵn chỉ báo secPhan.
2. Bấm biểu tượng đồng hồ báo thức › **Create alert**.
3. Condition: chọn **secPhan vX.Y.Z** › **Any alert() function call**.
4. Bật **Notify in app**. Đặt Expiration xa nhất có thể. Bấm **Create**. Làm lại cho từng mã.

Các thông báo nhận được:
- `secPhan: MUA ★★ MẠNH BTCUSD 92345 | SL … | TP1 … | giờ mạnh nhất`
- `secPhan: đóng lệnh BTCUSD +2.31R (Supertrend đổi chiều)`
- `secPhan [ngược quy chiếu, vào tay]: BÁN XAUUSD 2650.1 · SL 2662.4`

Sau mỗi lần cập nhật secPhan, cảnh báo cũ vẫn chạy theo mã của bản cũ. Hãy xoá và tạo lại. Gói Basic giới hạn số cảnh báo cùng lúc.

### Thông báo robot MT5
1. Cài app **MetaTrader 5** trên điện thoại. Vào Cài đặt › Tin nhắn (Messages) và chép **MetaQuotes ID**.
2. Trên máy chạy robot: **Tools › Options › Notifications**, tích Enable Push Notifications, dán ID (nhiều máy thì ngăn bằng dấu phẩy), bấm **Test**.

Robot gửi:
- Vào/đóng lệnh: `secPhan BTCUSD: MUA 0.05 lot 92345 · SL 90100 · rủi ro 3.0%`
- Mỗi giờ: `secPhan ✓ 14:00 · vốn 51230 · 2 mã có lệnh (BTCUSD MUA, XAUUSD BÁN)`. Không nhận được tin này nghĩa là máy hoặc MT5 đã dừng.
- Báo động: `secPhan ⚠ vốn … dưới 50% vốn gốc …` hoặc `… tụt 50% từ đỉnh …`. Robot vẫn chạy tiếp, bạn tự quyết định có dừng hay không.
- Tín hiệu ngược quy chiếu (robot không vào): `secPhan [ngược quy chiếu, vào tay]: MUA ETHUSD …`

Thông báo robot chỉ gửi được khi máy chạy robot đang bật.

---

## 5. Cài robot MT5

Dùng **MT5 tải từ trang của sàn** (Pepperstone: trang khách hàng › Tải về MT5). Bản MT5 của MetaQuotes không đăng nhập được demo Pepperstone. MT5 trên điện thoại, iPad và bản App Store **không chạy được robot**, chỉ dùng để xem và đóng lệnh.

Robot chỉ chạy khi MT5 mở và máy có mạng. Muốn chạy liên tục thì dùng một máy Windows luôn bật hoặc VPS.

### Bước 1: Cài MT5 và đăng nhập
**Windows** (khuyên dùng cho máy chạy lâu dài)
1. Chạy tệp cài MT5 của sàn.
2. Mở MT5 › **File › Login to Trade Account**: nhập số tài khoản, mật khẩu giao dịch, chọn máy chủ (Pepperstone-Demo hoặc Pepperstone-Live).
3. Góc dưới phải hiện tốc độ (vd 45 ms) là đã kết nối.

**Mac**
- Ổn định nhất: chạy Windows 11 trong Parallels rồi làm như trên.
- Cách khác: bản MT5 cho Mac của sàn (có kèm Wine). Không dùng bản App Store. Cần macOS 10.15.7 trở lên, chip Intel hay Apple đều được.

### Bước 2: Chép robot vào MT5
1. Tải `secPhan-vX.Y.Z-MT5.ex5` từ Releases.
2. MT5 › **File › Open Data Folder** › mở **MQL5 › Experts** › chép tệp vào. Trên Mac, dùng đúng lệnh này để MT5 tự mở thư mục nằm sâu trong `~/Library/Application Support/`.
3. Cửa sổ **Navigator** (Ctrl+N): chuột phải **Expert Advisors › Refresh**. Thấy secPhan là xong.

### Bước 3: Bật robot
1. **Tools › Options › Expert Advisors**: tích **Allow algorithmic trading**.
2. Mở biểu đồ từng mã: **BTCUSD, ETHUSD, XAUUSD** (Market Watch › chuột phải mã › Chart Window). **Khung biểu đồ nào cũng được**: robot mặc định tự lướt 45' cho vàng, crypto, ngoại tệ (dựng nến 45' từ M15 của sàn) và nến ngày cho cổ phiếu, chỉ số.
3. Kéo **secPhan** từ Navigator thả vào biểu đồ. Tab **Common**: tích Allow Algo Trading. Tab **Inputs**: để nguyên mặc định, không cần chỉnh gì (mục 6).
4. Bấm OK, bật nút **Algo Trading** trên thanh công cụ (chuyển xanh). Góc phải trên biểu đồ có mũ xanh là robot đang chạy.
5. Góc trái trên biểu đồ hiện trạng thái: khung, quy chiếu, rủi ro của mã đó, lệnh đang mở, tin gần nhất.

**Chọn mã (ưu tiên lướt trong phiên, kiểm thử s67–s68 tới 11/2026):** BTCUSD, ETHUSD, XAUUSD là bộ chính. ADAUSD đạt tiêu chí (lời 2 năm, 6 tháng gần nhất và cả kỳ) nhưng yếu dần: chỉ thêm khi muốn, nó dùng tỷ trọng "mã khác" 20. Không chạy altcoin khác (SOL, AVAX, XRP, DOGE, BNB, LTC, BCH, DOT, UNI, TRX, LINK, XLM đều âm hoặc âm gần đây). Thêm mã làm tổng rủi ro 3% chia nhỏ hơn cho mỗi mã.

Mọi biểu đồ phải dùng **cùng Mã nhận diện** (mặc định 289002) để robot chia vốn chung. Chỉ chạy robot trên **một máy** cùng lúc, tránh vào lệnh trùng.

---

## 6. Cài đặt robot (tab Inputs)

| Nhóm | Ô | Mặc định | Ý nghĩa |
|---|---|---|---|
| 1. Khung | Chế độ | Tự động theo mã | Vàng, crypto, ngoại tệ lướt trong phiên; cổ phiếu, chỉ số nến ngày. "Theo khung biểu đồ" nếu muốn khung biểu đồ quyết định |
| | Khung lướt | 45 phút | Khung biểu đồ nào cũng được |
| | Khung quy chiếu | Tự động | Crypto 4 giờ, ETH không lọc, mã khác 3 giờ |
| | Giờ máy chủ | Tự nhận | Để dựng nến 45' theo mốc giờ UTC như kiểm thử. Pepperstone tự nhận GMT+2/+3 |
| 2. Tín hiệu | Tham số theo dòng mã | Bật | Như TradingView |
| | Chiều lệnh | Tự động | Cổ phiếu, chỉ số chỉ MUA |
| 3. Quản lý vốn | Tổng rủi ro của rổ | 3% | % vốn hiện có, chia cho các mã đang có lệnh |
| | Tỷ trọng BTC / ETH / vàng / mã khác | 50 / 30 / 20 / 20 | Đổi để chia khác đi |
| | Chia lại khối lượng | Bật | Khi số mã có lệnh đổi, robot đóng bớt hoặc thêm lệnh cùng SL để mỗi mã đúng phần |
| | Chỉ chia lại khi lệch quá | 25% | Tránh sửa lệnh liên tục |
| | Lô nhỏ nhất rủi ro quá … lần | 2 | Vốn nhỏ mà lô nhỏ nhất vẫn quá rủi ro thì bỏ lệnh |
| | Tổng ký quỹ tối đa | 50% | Không vào thêm khi ký quỹ đã dùng quá mức này |
| | Spread tối đa | 0,25 ATR | Bỏ lệnh khi spread quá lớn |
| 4. Thông báo | Gửi thông báo | Bật | Về app MT5 điện thoại |
| | Vốn gốc để báo động | 0 | 0 = vốn lúc bật robot lần đầu |
| | Báo khi vốn dưới | 50% vốn gốc | Robot vẫn chạy |
| | Báo khi vốn tụt từ đỉnh | 50% | Robot vẫn chạy |
| | Báo "vẫn đang chạy" mỗi giờ | Bật | Một tin mỗi giờ cho cả tài khoản |
| | Báo tín hiệu ngược quy chiếu | Bật | Để vào tay bằng tài khoản khác |
| 5. Khác | Mã nhận diện | 289002 | Giống nhau trên mọi biểu đồ |
| | Cho phép đặt lệnh | Bật | Tắt để robot chỉ báo tín hiệu |
| | Ghi nhật ký lệnh | Bật | Tệp `secPhan-nhatky-<số tài khoản>.csv` trong thư mục Common › Files của MT5 (File › Open Data Folder, lùi ra thư mục Terminal › Common › Files). Mở bằng Excel để xem giá khớp, trượt giá, phí, swap từng lệnh |

Robot chỉ chạy trên tài khoản **hedging** (tài khoản MT5 Pepperstone mặc định là hedging). Tài khoản netting thì tab Experts báo lỗi và robot không khởi động.

Đổi cài đặt khi robot đang chạy: chuột phải biểu đồ › Expert list › secPhan › Properties › Inputs. Nhớ sửa giống nhau trên mọi biểu đồ.

---

## 7. Vận hành hằng ngày

### Robot
- Máy Windows phải bật, có mạng, MT5 mở. Tắt chế độ ngủ: Settings › System › Power › Sleep = Never.
- Mỗi giờ có tin "secPhan ✓". Mất tin là máy hoặc MT5 có vấn đề.
- Mỗi sáng xem tab **Experts** và **Journal** (Toolbox, Ctrl+T) xem có lỗi không.
- Tạm dừng: tắt nút Algo Trading. Lệnh đang mở vẫn giữ SL trên sàn.

### Tự chốt lệnh của robot
Bạn có thể tự đóng lệnh của robot bất kỳ lúc nào. Robot thấy lệnh đã mất thì không vào lại ngay mà chờ tín hiệu mới.
- **Trên điện thoại**: cài app MetaTrader 5 › Cài đặt › Tài khoản mới › tìm "Pepperstone" › chọn máy chủ, nhập số tài khoản và mật khẩu. Lệnh nằm trên máy chủ sàn nên máy tính và điện thoại thấy cùng một lệnh. Vào tab **Giao dịch**, giữ ngón tay lên lệnh › **Đóng**.
- **Trên máy tính**: tab Trade › bấm X ở dòng lệnh.
- **TradingView không thấy lệnh robot**: Pepperstone giao dịch trên TradingView bằng tài khoản loại TradingView riêng, không phải tài khoản MT5 của robot. Hãy hỏi lại Pepperstone khi mở tài khoản thật.

### Vào lệnh tay theo TradingView
1. Nhận cảnh báo, mở biểu đồ mã đó ở khung 45'.
2. Xem bảng: dòng **Lệnh** (chiều, giá vào, SL). Ở bảng Đầy đủ có thêm dòng **Cỡ lệnh**.
3. Đặt lệnh thị trường cùng chiều, Stop Loss đúng giá SL, để trống Take Profit.
4. Không vào nếu giá đã chạy quá khoảng 1/3 khoảng cách tới SL.
5. Thoát khi có cảnh báo "đóng lệnh", hoặc khi nến 45' đóng qua đường Supertrend.

**Không** vừa để robot chạy vừa vào lệnh tay cùng mã trên cùng tài khoản. Nên tách hai tài khoản: robot chạy trên MT5, tài khoản tay dùng trên TradingView (kể cả cho các mũi tên ngược quy chiếu).

### Tra cứu lệnh và lãi lỗ
| Nơi xem | Cách xem | Cho biết |
|---|---|---|
| MT5 tab Trade | Toolbox (Ctrl+T) | Lệnh đang mở, Balance, Equity, Margin |
| MT5 tab History | Chuột phải › Positions, chọn khoảng thời gian | Lệnh đã đóng, lãi lỗ kỳ đó |
| MT5 báo cáo | History › chuột phải › Report | Lời ròng, Profit Factor, sụt vốn, % thắng |
| App MT5 điện thoại | Tab Giao dịch / Lịch sử | Như trên |
| Bảng secPhan TradingView | Dòng Tổng | Kết quả lý thuyết theo R, không phải lãi lỗ thật |

Lệnh robot có comment `secPhan 3.5.0` (lệnh thêm khi chia lại vốn có thêm dấu `+`). Nhật ký từng lệnh: xem dòng "Ghi nhật ký lệnh" ở mục 6.

### Lưu ý về nến 45' trên TradingView và MT5
Robot dựng nến 45' từ nến 15 phút theo mốc giờ UTC, giống dữ liệu kiểm thử. Nến 45' của PEPPERSTONE trên TradingView đôi khi đổi mốc sau các khoảng mất dữ liệu, nên một vài tín hiệu có thể lệch giờ so với robot, dù giá gần như trùng. BTC nhạy với mốc nến hơn ETH và vàng.

---

## 8. Nâng cấp bản mới

Mỗi bản mới có cùng số phiên bản cho TradingView và robot, xem thay đổi ở [LICH-SU.md](LICH-SU.md).

**TradingView**
1. Mở Pine Editor › script secPhan › dán đè mã mới › Save. Đổi tên script cho khớp số bản: bấm tên script › Rename.
2. Bản trên biểu đồ **không tự cập nhật**: rê chuột vào tên chỉ báo trên biểu đồ › thùng rác để gỡ, rồi thêm lại từ Indicators › My scripts (hoặc Favorites).
3. Cmd+S (Ctrl+S) để lưu bố cục. Xoá cảnh báo cũ và tạo lại.

**Robot MT5**
1. Tạm tắt Algo Trading.
2. Chép tệp `.ex5` mới vào MQL5 › Experts (giữ tệp cũ ở chỗ khác để quay lại khi cần) › Navigator › Refresh.
3. Trên từng biểu đồ: Expert list › Remove robot cũ, kéo bản mới vào. **Từ 2.x lên 3.2.0 thì dùng cài đặt mặc định**, vì các ô đã đổi nhiều.
4. Bật lại Algo Trading. Tab Experts phải có dòng khởi động `secPhan v3.5.0 …`.
5. Giữ nguyên Mã nhận diện thì robot nhận lại các lệnh đang mở.

**Thử trước khi dùng thật**: View › Strategy Tester (Ctrl+R), chọn robot secPhan, mã, 6–12 tháng, "Every tick based on real ticks", Start. Tester chạy từng mã riêng nên phần chia vốn giữa các mã không thể hiện. Trong Tester, "Giờ máy chủ = Tự nhận" coi dữ liệu theo giờ Pepperstone (GMT+2/+3); sàn khác chọn "Cố định". Sau đó chạy demo 1–2 tuần.

---

## 9. Xử lý sự cố

| Sự cố | Cách xử lý |
|---|---|
| Không vào được trang Pepperstone, TradingView nối Pepperstone lỗi | Mạng Việt Nam có thể chặn: bật app 1.1.1.1 (Cloudflare WARP) hoặc phát 4G từ điện thoại |
| MT5 báo Invalid account | Dùng MT5 của Pepperstone, chọn đúng máy chủ Demo/Live, dùng mật khẩu giao dịch MT5 |
| MT5 báo No connection | Kiểm tra mạng, bật WARP, bấm ô kết nối › Rescan servers |
| Robot không vào lệnh | Nút Algo Trading phải xanh, mũ trên biểu đồ phải xanh. Xem tab Experts: robot ghi lý do (spread, lô quá rủi ro, thiếu ký quỹ). Tín hiệu ngược quy chiếu thì robot chỉ báo, không vào |
| Robot vừa bật chưa có lệnh | Robot không vào theo tín hiệu cũ, chờ tín hiệu mới đầu tiên |
| Không có tin "secPhan ✓" mỗi giờ | Máy ngủ, mất mạng hoặc MT5 đóng; kiểm tra MetaQuotes ID |
| Robot không hiện trong Navigator | Chép đúng vào MQL5 › Experts của MT5 đang mở (File › Open Data Folder), rồi Refresh |
| TradingView báo "exceeded plan's time limit" | Giảm "Số lệnh cũ giữ lại" hoặc tắt "Hiện các lệnh đã qua" |
| Biểu đồ vẫn là bản cũ | Gỡ chỉ báo, thêm lại từ My scripts, lưu bố cục |
| Thang giá bị co, nến dẹt | Nhấp đúp vào thang giá |
| CP Việt Nam không mở được khung phút | Gói Basic khoá khung phút sàn VN; dùng khung Ngày |

Không lưu mật khẩu hay số tài khoản trong kho GitHub này.

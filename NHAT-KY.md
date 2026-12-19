# Nhật ký chung secPhan · forPhan · robPhan

**Đây là file ghi chú DUY NHẤT của cả kho** (từ 18/12/2026 gộp nhật ký của secPhan, forPhan và robPhan). Mọi ghi chú, yêu cầu, quyết định, việc chờ và kế hoạch của cả 3 sản phẩm đều ghi vào đây. Không tạo file ghi chú, tiếp nối hay kế hoạch riêng, kể cả trong thư mục của từng sản phẩm. Giờ ghi theo giờ Việt Nam.

Đọc theo thứ tự:
- **[Quy ước chung](#quy-uoc-chung):** cấu trúc kho, đánh số phiên bản, cách ghi «Học từ».
- **[Trạng thái 3 sản phẩm](#trang-thai-3-san-pham):** bản hiện hành, việc chờ của từng sản phẩm.
- **[Phần 0](#phan-0):** nhật ký trao đổi chung, mới nhất ở trên. Mỗi mục mở đầu bằng nhãn **[chung]**, **[secPhan]**, **[forPhan]** hoặc **[robPhan]** (các mục trước 18/12/2026 11:03 không có nhãn đều là secPhan, trừ khi ghi rõ).
- **[forPhan](#forphan):** bàn giao, phương án triển khai, bảng việc.
- **[robPhan](#robphan):** ghi chép bản nháp cũ và việc chờ từ robot cũ (đầu vào cho robPhan mới).
- **[Lịch sử secPhan](#phan-a-trang-thai):** Phần A (trạng thái, «Đã ưng»), Phần B (kế hoạch nghiên cứu TV), Phần 1 (đã thống nhất), Phần 2 (bảng ghi chú 1–101), Phần 4–6, Phụ lục. Giữ nguyên làm lịch sử.

<a id="quy-uoc-chung"></a>

## Quy ước chung (18/12/2026)

### Cấu trúc kho (một nhánh `main`, người dùng chọn 18/12/2026)

| Thư mục | Nội dung |
|---|---|
| `NHAT-KY.md` | Nhật ký chung duy nhất (file này). |
| `secPhan/` | Chỉ báo TradingView secPhan: `tradingview/`, `docs/`, `cau-hinh/`, `kiem-thu/`, `scripts/`, `nghien-cuu/` (các đợt đo TV 3–9). |
| `forPhan/` | Chỉ báo TradingView forPhan: `tradingview/forPhan.pine`, `docs/` (LOGIC, LICH-SU), `nghien-cuu/` (forphan_*), `scripts/`, `kiem-thu/`. |
| `robPhan/` | Robot MT5 robPhan mới, xây hoàn toàn mới. |
| `du-lieu/` | Dữ liệu dùng chung cho cả 3 sản phẩm (`du-lieu/vn/`: nến ngày, nến 1 phút, phái sinh, nước ngoài của cổ phiếu VN; `du-lieu/binance/`: OHLC thô BTCUSDT/ETHUSDT 15m → 45m). |

- Ba sản phẩm phát triển **độc lập**: sửa sản phẩm này không tự đổi sản phẩm kia. Muốn dùng lại một ý tưởng hay một đoạn mã thì chép có chủ đích và ghi «Học từ».
- Mỗi sản phẩm có tài liệu riêng trong thư mục của mình (LOGIC, LICH-SU, hướng dẫn, ghi chú phát hành), nhưng ghi chú trao đổi chỉ ở file này.
- Bản cũ không xoá: các tag và Release cũ giữ nguyên. Toàn bộ kho ngay trước lần dọn này là commit `c9cc9ed` (gồm `backups/`, các thư mục `luu-tru/`, robot MT5 cũ, tài liệu 1.x). Claude không đẩy được tag; nếu muốn có tag `luu-tru-v4` cho commit đó, người dùng chạy: `git fetch https://github.com/phucduckhanh/secPhan.git c9cc9ed84aeb61f61fe0bd36deaf921c486d4ff7 && git push https://github.com/phucduckhanh/secPhan.git c9cc9ed84aeb61f61fe0bd36deaf921c486d4ff7:refs/tags/luu-tru-v4`.

### Đánh số phiên bản

- Mỗi sản phẩm tự đánh số A.B.C (sửa nhỏ C, thêm chức năng B, đổi nền A) và có Release riêng.
- Tag: **secPhan** giữ `vX.Y.Z` như từ 2.0.0 (bản 1.x giữ `secPhan-1.x`); **forPhan** dùng `forPhan-vX.Y.Z`; **robPhan** dùng `robPhan-vX.Y.Z`. robPhan mới bắt đầu từ 1.0.0, vì bản nháp 1.0.0 cũ chưa từng có tag hay Release.
- Workflow của từng sản phẩm chỉ chạy khi thư mục của sản phẩm đó đổi.

### Ghi «Học từ» ở mỗi bản

- Mỗi bản mới, trong mục của bản đó ở `LICH-SU.md` của sản phẩm và trong ghi chú phát hành, có dòng:
  `Học từ: <sản phẩm> vX.Y.Z — <điều đã học>; <sản phẩm> vX.Y.Z — …` hoặc `Học từ: không`.
- Ví dụ: `Học từ: secPhan v2.1.0 — Supertrend theo loại × khung (đợt 9); forPhan v1.0.0 — cổng phát hành 4 biên nhận`.
- Khi ghi vào Phần 0 một mục phát hành, ghi luôn dòng «Học từ» đó.

<a id="trang-thai-3-san-pham"></a>

## Trạng thái 3 sản phẩm (18/12/2026)

- **secPhan:** bản hiện hành **v2.1.2** [hiển thị]. Riêng cho Exness Terminal: **secPhan mini 1.0.0** (Indie, chỉ lệnh hiện tại Mua/Bán/SL/TP + Supertrend, [secPhan/exness/](secPhan/exness/README.md)), đã chạy trên Terminal 15m/1h; 45m Terminal không hỗ trợ. Bản Pine (Release `v2.1.2`, kèm PDF): ô Xu hướng co theo cỡ chữ, ADX14 bối cảnh, đợt 10 giữ thoát theo khung xem cho 2 ô theo loại. Script TV đã lưu «secPhan 2.1.2» (bản 232). Chi tiết và danh sách «Đã ưng» ở [Phần A](#phan-a-trang-thai). Việc chờ: đo lại cuốn chiếu 2 ô theo loại khi có thêm vài tuần dữ liệu mới.
- **forPhan:** v1.0.0 đang kiểm chứng trên [main](forPhan/README.md). Đã kiểm biên dịch và hai tập Binance. Chờ so sánh và walk-forward bằng tín hiệu Pine.
- **robPhan:** **xây mới hoàn toàn** (người dùng 18/12/2026 11:03): mục tiêu hiệu quả tối ưu, lợi nhuận cao nhất. 12:25: đã chốt đủ thiết kế (trần sụt vốn 30%, danh mục 5 mã + 3 chỉ số, vốn là ô nhập), kế hoạch ghi ở mục robPhan, chờ «làm»; đang tạm dừng để ưu tiên secPhan. Bản nháp 1.0.0 sáng 18/12 (PR #53, #54, nhánh đã xoá) chỉ còn làm tham khảo. Chi tiết ở [mục robPhan](#robphan).

<a id="phan-0"></a>

## Phần 0. Nhật ký trao đổi chung (mới nhất ở trên)

### 19/12/2026 09:20 — [secPhan] secPhan mini: SL/TP chạy theo nến đang chạy, khung thẳng tâm, gập mũi tên
- Người dùng: SL/TP cập nhật liên tục theo nến mới nhất. Nay SL = ST nến đang chạy (nếu cùng chiều lệnh, không thì ST nến đã đóng); TP tính lại với dữ liệu nến đang chạy, chỉ hiện mức thuận hơn. Chỉ đổi hình vẽ; tín hiệu Mua/Bán và trạng thái lệnh vẫn chốt ở nến đã đóng (kiem_tra.py vẫn khớp tham chiếu).
- LabelAbs của Exness không có horizontal_anchor/vertical_anchor, khung không callout neo góc trên-trái (khung nằm dưới dòng kẻ). Thử dời lên 0.3 ATR cho thẳng tâm nhưng lệch khi zoom, người dùng chọn: khung nằm trên dòng kẻ, callout BOTTOM_LEFT, mũi tên góc dưới bám đúng giá.
- SL/TP cách giá vào lệnh dưới 0.75 ATR thì gập mũi tên (đoạn ngang ngắn → chéo → ngang dưới khung) để không che khung Mua/Bán; đường Mua/Bán luôn thẳng.

### 19/12/2026 09:10 — [secPhan] secPhan mini: nhãn và màu theo góp ý
- Nhãn BUY/SELL, SL, TP cách nến hiện tại 2 nến, có giá và % (SL/TP), mũi tên «◀» chỉ giữa khung (LabelAbs không callout tự neo giữa cạnh trái; LabelAbs không có tham số horizontal_anchor, line_segment_style không có trên Exness).
- Supertrend đậm (2), đổi màu xanh lơ #00e5ff / hồng nhạt #ff80ab vì màu cũ trùng nến và BB; đường dẫn tới nhãn nét liền mờ 60%, chạy tiếp dưới khung chữ (thêm 10 nến). Đường Mua/Bán xuất phát từ nến có tín hiệu; đường SL/TP xuất phát từ nến cuối, vẽ lại mỗi nến mới (SL theo ST, TP chỉ dời thuận). Đã kiểm trên Exness BTC 1h. PR 66 vẫn chờ người dùng duyệt.

### 19/12/2026 08:46–09:00 — [secPhan] secPhan mini chạy trên Exness Terminal

- Người dùng dán thử, báo lỗi `callout_position.LEFT` và «khung thời gian không được hỗ trợ», rồi cho Claude vào Chrome. Đã sửa trực tiếp trên Terminal: cỡ marker tối đa 7; khung 45m không được hỗ trợ cho chỉ báo tự viết (15m, 1h chạy được); `info.price_precision` là hệ số giá (100 = 2 số lẻ).
- Người dùng chỉnh: «không cần lịch sử, chỉ cần mua bán sl tp»; «mũi tên mua bán nhỏ gọn»; «màu nên khác mặc định của biểu đồ»; «đây là bản secPhan mini»; «nhớ có đường ST»; «giá viết gọn như mặc định của exness». Đã làm: tên **secPhan mini 1.0.0**, chỉ vẽ lệnh hiện tại (▲/▼ giá, SL vàng, TP xanh ngọc), giá kiểu 47,053.09. 09:00 người dùng: TP màu tím, SL màu sàn (vàng Exness), Supertrend giữ màu secPhan cũ (#26a69a/#ef5350) → đã đổi. PR 66 người dùng chọn chờ thử trên Terminal rồi mới gộp.

### 19/12/2026 08:35 — [secPhan] secPhan Exness 1.0.0 cho Exness Terminal (Indie)

- Người dùng 08:34: «Nghiên cứu repo và viết secPhan cho https://my.exness.com/webtrading/»; 08:36: «Duy nhất cần Mua, bán, sl và tp, còn lại bỏ hết cho gọn». Đây là yêu cầu làm trực tiếp, thay cho chốt cũ «secPhan chỉ chạy TradingView» ở riêng phần chỉ báo cho Exness Terminal; bản Pine TradingView giữ nguyên.
- Exness Terminal (web) chạy chỉ báo tự viết bằng **Indie** (nền Python, của charting.com/TakeProfit), thẻ Indicators → Create new script; chỉ web, máy chủ Exness Platform/MT5, có demo ([hướng dẫn Exness](https://get.exness.help/hc/en-us/articles/27261267831068-Custom-indicators-in-Exness-Terminal)). Không dán được Pine.
- Đã viết `secPhan/exness/secPhan-exness.indie5` (đánh số riêng «secPhan Exness 1.0.0», không tag, không đổi số bản Pine 2.1.2): BUY/SELL khi Supertrend 10/3 đổi chiều ở nến đã đóng; SL = Supertrend; TP hội tụ 2 họ công cụ, chỉ dời thuận (như 2.1.2 khi tắt 1m/lọc/thoát khung nhỏ); xử lý nến vừa đóng rồi vẽ lùi 1 nến nên không vẽ lại; nhãn giá lệnh hiện tại bên phải. Bỏ bảng, ★, 1m, Xu hướng, Cá nhân hoá, EMA, vùng, mô hình, alert.
- Kiểm: `secPhan/exness/kiem_tra.py` chạy chính tệp .indie5 trong Python (mô phỏng thư viện indie) và so từng nến với bản tham chiếu theo thứ tự Pine trên BTCUSDT/ETHUSDT 45m: 0 lệch BUY/SELL/SL/TP. CI secPhan chạy thêm bước này. **Chưa biên dịch trên Exness Terminal** (môi trường Claude không vào được Terminal/charting.com): người dùng dán thử, báo lỗi nếu có.
- Việc chờ: người dùng dán vào Terminal, xác nhận biên dịch và hiển thị; cân nhắc tự chọn Supertrend theo loại (Crypto 45m 10/2,5, chỉ số Mỹ 4h 20/5) sau khi đo trên giá Exness.
- Học từ: secPhan v2.1.2 — lõi BUY/SELL/SL/TP.

### 18/12/2026 — [forPhan] lưu log đã xác minh

- Bổ sung tùy chọn `--archive-dir` cho công cụ báo cáo holdout. Log được xác minh trước khi lưu theo SHA-256, không ghi đè tệp khác nội dung. Có kiểm thử tệp trùng, hỏng và thay đổi trong lúc xác minh.
- Không thay tiêu chí, nguồn Pine hay trạng thái phát hành. Dữ liệu thô vẫn lưu cục bộ theo quy định nguồn.

### 18/12/2026 — [forPhan] kiểm tra holdout sau mốc đăng ký

- Thu mới 7 cặp Pine Logs TradingView, xác minh nguồn, OHLC và đầu vào mặc định. Sau mốc 19:49 giờ Việt Nam, BTCUSDT và ETHUSDT 45m mỗi mã có 2 nến, XAUUSD 45m có 3 nến. AAPL và NVDA 4h/1D chưa có nến đóng hợp lệ sau mốc.
- Cả 7 cặp chưa đủ điều kiện xét duyệt. Chưa có 30 lệnh đóng mỗi bên hay 3 cửa sổ OOS hợp lệ. Không thay mặc định Cân bằng, không mở release.
- [Báo cáo chung](nghien-cuu-chung/doi-chieu/forphan-settings-holdout-20261218.json) lưu mã băm và trạng thái. Log thô lưu cục bộ trong thư mục Git bỏ qua. Công cụ báo cáo hỗ trợ gộp nhiều lần thu và chặn xét duyệt nếu thiếu mã hoặc khung.
- Học từ: secPhan chỉ làm đối chứng. Mã Pine của hai sản phẩm giữ nguyên.

### 18/12/2026 — [forPhan] đo độ trễ theo nến

- Sửa bộ so sánh CSV để tính khoảng cách theo vị trí nến trong lịch chart. Timestamp mili giây cần lịch nến đầy đủ qua --bars. Dữ liệu dùng chỉ số nến phải chọn --bar-index.
- Bổ sung kiểm thử khoảng nghỉ phiên, thiếu thời điểm và lịch trùng. Phép đo này chỉ so thời điểm tín hiệu. Mã Pine và mặc định giữ nguyên.

### 18/12/2026 — [forPhan] sửa hợp đồng trạng thái nghiên cứu

- Phát hiện mô hình Python mở vị thế khi nhận cảnh báo sớm hoặc vào lại, lệch với Pine. Sửa để chỉ CONFIRMED_ENTRY mở vị thế. Cảnh báo sớm, breakout và vào lại giữ trạng thái phẳng. Tiếp diễn, chạm TP và trailing yêu cầu vị thế cùng chiều.
- Thêm kiểm thử cho cảnh báo không mở lệnh, chống trùng, sai chiều và sự kiện khi không có vị thế. 154 test đạt. Học từ secPhan chỉ để đối chiếu, không sửa nguồn secPhan.
- Thay đổi thuộc mô hình nghiên cứu Python. Mã Pine và tiêu chí holdout giữ nguyên. Cổng phát hành vẫn đóng.

### 18/12/2026 — [forPhan] thử đường gửi alert

- Tạo công cụ sinh bản thử chỉ gửi thông báo TEST qua hàm f_notify của forPhan. Tín hiệu giao dịch trong bản thử không được gửi. Có kiểm thử tự động cho giới hạn này.
- TradingView biên dịch bản TEST trên BINANCE:BTCUSDT 45m. Khi lưu alert Any alert() với App và Toasts, gói Basic báo giới hạn 0 technical alerts. Lưu thất bại, đã hủy và đóng tab thử. Không nâng cấp gói.
- [Biên nhận native](forPhan/kiem-thu/native-1.0.1.json) ghi mã băm và trạng thái. Chưa xác minh việc nhận thông báo thực tế. Khi có gói cho phép technical alerts, cần thử lại, sau đó kiểm tra riêng sự kiện sản phẩm. Giữ nguyên mã và mặc định sản phẩm.

### 18/12/2026 — [forPhan] kiểm tra riêng bản sản phẩm trên TradingView

- Học từ: không thay đổi mã secPhan. Bản thăm dò chạy đồng thời có thể tăng tải tính toán.
- Dán nguyên nguồn forPhan v1.0.1 từ main, biên dịch và thêm riêng vào BINANCE:ETHUSDT 45m. Trên BATS:AAPL, kiểm tra chart 45m, 4h và 1D, bảng hiển thị ở 4h/1D. Lần chạy riêng không thấy cảnh báo quá thời gian trong các trạng thái đã xem.
- Hộp tạo alert có Any alert() function call, BUY, SELL, THOÁT và CHẠM TP. Đã hủy hộp thoại, đóng tab thử. Trên ETHUSDT 45m, kéo dọc vùng nến khoảng 110 px cho thấy nhãn SELL và đường giá dịch cùng nến. Chưa kiểm chứng gửi alert, kéo riêng trục giá hoặc thời gian chạy định lượng.
- [Biên nhận native](forPhan/kiem-thu/native-1.0.1.json) gắn mã băm nguồn. Kết quả này chưa xác minh lợi thế giao dịch hay walk-forward. Giữ nguyên mặc định và chưa phát hành.

### 18/12/2026 — [forPhan] xác minh đầu vào Pine trên TradingView

- Học từ: secPhan chỉ làm đối chứng. Không đổi mã giao dịch của hai sản phẩm.
- TradingView biên dịch và chạy bản thăm dò của cả hai nguồn trên BINANCE:BTCUSDT, BINANCE:ETHUSDT và OANDA:XAUUSD 45m. Mỗi cặp có 1.199 nến OHLC trùng nhau. Biên nhận xác nhận 69 đầu vào secPhan và 74 đầu vào forPhan ở mặc định.
- Sau 200 nến khởi động, tín hiệu xác nhận cùng nến và chiều lần lượt là 31/31, 37/37 và 37/37. Kết quả này chưa chứng minh forPhan vượt secPhan. Phí 10 bps là giả định nghiên cứu.
- [Báo cáo chung](nghien-cuu-chung/doi-chieu/forphan-settings-native-20261218.json) lưu số liệu tổng hợp, mã băm, biên nhận và trạng thái kiểm tra tương lai. Chưa có nến sau mốc đăng ký trong log được xuất. Cần thu log mới sau mốc, đủ số lệnh và qua tiêu chí đã đăng ký.
- Khi mở thêm chỉ báo thử trên BATS:AAPL, TradingView cảnh báo vượt thời gian tính toán của gói. Không dùng lần thử này làm bằng chứng đạt trên cổ phiếu. Đã đóng tab thử, giữ nguyên bố cục người dùng.
- Biên dịch bản thăm dò đã đạt trên ba mã. Kiểm tra giao diện và gửi alert thực tế vẫn cần xác minh riêng. Giữ mặc định hiện tại và đóng cổng phát hành.

### 18/12/2026 — [forPhan] xác nhận thiết lập trong Pine Logs

- TradingView web mở được Pine Editor trên Safari. Người dùng chuyển tab trong lúc nhập mã nên đã đóng tab thử, chưa biên dịch bản thăm dò mới.
- Bổ sung bộ tạo và kiểm tra biên bản input mặc định cho cả secPhan và forPhan. Công cụ xét holdout qua biên bản sẽ từ chối log thiếu, trùng hoặc sai mã băm, thời điểm và thiết lập.
- Kiểm thử Python đạt. Cần biên dịch và thu Pine Logs mới trên TradingView để xác minh phần native. Bản chính giữ nguyên.

### 18/12/2026 — [forPhan] khóa phép kiểm tra dữ liệu tương lai

- Đã tạo [biên bản đăng ký](forPhan/kiem-thu/native-holdout-plan-20261218.json) cho 7 cặp mã/khung, khóa mốc UTC, mã băm nguồn và tiêu chí so với secPhan. Công cụ chỉ nhận nến mở sau mốc, ghép đúng nguồn và OHLC.
- Kiểm tra bằng cặp BTCUSDT lịch sử cho 0 nến hợp lệ và bị chặn đúng dự kiến. Chưa có dữ liệu tương lai để kết luận. Cổng xét duyệt yêu cầu 30 lệnh mỗi bên, 3 cửa sổ và các giới hạn rủi ro, tín hiệu đã ghi trong biên bản.
- Pine Editor trên TradingView Desktop hiện hộp nâng cấp khi mở. Chưa thu thêm log Lab native cho các mã khác. Bản chính và mặc định giữ nguyên. Không có tag hay release mới.

### 18/12/2026 — [forPhan] walk-forward đa mã từ cặp Pine

- [Báo cáo](nghien-cuu-chung/doi-chieu/forphan-multimarket-filter-wf-20261218.json) ghép OHLC và thời điểm của secPhan và forPhan trên BTCUSDT, ETHUSDT, XAUUSD 45m, AAPL và NVDA 4h/1D. Có 7 cặp, 14 cửa sổ OOS lịch sử không chồng lấn.
- Cả 14 cửa sổ giữ cấu hình hiện hành theo tiêu chí validation. Báo cáo có expectancy, PF, drawdown, MFE/MAE, precision, recall, nhịp bỏ sót, độ trễ và đối chiếu secPhan. Phí khứ hồi giả định 10 bps.
- Bộ lọc trên các mã này là mô phỏng từ tín hiệu Pine đã ghi và giữ điểm thoát gốc. Chỉ BTCUSDT 45m có biên bản Lab chạy trực tiếp cho cả ba bộ lọc. Mẫu đã được xem trước, chưa phải holdout độc lập.
- Giữ nguyên forPhan v1.0.1. Chưa đủ dữ liệu mới để chọn bộ lọc hay mở cổng phát hành. Các mã và khung còn lại trong danh sách 12 mã vẫn cần bằng chứng đúng nguồn.

### 18/12/2026 — [forPhan] xác minh bộ lọc Lab trên TradingView

- Đã biên dịch và chạy ba lựa chọn ADX14 + DI, hiệu quả 10 nến và cả hai trên BINANCE:BTCUSDT 45m. Bản thăm dò bỏ bảng hướng dẫn để giảm tải khi ghi log, giữ logic tín hiệu. Bản chính và các sản phẩm khác giữ nguyên.
- Mỗi lựa chọn có 499 nến Pine. Ghép được 497 nến với đối chứng cùng OHLC, còn 247 nến sau khởi động. Không có sai lệch mã tín hiệu hoặc giá sự kiện so với mô hình đối chiếu trong đoạn này. Các giá trị ADX/DI và hiệu quả đường giá đạt sai số 1e-6 sau 250 nến. Mốc 250 được chọn sau khi xem mẫu, 100 nến còn một sai lệch điều kiện.
- [Biên bản](nghien-cuu-chung/doi-chieu/forphan-lab-native-btcusdt-45m-20261218.json) ghi mã băm và chỉ số. Đối chứng có 7 lệnh đóng, expectancy 0,113R, PF 1,294, drawdown 2,022R. ADX có 5 lệnh, 0,171R, PF 1,422, drawdown 2,022R. Hai lựa chọn còn lại có 2 lệnh mỗi loại, −0,580R, PF 0,003. Giả định phí khứ hồi 10 bps. Lệnh qua biên cửa sổ bị loại.
- Phép chấm nhịp mạnh theo khối 10 nến ghi nhận 12 nhịp và chưa ghép được tín hiệu đúng hạn ở cả đối chứng lẫn Lab. Mẫu ít, đã được xem khi thiết kế phép thử, chưa có holdout độc lập. Chưa chọn bộ lọc mặc định, chưa mở cổng phát hành.


### 18/12/2026 — [forPhan] kiểm tra bộ lọc vào lệnh thử nghiệm

- Giữ nguyên forPhan v1.0.1 và mặc định Cân bằng. Thử ADX14 + DI, hiệu quả đường giá 10 nến và kết hợp hai điều kiện trên 7 cặp nhật ký Pine cùng OHLC với secPhan v2.1.2.
- [Báo cáo](nghien-cuu-chung/doi-chieu/forphan-entry-filter-research-20261218.json) có 14 cửa sổ OOS. Cả 14 chọn đối chứng hiện hành theo tiêu chí validation. Đã điều chỉnh độ dài cửa sổ sau khi mẫu 10% quá thưa, nên kết quả mang tính thăm dò. Lệnh được lọc vẫn dùng điểm thoát gốc, chưa mô phỏng lại toàn bộ trạng thái Pine. ADX cần kiểm tra tương đương trên Pine.
- [forPhan Lab](forPhan/tradingview/thu-nghiem/forPhan-filter-lab.pine) là chỉ báo riêng, mặc định tắt bộ lọc. TradingView Pine Editor đã biên dịch và thêm lên BINANCE:BTCUSDT 45m ở thiết lập mặc định. [Biên bản](forPhan/kiem-thu/native-filter-lab.json) ghi mã băm. Chưa xác minh tín hiệu khi bật bộ lọc hoặc hiệu quả giao dịch native của Lab.
- Chưa mở cổng phát hành. Cần dữ liệu ngoài mẫu mới và đối chiếu trạng thái, tín hiệu, sụt vốn trước khi cân nhắc thay mặc định. Không sửa secPhan hay robPhan.


### 18/12/2026 — [forPhan] mở rộng đối chiếu và thử tín hiệu lõi

- Học từ: secPhan v2.1.2 — đối chứng độc lập, không sửa secPhan. Giữ nguyên forPhan v1.0.1 và chế độ Cân bằng.
- Pine Editor trên TradingView đã biên dịch bản thử từ nguồn hiện hành của hai chỉ báo. Đã ghép đúng nguồn, khung, thời điểm và OHLC cho ETHUSDT Binance 45m, XAUUSD OANDA 45m, AAPL và NVDA BATS 4h/1D. Sau khởi động, số tín hiệu xác nhận trùng nến và chiều lần lượt là 37/37, 38/38, 7/7, 16/16, 9/9 và 15/15. Kết quả lệnh và sụt vốn bằng nhau trong các mẫu này.
- [Danh mục báo cáo chung](nghien-cuu-chung/index.json) chứa kết quả từng mã và khung. Nhật ký Pine gốc lưu cục bộ, báo cáo lưu mã băm. Phí 10 bps khứ hồi là giả định.
- [Thử nghiệm lõi](nghien-cuu-chung/doi-chieu/forphan-core-proxy-walk-forward-20261218.json) so ST đảo chiều với phá đỉnh/đáy 10 và 20 nến có EMA20, trên BTC, ETH, SOL ở 15m, 45m, 1h, 4h. Dùng dữ liệu Binance Spot đã kiểm mã băm, vào/thoát ở mở nến kế tiếp, cùng quy tắc thoát và thử phí 5/10/20 bps.
- Walk-forward mô phỏng có 45 cửa sổ OOS. Đối chứng được chọn 39 lần, breakout10 hai lần, breakout20 bốn lần. Hai biến thể chưa vượt ổn định về expectancy và drawdown. Đối chứng mô phỏng ST chưa phải toàn bộ cơ chế giao dịch của secPhan.
- Chưa mở cổng phát hành. Lịch sử đã được xem khi nghiên cứu, chưa có tập OOS cuối độc lập và bằng chứng native vượt đối chứng. Không tag/release, không đổi lõi sản phẩm hoặc mở robPhan.

### 18/12/2026 — [forPhan] đối chiếu native BTCUSDT 45m và kiểm tra ba chế độ

- Học từ: secPhan v2.1.2 — chỉ dùng làm đối chứng độc lập. Không sửa lõi secPhan hoặc robPhan.
- TradingView biên dịch thành công các bản ghi thử cho secPhan và ba chế độ forPhan v1.0.1. Cùng BINANCE:BTCUSDT 45m có 1.199 nến OHLC trùng nhau, từ 10/11 đến 18/12 UTC. Đã gỡ chỉ báo thử, giữ biểu đồ ban đầu.
- Sau 200 nến khởi động, hai bản có 31/31 tín hiệu xác nhận cùng nến và chiều. Mỗi bản có 30 lệnh đóng được tính, expectancy 0,235R, PF 1,636, drawdown 2,975R với chi phí giả định 10 bps khứ hồi. Còn 1 vị thế mở cuối mẫu và 1 lệnh thoát không có điểm vào trong cửa sổ.
- Walk-forward cảnh báo dùng cửa sổ huấn luyện mở rộng, validation và bốn cửa sổ OOS kế tiếp. Chọn lần lượt Cân bằng, Bắt nhịp mạnh, Bắt nhịp mạnh, Cân bằng. Các chế độ chỉ đổi cảnh báo, không đổi lệnh xác nhận. Chưa có bằng chứng vượt secPhan, giữ Cân bằng và đóng cổng phát hành.
- [Báo cáo chung](nghien-cuu-chung/doi-chieu/forphan-native-btcusdt-45m-20261218.json) chứa độ chuẩn, độ bao phủ nhịp mạnh, độ trễ, số nhịp bỏ sót, MFE/MAE và kết quả từng cửa sổ. Dữ liệu gốc lưu cục bộ, báo cáo lưu mã băm. Mẫu đã được xem trong nghiên cứu, chưa có tập kiểm tra cuối hoàn toàn mới. Chưa xác minh phí thực hoặc việc gửi alert.
- Chỉ tổ hợp này có đối chiếu native cho nguồn hiện tại. Cần dữ liệu và kiểm chứng độc lập trên ETHUSDT, vàng và cổ phiếu trước khi mở rộng kết luận. Chưa tag hoặc release.

### 18/12/2026 — [forPhan] sửa cảnh báo 1.0.1

- Học từ: không. Sửa số nến trong thông báo theo chế độ 10/20/30. Xóa trạng thái pullback khi ngữ cảnh đổi, lọc chiều vào lại và tránh cảnh báo trùng cùng nến.
- TradingView Desktop báo hoàn thành biên dịch và thêm vào XAGUSD 1D. Đã gỡ bản thử khỏi biểu đồ vì giới hạn kết nối, giữ nguyên bản cũ trên chart. Biên nhận gắn SHA-256 ở `forPhan/kiem-thu/native-1.0.1.json`.
- 126 test đạt. Báo cáo Pine 1.0.0 được giữ làm lịch sử, ma trận không tính là bằng chứng cho nguồn 1.0.1. Cần đo lại cảnh báo, đối chiếu secPhan và OOS trên bản mới. Chưa chọn mặc định mới hoặc mở phát hành. robPhan tiếp tục tạm dừng.

### 18/12/2026 — [forPhan] đối chiếu trước khi chọn cấu hình

- Tổng hợp 7 cặp Pine đã lưu trên cùng nguồn và khung. Trong các cửa sổ đã xem, lệnh xác nhận và expectancy của forPhan bằng secPhan. [Báo cáo](nghien-cuu-chung/doi-chieu/forphan-paired-oos-20261218.json) ghi số lệnh, nhịp mạnh, độ chuẩn, độ bao phủ và sụt vốn lớn nhất trong một cửa sổ.
- Bổ sung cổng chọn mặc định theo ngưỡng nghiên cứu, kiểm tra OOS không chồng lấn, expectancy gộp, số lệnh và sụt vốn so với đối chứng. Chưa có biên nhận đủ điều kiện. Phạm vi cổng hiện tại là BTCUSDT và ETHUSDT 45m.
- Ba chế độ chỉ thay đổi cảnh báo. Cần thu thêm dữ liệu đúng provider, kiểm tra ngoài mẫu chưa sử dụng và so riêng cảnh báo. Giữ nguyên mặc định, chưa mở phát hành. robPhan chỉ phát triển tiếp sau khi forPhan được xác nhận.

### 18/12/2026 — [chung] thống nhất thứ tự phát triển

- Hoàn thiện forPhan trước, đối chiếu với secPhan trên cùng nguồn, mã, khung và điều kiện. secPhan giữ độc lập làm đối chứng.
- Chỉ chọn cấu hình forPhan khi có bằng chứng ngoài mẫu, vượt đối chứng và kiểm soát sụt vốn. Sau đó mới dùng kết quả đã xác nhận để xây tiếp robPhan độc lập.
- Tạm dừng mở rộng robPhan. Các kết quả đã lưu giữ làm tài liệu nghiên cứu. Không dùng chúng để quyết định mặc định forPhan.

### 18/12/2026 — [chung] kiểm thử lõi MQL và ghép nến

- Đối chiếu BTCUSDT và ETHUSDT Binance Spot từ nến 1m đã lưu với nến 15m và 45m tải riêng. Mỗi mã có 8.832 nến 15m và 2.944 nến 45m giao nhau, không lệch OHLC. Thử bốn độ lệch giờ máy chủ cố định, tham chiếu Python khớp hướng và đường Supertrend sau khởi động. [Báo cáo ghép nến](nghien-cuu-chung/doi-chieu/binance-aggregation-20261218.json).
- Biên dịch script MQL lấy nguyên hàm ghép nến và Supertrend của robPhan bằng MetaEditor, 0 lỗi và 0 cảnh báo. Chạy script chỉ đọc trong MT5 tách riêng, chặn kết nối IP và tắt giao dịch. So với Python trên 4.312 kết quả nến, gồm bốn độ lệch giờ cố định, không thiếu và không lệch OHLC, hướng hay đường Supertrend. [Báo cáo lõi MQL](nghien-cuu-chung/doi-chieu/robphan-native-core-20261218.json).
- Học từ secPhan về cách kiểm nến đóng và Supertrend. Kết quả dùng chung cho ba sản phẩm. Chưa kiểm thử toàn bộ EA trong Strategy Tester, giờ mùa hè, lệnh, chi phí hoặc demo broker. Chưa mở cổng phát hành và chưa đổi mặc định giao dịch.

### 18/12/2026 — [chung] walk-forward Supertrend trên Binance

- Chạy 24 tổ hợp BTCUSDT, ETHUSDT, SOLUSDT từ 1m đến 1W trên OHLC Spot 1m đã lưu. 18 tổ hợp 1m–4h có bốn cửa sổ nghiên cứu, 1D và 1W thiếu nến khởi động. [Bảng tổng hợp](nghien-cuu-chung/WALK-FORWARD-BINANCE.md) và [báo cáo](nghien-cuu-chung/doi-chieu/binance-chart-walk-forward-20261218.json) lưu lựa chọn và chỉ số từng cửa sổ.
- Ở 45m, expectancy OOS mô phỏng ứng viên/đối chứng lần lượt BTC −0,030/−0,128R, ETH 0,134/0,214R, SOL 0,406/0,119R. SOL có 29 lệnh ứng viên. Phí khứ hồi giả định 10 điểm cơ bản. Đối chứng chỉ dùng tham số Supertrend của secPhan.
- Cập nhật dấu ‡ trong ma trận cho các mẫu mô phỏng. Chưa mô phỏng đầy đủ Pine, khớp MT5, spread, swap hoặc trượt giá. Chưa chọn mặc định.
- Thử TradingView qua trình duyệt cho XAGUSD 45m. TradingView báo ngắt phiên khi tài khoản được truy cập từ trình duyệt khác. Đã đóng các tab nghiên cứu tạm. Chưa thu đủ cặp Pine Logs của XAGUSD.

### 18/12/2026 — [chung] ma trận 12 mã và đối chiếu tham chiếu

- Lưu [ma trận 96 tổ hợp](nghien-cuu-chung/MA-TRAN.md) từ 1m đến 1W, kèm tham số nghiên cứu và liên kết 7 mẫu đối chiếu Pine. Tạo lại bằng `python3 forPhan/scripts/research_matrix_status.py --write`. Các ô chưa có phê duyệt ngoài mẫu.
- So đảo chiều Supertrend Python với secPhan trên 7 mẫu cùng OHLC Pine Logs, trùng 153/153 tín hiệu sau khởi động. Cổ phiếu chỉ xét BUY. [Báo cáo](nghien-cuu-chung/doi-chieu/robphan-pine-reference-20261218.json) ghi nguồn, mã băm và giới hạn.
- Chưa kiểm chứng thực thi MQL trong Strategy Tester, ghép M15 thành 45m trên broker, quy tắc vị thế/thoát, alert hoặc walk-forward đủ 12 mã. Giữ trạng thái nghiên cứu.

### 18/12/2026 — [robPhan] xây bản thử nghiệm MT5 đầu tiên

- Thêm EA MQL5 độc lập, danh mục 12 mã có thể ánh xạ tên broker, ghép M15 thành 45m UTC, Supertrend nến đóng và stop dời theo đường. Học từ secPhan 2.1.2 về Supertrend, từ forPhan 1.0.0 về quy trình nghiên cứu.
- Mặc định chỉ ghi tín hiệu. EA chỉ cho phép đặt lệnh demo khi xác nhận tên mã, lệch giờ máy chủ và bật riêng. Có giới hạn lot, rủi ro theo stop, ký quỹ và sụt vốn. Chưa tính đủ phí, swap, gap và tương quan. Cần kiểm tên mã, giờ và điều kiện Exness.
- MetaEditor trong bản sao Wine biên dịch nguồn cuối 0 lỗi, 0 cảnh báo. Biên nhận SHA-256 ở `robPhan/kiem-thu/native-1.0.0.json`. Test tham chiếu Python và kiểm hợp đồng nguồn đạt. Chưa xác minh khớp Python–MT5–TradingView.
- Chưa chạy Strategy Tester, walk-forward theo broker hoặc demo hai tuần. Chưa mở cổng phát hành, chưa bật giao dịch thật. Giữ kết quả đối chiếu tại [kho chung](nghien-cuu-chung/README.md).

### 18/12/2026 — [chung] kiểm tra walk-forward cảnh báo

- Thêm công cụ chọn chế độ bằng validation và chấm bốn cửa sổ OOS liên tiếp từ Pine Logs BTCUSDT 45m. Kết quả ở [báo cáo chung](nghien-cuu-chung/doi-chieu/tv-walk-forward-modes-btcusdt-20261218.json). Chọn lần lượt Cân bằng, Bắt nhịp mạnh, Bắt nhịp mạnh, Cân bằng. Tổng cộng khớp 4/23 nhịp so với 3/23 của Cân bằng trong các cửa sổ này. Có 26 cảnh báo so với 25.
- Đây là phép đo thăm dò trên mẫu đã được xem trước. Ba chế độ có cùng luồng lệnh xác nhận. Chưa có cơ sở đổi mặc định hoặc kết luận vượt secPhan về lợi nhuận.
- Chạy lại phép đo Supertrend proxy trên 24 tổ hợp Binance, kết quả khớp tệp nghiên cứu đã lưu. Proxy chưa đối soát toàn bộ Pine và khớp lệnh.
- Còn thiếu đối chiếu native cho XAGUSD, SOLUSDT, EURUSD, GBPUSD, USDJPY, SPX500USD, NAS100USD và các khung khác. Chưa xác minh alert, thao tác kéo theo trục giá và dữ liệu broker MT5. Giữ cổng phát hành đóng.

### 18/12/2026 — [chung] lưu kết quả đối chiếu cho ba sản phẩm

- Chuyển các báo cáo BTC, ETH và vàng lịch sử vào [nghiên cứu chung](nghien-cuu-chung/README.md). Danh mục máy đọc và mã SHA-256 kiểm tra báo cáo phục vụ cả secPhan, forPhan, robPhan. Giữ nhật ký trao đổi duy nhất ở tệp này.
- Đo thêm trên TradingView Desktop bằng Pine Logs cùng OHLC và thời gian. Sau 200 nến khởi động, OANDA:XAUUSD 45m trùng 38/38 tín hiệu, BATS:AAPL 4h 7/7 và 1D 16/16, BATS:NVDA 4h 9/9 và 1D 15/15. Kết quả BTC và ETH ở mục kế tiếp.
- Báo cáo chứa chỉ số, giả định chi phí, giới hạn và mã băm nguồn. Nhật ký thô giữ cục bộ. Chi phí khứ hồi 10 điểm cơ bản là giả định nghiên cứu. Tôn trọng quyền của nhà cung cấp dữ liệu và thông tin bản quyền trong mã nguồn.
- Chưa có walk-forward cuốn cửa sổ với chọn tham số trên validation. Chưa xác minh gửi alert hoặc dữ liệu và khớp lệnh theo broker cho robPhan. Giữ trạng thái nghiên cứu, chưa mở cổng phát hành hay bật giao dịch tự động.

### 18/12/2026 — [forPhan] đối chiếu Pine Logs trên BTCUSDT và ETHUSDT

- TradingView Desktop chạy các bản thăm dò tạm từ secPhan 2.1.2 và forPhan 1.0.0 trên BINANCE:BTCUSDT và BINANCE:ETHUSDT 45m. Mỗi cặp có 1.199 nến đóng khớp OHLC và thời gian. Sau bỏ 200 nến đầu, BTC có 31/31 và ETH có 37/37 BUY/SELL cùng nến và chiều.
- Với phí khứ hồi giả định 10 điểm cơ bản, 30 lệnh BTC đóng đạt expectancy 0,235R, PF 1,636, sụt 2,975R. ETH có 36 lệnh đóng, 0,375R, PF 2,069, sụt 4,276R. Hai bản có cùng kết quả trong mẫu này. Lệnh biên bị loại. MFE/MAE bỏ biên độ nến vào và thoát.
- Ba chế độ forPhan trên BTC có luồng lệnh xác nhận giống nhau. Bật cả ba loại cảnh báo để đo riêng, Bắt nhịp mạnh/Cân bằng/Bảo toàn có precision 12,7%/10,0%/10,4%, recall 13,5%/9,6%/9,6% theo khối 10 nến, mục tiêu 2 ATR trước 1 ATR. Chỉ có 52 nhịp theo định nghĩa này. Chưa đủ cơ sở đổi mặc định.
- Báo cáo tổng hợp ở `nghien-cuu-chung/doi-chieu/tv-pine-*-20261218.json` có mã băm nguồn và nhật ký tải về. Giữ nhật ký dữ liệu thô cục bộ. Đây là phép đo từ Pine Logs, phụ thuộc dữ liệu và chính sách thoát khung nhỏ của TradingView. Chưa xác minh gửi alert.
- Ba đoạn OOS dùng cấu hình cố định. Chưa có chọn tham số trên validation và cuốn cửa sổ đầy đủ. Chưa hoàn tất cặp đối chiếu OANDA:XAUUSD và mã Mỹ. Giữ comparison/walk_forward ở trạng thái chờ duyệt, chưa tag hoặc phát hành.
- TradingView Basic giới hạn chỉ báo và bố cục. Đã dùng tab thử, không lưu thay đổi lên bố cục gốc. Cơ chế phê duyệt tự động chặn thao tác tải lại không lưu vì có nguy cơ mất thay đổi chưa lưu. Không thực hiện thao tác đó.

### 18/12/2026 — [forPhan] biên dịch lại và đo nhịp thăm dò

- TradingView Desktop báo hoàn thành và thêm bản Pine hiện tại lên TVC:SPX 45m. Biên bản `forPhan/kiem-thu/native-1.0.0.json` ghi SHA256 nguồn trước khi dán. Chưa kiểm xong kéo dọc, gửi alert hoặc toàn bộ hình vẽ.
- Bổ sung phép đo nhịp độc lập với tín hiệu trên Binance Spot BTCUSDT, ETHUSDT, SOLUSDT từ 1m đến 1W. Dữ liệu 1D/1W thiếu số nến khởi động, chưa có OOS. Báo cáo `priority-move-proxy.json` gồm 4 cửa sổ cho 1m–4h, giả định phí 5 điểm cơ bản. Điểm neo cố định có thể làm sai lệch precision/recall. Mô hình chỉ dùng Supertrend trên khung xem, chưa đối soát Pine, thoát khung nhỏ hoặc cảnh báo. Chưa chọn mặc định mới.
- Cổng kiểm tra hiện nhận native_compile và raw_ohlc trong phạm vi Binance BTCUSDT/ETHUSDT của bộ kiểm. comparison và walk_forward còn thiếu biên bản Pine được duyệt. Chưa phát hành.
- TradingView Basic hiển thị yêu cầu nâng gói khi nhập/tạo thêm danh sách. Đã chuẩn bị hai tệp watchlist trong kho, chưa tạo được danh sách mới trong tài khoản TV. Giữ nguyên danh sách cá nhân hiện có.

### 18/12/2026 — [chung] danh mục mặc định forPhan, secPhan và robot

- Người dùng chốt khi triển khai danh sách theo dõi mặc định của forPhan và secPhan chỉ gồm 12 mã đã thống nhất. Robot sau này cũng tập trung danh mục này. Chưa bật giao dịch tự động hay thay cấu hình giao dịch của robot.
- Danh mục theo nguồn TradingView gồm OANDA:XAUUSD, OANDA:XAGUSD, BINANCE:BTCUSDT, BINANCE:ETHUSDT, BINANCE:SOLUSDT, OANDA:EURUSD, OANDA:GBPUSD, OANDA:USDJPY, OANDA:SPX500USD, OANDA:NAS100USD, BATS:AAPL, BATS:NVDA. Nhóm cổ phiếu Mỹ trong danh sách là AAPL và NVDA.
- Tệp nhập danh sách forPhan ở `forPhan/tradingview/forPhan-watchlist.txt`. Giữ nguyên các danh sách cá nhân khác trên TradingView. Khi cấu hình robot, cần xác minh mã tương ứng tại broker và quyền giao dịch từng sản phẩm trước khi dùng.

### 18/12/2026 — [forPhan] học hiển thị secPhan 2.1.2

- Áp dụng ô Xu hướng tự co theo cỡ chữ ở chế độ độ rộng tự động. Giữ độ rộng/chiều cao người dùng chọn khi nhập tay. ADX14 đã có ở dòng EMA50/200 của forPhan, giữ vai trò bối cảnh.
- Trục giá hiện dùng `overlay = true` không khai báo `scale` riêng. Theo tài liệu Pine, mặc định dùng trục của vùng biểu đồ. Khi kéo dọc vẫn lệch, kiểm tra Pin to Scale của từng chỉ báo với trục mã giá. Ghi hướng dẫn trong LOGIC và thêm kiểm thử khai báo. Chưa xác nhận thao tác kéo trên TradingView.
- Nhật ký cũ ghi `scale.none` sẽ sửa lệch trong mọi trường hợp. Nhận định đó chưa đủ căn cứ, cần xác nhận trên chart. Giữ logic BUY/SELL, SL/TP và bản quyền.
- Sau build cần biên dịch và kiểm tra hiển thị thực, đối chiếu sự kiện trên cùng dữ liệu, chạy walk-forward ngoài mẫu, đánh giá mặc định rồi xét phát hành. OHLC có sẵn cho phạm vi BTCUSDT/ETHUSDT đang kiểm, chưa đủ mọi mã. Không mở cổng bằng kết quả proxy.

Mỗi trao đổi mới ghi vào đầu phần này, có nhãn sản phẩm. Chưa build/sửa mã khi người dùng chưa chốt để làm.

### [forPhan] Danh sách theo dõi chính và đợt dữ liệu ưu tiên

- **Danh sách chính** gồm vàng/bạc OANDA:XAUUSD, OANDA:XAGUSD; crypto BINANCE:BTCUSDT, ETHUSDT, SOLUSDT; forex OANDA:EURUSD, GBPUSD, USDJPY; CFD chỉ số OANDA:SPX500USD, NAS100USD; cổ phiếu BATS:AAPL, NVDA. Ưu tiên vàng, BTC, ETH, EURUSD, AAPL và NVDA trước. Các mã còn lại vẫn thuộc danh sách chính.
- Đã tải và xác minh checksum 9 ZIP Binance Spot 1m của BTC/ETH/SOL, tháng 7–9/2026. Tổng 397.440 nến. Ghép đủ 8 khung UTC, giữ số nến và giới hạn khởi động trong `forPhan/nghien-cuu/ket-qua/priority-binance-coverage.json`.
- AAPL/NVDA có 1.254 nến ngày mỗi mã từ Yahoo, lưu cục bộ và ghi manifest riêng. Chưa có OHLC đúng BATS. OANDA cần xác thực API; thử nguồn Dukascopy trả 429, không dùng thay OANDA. Các mã còn lại chưa có dữ liệu đúng nguồn cho đợt này.
- Chạy mô phỏng Supertrend độc lập thăm dò cho 12 cặp crypto/khung 15m, 45m, 1h, 4h, bốn cửa sổ theo thời gian. Kết quả `priority-st-pilot.json` giả định 5 bps khứ hồi, thiếu thoát khung nhỏ và chưa đối soát Pine. Mẫu 4h ít lệnh, chưa chọn mặc định. Chưa đo precision/recall hoặc hoàn thành cổng phát hành.
- Các ô màu Xu hướng biểu diễn Supertrend từng khung đã đóng. Khác màu có thể hợp lệ. Cần kiểm thời điểm đóng khi dữ liệu khung nhỏ thiếu vì bảng có thể giữ giá trị gần nhất. Chưa xác minh trực tiếp chart người dùng. Giữ nguyên tín hiệu và nguyên tắc forPhan độc lập với secPhan.

### 18/12/2026 — [chung] secPhan và forPhan phát triển độc lập

- Người dùng xác nhận secPhan chỉ để đối chiếu, tham khảo và học hỏi. Mỗi sản phẩm tự quyết định logic và kiểm thử.
- Điều chỉnh phần vừa thêm ở commit 84343a9. Không tự áp 15 quy tắc thoát sao từ secPhan vào forPhan. Chuyển chúng thành dữ liệu tham khảo nghiên cứu. Quy tắc nhóm và hồ sơ forPhan có trước đó được giữ nguyên.
- Bảng Nhóm phân biệt ST riêng mã và ST theo nhóm. Chưa có bằng chứng ngoài mẫu độc lập cho các quan sát tham khảo. Cần biên dịch lại Pine trên TradingView sau thay đổi hiển thị.

### 18/12/2026 — [forPhan] Ưu tiên cổ phiếu có hồ sơ riêng

- Theo yêu cầu, nhóm giữ quy tắc chung. Khi chọn Theo nhóm và bật Cá nhân hoá, 15 tổ hợp cổ phiếu/khung đã khảo sát từ secPhan được ưu tiên theo đúng nguồn, phiên chính, chiều BUY/THOÁT và điều kiện thử. Hồ sơ này chỉ đổi cách thoát. COST 1D giữ ST riêng đã có.
- Bảng thông tin dòng Tín hiệu hiện «riêng mã» và giải thích nguồn, khung, cách thoát khi rê chuột. Chọn thoát thủ công hoặc đổi điều kiện sẽ không dùng hồ sơ riêng.
- 100 test đạt. Mã Pine thay đổi nên biên bản native compile cũ không còn khớp hash. Chưa xác nhận biên dịch và hiển thị trên TradingView. Chưa đủ cổng phát hành.

### 18/12/2026 — [forPhan] Ma trận nghiên cứu theo mã và khung

- Lập 96 tổ hợp cho 12 mã, từ 1m đến 1W gồm 1m, 5m, 15m, 45m, 1h, 4h, 1D và 1W. Dùng nguồn riêng từng mã, phân biệt hồ sơ đã khảo sát và giả thuyết.
- Ghi tham số khởi đầu, chỉ báo, tiêu chí nhịp mạnh, chi phí, ngưỡng OOS và cách tổng hợp nhóm trong `forPhan/nghien-cuu/forphan_backtest_protocol.md`. Ma trận độ phủ ở `forPhan/nghien-cuu/ket-qua/research-matrix-20261218.json`.
- Dữ liệu Binance BTC/ETH 15m đủ ghép 45m/1h/4h; 1D/1W thiếu 200 nến khởi động. Các khung 1m/5m và nguồn còn lại chưa có OHLC tương ứng trong kho. Chưa chạy walk-forward hoặc chọn mặc định mới.
- 97 test đạt. Giữ nguyên Pine, bản quyền và cổng phát hành.

### 18/12/2026 — [forPhan] Đối chiếu nhật ký tín hiệu TradingView

- Đo hai bản thăm dò riêng trên cùng FX_IDC:XAUUSD 45m, nến chuẩn, thiết lập mặc định. Trong 500 nến gần nhất, nhật ký có 11 BUY/SELL xác nhận ở mỗi bản, trùng nến, thời điểm và chiều cả 11. Bằng chứng ở `nghien-cuu-chung/doi-chieu/tv-pair-xauusd-45m-20261218.json`.
- Đo tổng hợp sơ bộ trên BINANCE:ETHUSDT 45m và BATS:AAPL 4h/1D. Các số tổng hợp quan sát được trùng nhau. Chưa đối chiếu từng sự kiện ở các chart này.
- Thêm công cụ tạo bản thăm dò và đọc nhật ký khi không xuất được CSV. Bỏ bảng hướng dẫn khỏi bản thăm dò để đáp ứng giới hạn token Pine. Giữ bản quyền và mã sản phẩm nguyên vẹn.
- 1m mặc định tắt cho BUY/SELL/thoát. Khi bật riêng BUY hoặc SELL, ST 1m đã đóng phải đảo cùng chiều ST khung xem đã xác nhận. Bật cả ba ô sẽ dùng bộ tính 1m; lựa chọn thoát khung nhỏ riêng có thể dùng khung khác 1m. Chưa có bằng chứng rằng bật 1m giảm nhiễu trên mọi mã.
- CSV TradingView yêu cầu nâng gói trên tài khoản đang dùng. Chưa có OHLC xuất từ các chart này, nhãn nhịp mạnh độc lập hoặc walk-forward đủ điều kiện. Không đổi tín hiệu, không chọn chế độ mặc định mới, không phát hành.


### 18/12/2026 — [forPhan] Kiểm chứng tín hiệu trên cùng chart

- Đồng bộ main tới a70c265. secPhan 2.1.2 cập nhật hiển thị; giữ làm đường cơ sở mới. Không đổi logic, tham số, bản quyền của hai chỉ báo.
- Thêm công cụ tạo Pine thăm dò secPhan tạm và đọc CSV TradingView chứa plot của cả hai bản. Chỉ ghép thời điểm BUY/SELL xác nhận cùng chiều. Hướng dẫn ở forPhan/README.md. Chưa biên dịch bản thăm dò trên TV hoặc có CSV thực để xác nhận kết quả.
- 91 test đạt. Cổng comparison và walk_forward vẫn đóng. Chưa có bằng chứng forPhan vượt secPhan. Bản quyền © 2026 @phucduckhanh và thông tin liên hệ giữ nguyên. Tooltip bản quyền secPhan 2.1.2 còn ghi 2.1.1 ở dòng cuối; chỉ ghi nhận, chưa sửa.

### 18/12/2026 12:00–13:00 — [secPhan] «Làm cả 3, gộp một bản» → đợt 10 và bản 2.1.2 [hiển thị]

- 12:00 người dùng (project chat): «Nghiên cứu cấu trúc và mở threads» → Claude rà 3 việc chờ trong mã 2.1.1, ước lượng token. 12:17 người dùng chọn thẻ **«Làm cả 3, gộp một bản»**; 12:18 cho phép dùng Chrome «Browser 1» để đo TV.
- **Đợt 10** (docs/KET-QUA-TV-DOT10.md; script `nghien-cuu/tao_dot10.py` sinh từ 2.1.1; Untitled, không Save/Publish, đã gỡ): 16 mã × 3 cách thoát = 48 lượt, 0 lỗi. Luật khoá trước khi xem số. Crypto 45m (10/2,5): khung xem +368% (nửa 1 +217 / nửa 2 +151), quy tắc đợt 7 +356% (+173 / +183) → không hơn ở cả hai nửa, giữ khung xem. Mỹ + Chỉ số 4h (20/5): khung xem +1.626% so với nhỏ hơn 1 bậc +507% (8/8 mã). Cả 2 ô hơn 2.0.0 (10/3 + đợt 7) ở cả hai nửa → hồ sơ 2.1.0 vẫn đứng. Không đổi cách thoát → bản là **2.1.2 [hiển thị]**, không phải 2.2.0.
- **2.1.2** (nhánh `claude/secphan-viec-cho`): (1) ô Xu hướng tự co theo cỡ chữ khi độ rộng tự động (Nhỏ 0,75×, Lớn 1,4×); (3) ADX14 khung xem ở dòng EMA50/200 («Đầy đủ tiêu chí») và tooltip, chỉ bối cảnh. Tooltip Cá nhân hoá «đợt 10 xác nhận». Học từ: không.
- Kiểm TV (Chrome người dùng, 12:34): mã theo commit (SHA256 945fb2c5… khớp) dán vào Untitled script, biên dịch trong trần token, chart ETHUSDT 45m chạy không lỗi; «Đã ưng» 1–7b, 8–11 đạt; chữ Nhỏ khung co (~280 so với ~375 px), Lớn giãn theo; ADX hiện «ADX 37.77». Gỡ khỏi chart, trả chart ETHUSDT 45m, không lưu bố cục. Biên bản `secPhan/kiem-thu/chi-bao/native-2.1.2.json`, docs/CHAT-LUONG-2.1.2.md.
- Lưu ý: chart người dùng lúc kiểm đang ETHUSDT 45m, bảng chữ Vừa, độ rộng 0 (không phải Nhỏ/30% như ghi 12b).
- 13:17 PR #64 CI xanh, đã gộp → Release `v2.1.2` kèm secPhan-huong-dan-2.1.2.pdf (người dùng chọn có PDF 13:16). 13:20 «dán giúp»: mở script đã lưu qua nút Source code (Chrome người dùng), dán mã main (SHA256 945fb2c5… khớp), Save → **bản 232**, Rename → **«secPhan 2.1.2»**; chart ETHUSDT 45m chạy «secPhan v2.1.2», lưu bố cục. Không Publish. Bản 231 = 2.1.1 trong lịch sử script.

### 18/12/2026 12:03–12:25 — [robPhan] chốt 4 điểm thiết kế; phân tích việc còn lại (CHƯA LÀM, tạm dừng để ưu tiên secPhan)

- Người dùng chốt: (1) trần sụt vốn **30%** (thẻ chọn, 12:03); (2) danh mục 1.0.0: **EURUSD, GBPUSD, USDJPY, XAUUSD, BTCUSD** trên Exness + chỉ số **US500, US30, USTEC**; (3) vốn khởi điểm **cỡ nhỏ** (không ghi số vào kho), là **ô nhập của EA, đổi được khi vốn thay đổi**, lot tính lại theo số dư; (4) dữ liệu chỉ số lấy Dukascopy, cổ phiếu Mỹ lẻ để sau 1.0.0 (12:19 «Đồng ý»). 12:18 người dùng: tập trung secPhan, robPhan để sau. 12:20: «phân tích còn gì nữa, đưa vào nhật ký để triển khai khi nói làm» → chi tiết ở [mục robPhan](#robphan), «Kế hoạch triển khai 1.0.0».
### 18/12/2026 — [forPhan] giảm tải khi bật lịch sử

- Người dùng gửi ảnh TradingView báo vượt thời gian tính toán khi xem lịch sử. Đối chứng secPhan v2.1.1 trên FX_IDC:XAUUSD 45m cập nhật thành công. Học từ secPhan v2.1.1 — chỉ yêu cầu nến khung nhỏ khi cần. forPhan nay bỏ yêu cầu này khi không dùng.
- Dời việc bố trí nhãn sang nến cuối, bỏ các điểm liên tiếp có cùng SL/TP khi dựng vùng bậc thang và tìm nến khung nhỏ đã đóng mới nhất từ cuối mảng. Kiểm lại hình dạng nhãn và vùng khi kéo chart còn chờ.
- TradingView Desktop biên dịch và cập nhật bản cuối trên FX_IDC:XAUUSD 45m lúc 12:34:28. Khi kiểm cài đặt, Hiện lịch sử đang bật và danh sách chỉ báo không hiện cảnh báo thời gian. Các lần thử trước có lỗi kiểu và vượt thời gian. Đã ghi SHA256 biên bản native. Chưa kiểm đầy đủ hình vẽ, kéo dọc, alert hoặc thời gian trên mã khác. 87 kiểm thử Python đạt. So sánh và walk-forward vẫn chờ, chưa phát hành.

### 18/12/2026 — [forPhan] triển khai trên main

- Chuyển chọn lọc từ 41a8351, dùng forPhan/tradingview/forPhan.pine và du-lieu/binance. Giữ secPhan đúng PR #60 và robPhan mới. Các đường dẫn theo nhánh trong bàn giao cũ chỉ còn giá trị lịch sử.
- Pine Desktop FX_IDC:XAUUSD 45m báo hoàn thành và cập nhật 11:44:22. Sửa bảng 1 nhãn + 7 khung, cờ sự kiện, giờ TP. Chưa xác nhận kéo dọc, alert thực, hay xuất CSV đầy đủ.
- Mỗi mã BTCUSDT/ETHUSDT có 17.279 nến 15m đóng tại thời điểm tải và 5.759 nến 45m ghép khớp. Loại nến đang mở khỏi phép đo, giữ nguồn gốc. Không thay cho BTCUSD.
- Proxy 4 cửa sổ có expectancy ngoài mẫu dương 2/4 BTC và 1/4 ETH. Chưa đổi mặc định. Thiếu đối chiếu secPhan và walk-forward bằng sự kiện Pine, chưa phát hành.

### 18/12/2026 11:20–11:25 — [secPhan] hoàn lại thay đổi Pine của commit c9cc9ed

- Người dùng hỏi «cách nào tốt hơn» (làm 2.1.2 hay hoàn lại), Claude đề nghị hoàn lại; người dùng: «làm».
- Lý do: `scale = scale.none` cho chỉ báo tự co thang riêng, dễ lệch khỏi nến hơn (lỗi lệch sáng 18/12 do TV mở 2 phiên, không do mã); `calc_bars_count = heavyBars` luôn nạp tới 5.000 nến con kể cả khi tắt LTF, trong khi bản 2.1.1 đã biên dịch được trên TV; 3 plot ẩn xuất sự kiện tốn token khi Pine chỉ còn ~2.360 token trống, để dành khi thật sự đo so với forPhan.
- Đã làm: `secPhan/tradingview/secPhan.pine` và `test_contract.py` về đúng bản 2.1.1 (SHA256 c7f83354…, khớp biên bản native-2.1.1.json), workflow Phát hành hết lỗi. Mục ghi chú 10:59 bên dưới giữ làm lịch sử. Phần forPhan của mục đó (ở nhánh `forPhan`) không đổi.

### 18/12/2026 11:05–11:20 — [robPhan] bản thiết kế robPhan 1.0.0 mới; chọn sàn

- Bản thiết kế (Claude Doc, chờ người dùng xem/chốt): https://claude.ai/artifact/XeeEyuFu3SquZkAYhSWZ6c. Tóm tắt: mục tiêu lợi nhuận năm sau phí + swap cao nhất **trong trần sụt vốn** người dùng chọn; chọn tham số walk-forward (dò 2 năm, kiểm 6 tháng kế, trượt cửa sổ); bộ mô phỏng Python có phí + EA MQL5 cùng một đặc tả; không giao dịch khung dưới 45m (kiểm thử vàng 09/12: 15m/1h âm sau phí, H4 dương); danh mục động (ý mục 49 cũ), rủi ro chia động cho mã đang có lệnh; demo ≥ 2 tuần trước tiền thật. Học từ dự kiến: secPhan v2.1.0 (Supertrend theo loại × khung, đợt 9), forPhan (quy trình in-sample/validation/out-of-sample).
- Chờ chốt: (1) trần sụt vốn (thẻ chọn: 20% / 30% khuyên / 50%); (2) danh mục ban đầu; (3) vốn khởi điểm (không ghi số dư thật vào kho); (4) nguồn dữ liệu Cổ phiếu Mỹ + Chỉ số hoặc để sau 1.0.0.
- Người dùng 11:15–11:17: «MT5 có dùng được cho tài khoản mở ở đâu?» → MT5 dùng với sàn CFD/forex có MT5 (Exness, Pepperstone, IC Markets, XM…); không dùng cho chứng khoán VN hay Binance. «Đã dùng exness, xem xét mở tài khoản mới ở sàn tối ưu», «cả eur/usd và những mã tương tự».
- So phí (bên thứ ba, đo 03/2026, khứ hồi mỗi lot): EUR/USD Exness Zero ~$7, IC Markets Raw ~$7,8, Pepperstone Razor ~$9; XAU/USD ~$13 / ~$17 / ~$17; BTC Exness Standard ~$18, IC ~$29, Pepperstone ~$32; ETH ~$1,2 / ~$8,5 / ~$8,8. Swap Exness cũng thấp nhất (vàng mua −$42/lot/đêm, bán +$12). Đề xuất: giữ Exness làm sàn chính (demo Raw Spread cho ngoại tệ/vàng, Standard cho crypto), IC Markets Raw dự phòng; robot đọc spread/swap thật từ tài khoản demo. Người dùng kiểm Exness Personal Area → Swap-free xem tài khoản có được miễn swap không. Thay cho «tài khoản demo Pepperstone» của bản nháp cũ.

### 18/12/2026 11:03–11:30 — [chung] một kho, một nhật ký, 3 sản phẩm độc lập

- Người dùng: «Thống nhất tất cả lưu chung vào một file nhật ký, dọn lại toàn bộ repo cho sạch, mình sẽ phát triển secPhan và forPhan độc lập. Trên cơ sở đó xây dựng ra robPhan mới hoàn toàn để có hiệu quả tối ưu nhất, lợi nhuận cao nhất. Mỗi ver của 3 sản phẩm là độc lập, có ghi nội dung học hỏi từ ver nào của sản phẩm còn lại.»
- Người dùng chọn (thẻ chọn 11:05): **một nhánh main, 3 thư mục** (không giữ nhánh riêng từng sản phẩm).
- Đã làm (nhánh `claude/mot-kho-ba-san-pham`): gộp nhật ký main + forPhan + robPhan vào `NHAT-KY.md` ở gốc; chuyển secPhan vào `secPhan/`, dữ liệu VN vào `du-lieu/vn/`; bỏ khỏi main các bản lưu đã có trong tag/lịch sử (`backups/`, `*/luu-tru/`, workflow MT5 giữ chỗ, `docs/LICH.md` (2 lịch đã tắt), tài liệu, PDF và biên bản của bản cũ 1.x, 2.0.0, 2.1.0). Quy ước phiên bản và «Học từ» ghi ở [Quy ước chung](#quy-uoc-chung). Không đổi mã Pine.
- Lưu ý [secPhan]: commit c9cc9ed (10:59, `scale = scale.none`, `calc_bars_count = heavyBars`, 3 plot ẩn xuất sự kiện) đổi `secPhan.pine` mà chưa có biên bản biên dịch TV mới và chưa đổi số bản, nên workflow Phát hành trên main báo lỗi (mã băm khác biên bản 2.1.1). Đã chốt 11:21: hoàn lại (mục trên).
- Việc tiếp: chuyển mã forPhan từ nhánh `forPhan` vào `forPhan/` (thread forPhan); dựng `robPhan/` mới (thread robPhan). Sau khi chuyển xong, nhánh `forPhan` có thể xoá (người dùng xoá tay trên GitHub).

### 18/12/2026 (khoảng 11:00) — [forPhan] rà lỗi hiển thị và proxy nghiên cứu cho secPhan/forPhan
- Đã đặt `scale = scale.none` trong khai báo indicator của `forPhan v1.0.0`, để plot và đối tượng bám thang giá chart khi kéo nến theo chiều dọc. TradingView cần xoá/thêm lại script sau thay đổi khai báo hiển thị.
- Proxy nghiên cứu đã sửa: nền `sqBase` tính cuốn chiếu theo từng mẫu, `ta.linreg(..., 20, 0)` dùng giá trị hồi quy cuối thay vì slope, và đo nhịp mạnh theo đúng hướng. Thêm test proxy; kết quả vẫn gắn nhãn `PROXY`, không mở release gate.
- Sau sửa, walk-forward proxy BTCUSDT/ETHUSDT 45m vẫn không cho một chế độ nhất quán và OOS còn âm ở context hiện có; không đổi mặc định.

### 18/12/2026 10:54 — [forPhan] CLAUDE.md của forPhan: quy tắc dữ liệu, bỏ robPhan
- Người dùng (thread robPhan): bỏ hẳn robPhan (nhánh `robPhan` đã xoá 10:47); quy tắc dữ liệu «đủ 5 loại, Việt Nam sau cùng» như secPhan («secPhan đã có rồi mà»), sửa cả forPhan.
- Sửa CLAUDE.md: thay «Chỉ lấy và lưu dữ liệu Việt Nam» bằng đủ 5 loại theo thứ tự Ngoại tệ/CFD → Vàng/bạc → Crypto → Cổ phiếu Mỹ + Chỉ số → Cổ phiếu VN sau cùng; bỏ robPhan; bản lưu luu-tru-v1/v2/v3 là tag (không còn nhánh). Không đổi mã forPhan.


### 18/12/2026 10:41 — bỏ hẳn robPhan
- Người dùng: «giờ bỏ hết robPhan», chọn «Xoá hẳn nhánh robPhan». Trước đó cùng sáng: làm lại nhánh robPhan thành robPhan 1.0.0 theo tín hiệu secPhan 2.1.0 (PR #53, #54); kho riêng phucduckhanh/robPhan trùng nhánh cũ 06cb91d, người dùng tự xoá.
- Proxy không cho Claude xoá nhánh: người dùng tự xoá trên GitHub (Branches → robPhan → xoá). Đã bỏ các dòng nhắc robPhan trong CLAUDE.md. Dự án robot MT5 dừng; mã MT5 cũ còn ở tag luu-tru-v3 / luu-tru-v1.

### 18/12/2026 10:31–10:40 — bỏ quy tắc «chỉ dữ liệu Việt Nam»
- Người dùng (thread robPhan) 10:31: «Sửa lại, việt nam là sau cùng, đủ 5 nhóm theo thứ tự đã thống nhất»; 10:40: «sửa lại quy tắc chỉ vn, xem lại secPhan».
- Quy tắc dữ liệu từ nay: đủ 5 loại mã theo thứ tự đã thống nhất 16/12 22:11 — Ngoại tệ/CFD → Vàng/bạc → Crypto → Cổ phiếu Mỹ + Chỉ số → Cổ phiếu VN sau cùng. Bỏ quy tắc 11/12 «chỉ lấy và lưu dữ liệu Việt Nam» (mục 95 bảng ghi chú).
- Rà main: sửa CLAUDE.md (dòng quy tắc dữ liệu), Phần 1 «Nguyên tắc làm việc» của nhật ký này, ghi chú trong KET-QUA-TV-DOT7.md. Các mục cũ (bảng ghi chú mục 95, ghi chú 16/12) giữ nguyên làm lịch sử. Pine không có quy tắc này, không đổi.

### 18/12/2026 — rà secPhan 2.1.1 và forPhan sau phản ánh lỗi kéo chart

- Lỗi hiển thị: khi kéo nến theo chiều dọc, bản chỉ báo có thể không bám cùng thang giá. Đã đặt rõ `scale = scale.none` trong `indicator()` của cả `secPhan v2.1.1` và `forPhan v1.0.0`, để các plot/đối tượng dùng thang giá hiện hữu của chart. TradingView yêu cầu xoá và thêm lại script khi thay đổi khai báo hiển thị; phải kiểm lại trên chart sau khi cập nhật.
- Lỗi tương thích Pine v6: `secPhan` còn truyền biểu thức điều kiện vào `calc_bars_count`; đã đổi sang `calc_bars_count = heavyBars`, giữ việc bật/tắt LTF ở điều kiện request, không đổi tín hiệu.
- Đối soát: thêm ba plot ẩn `secPhan export event code/price/time`, gồm thời điểm TP từ nến con, để xuất CSV thật và so sánh bar-by-bar với forPhan.
- Lỗi nghiên cứu: proxy forPhan trước đây dùng một `sqBase` cố định cho toàn cửa sổ và dùng slope thay vì giá trị cuối của `ta.linreg(..., 20, 0)`. Đã sửa nền cuốn chiếu theo từng mẫu, hồi quy đúng điểm cuối, recall nhịp mạnh theo đúng hướng và thêm test; proxy vẫn chỉ là `PROXY`, không mở release gate.
- Kết quả proxy sau sửa trên BTCUSDT/ETHUSDT 45m: lựa chọn walk-forward vẫn không đồng nhất và OOS vẫn âm ở các context hiện có; không đổi chế độ mặc định, không gọi là tối ưu.
- Điểm chưa đổi có chủ ý: hồ sơ Supertrend theo loại của đợt 9 hiện giữ thoát theo khung xem; chưa thay bằng quy tắc thoát mã → loại của đợt 6–7 cho tới khi có đo cuốn chiếu ngoài mẫu cùng điều kiện.

### 18/12/2026 10:16–10:30 — «Rà lại 1 lượt» → «triển khai làm tất cả»: bản 2.1.1 [hiển thị]

- 10:16 rà: main sạch, test 51/51, build --require-native qua, CI xanh. Nêu 5 điểm: (1) tooltip Cá nhân hoá chưa nói 2 ô theo loại; (2) README/HUONG-DAN còn ghi 2.0.0, thiếu đợt 8–9; (3) 2 ô theo loại thoát lệnh theo khung xem, đè quy tắc thoát theo mã của đợt 7; (4) chỗ trống token chỉ ~2.360; (5) nhánh `claude/dot8` còn sót.
- 10:20 người dùng: «nến mặc định hiện đang ở chính giữa màn hình, để lại mặc định theo tv» → lề phải chart về mặc định TV (10 nến, không theo %), lưu bố cục. Sửa «Đã ưng» 12b và Phần A.
- 10:20 «triển khai làm tất cả»: (1)(2) → **2.1.1 [hiển thị]** (nhánh `claude/v2.1.1`): tooltip Cá nhân hoá nêu «Theo loại (đợt 9): Mỹ + Chỉ số 4h 20/5; Crypto 45m 10/2,5; hai ô này thoát theo khung xem»; README, HUONG-DAN (tên script chung, bảng đợt 8–9, dòng 2.1.0/2.1.1, mục thoát lệnh nói rõ 2 ô theo loại thoát theo khung xem). Điều kiện BUY/SELL/SL/TP không đổi.
- (3) chưa đổi mã: đo cùng việc «đo lại cuốn chiếu 2 ô theo loại» (mục 07:37 (2)) — so thoát theo khung xem với quy tắc thoát theo mã đợt 7 trên các mã thuộc 2 ô đó. (4) ghi nhận: thêm chức năng mới phải rút chữ/gom hàm trước. (5) proxy không cho Claude xoá nhánh; người dùng xoá tay trên GitHub (Branches → claude/dot8 → xoá) nếu muốn — nhánh chỉ còn bản trùng đã gộp ở 2.1.0.
- Kiểm TV (Chrome người dùng, 10:23–10:25): mã nguồn theo commit (SHA256 khớp) dán đè script đã lưu → biên dịch, lưu bản 231, đổi tên «secPhan 2.1.1»; chart XAUUSD 15m hiện «secPhan v2.1.1», bảng và bản quyền đúng; lưu bố cục. Không Publish.
- Hướng dẫn/PDF: đã hỏi người dùng (thẻ chọn 10:21) trước khi sinh PDF 2.1.1.

### 18/12/2026 07:37 — «Đồng ý, ghi vào nhật ký»: chốt 3 việc chờ (CHƯA LÀM)

- Người dùng đồng ý cả 3 việc ở mục 07:35: (1) ô hàng Xu hướng tự co theo cỡ chữ khi độ rộng tự động [hiển thị]; (2) đo lại cuốn chiếu 2 ô Supertrend theo loại của 2.1.0 khi có dữ liệu mới; (3) nghiên cứu tiếp EMA200/ADX chỉ hiển thị bối cảnh (không chặn tín hiệu) và thoát/TP theo loại.
- Thứ tự đề xuất: (1) → bản 2.1.1; (2) và (3) đo TV trên Chrome của người dùng (tránh trùng phiên). Làm khi người dùng nói «làm»; khi xây bản mới hỏi có làm hướng dẫn/PDF không.

### 18/12/2026 07:35 — «ghi chú lại»

- Cập nhật Phần A: trạng thái 2.1.0, script TV «secPhan 2.1.0» bản 230, cảnh báo 1 phiên TV; «Đã ưng» thêm 12b (lề phải 50%, bảng chữ Nhỏ/rộng 30%).
- **Chờ (người dùng đồng ý 07:37, chưa làm):** (1) ô hàng Xu hướng tự co theo cỡ chữ khi «Độ rộng các bảng» = 0 (nay cố định 5,5%/ô nên khung không nhỏ theo chữ); (2) đo lại cuốn chiếu 2 ô Supertrend theo loại của 2.1.0 khi có dữ liệu mới; (3) hướng nghiên cứu tiếp: EMA200/ADX chỉ hiển thị bối cảnh, hoặc thoát/TP theo loại.
- Luật đang giữ: hướng dẫn/PDF hỏi khi xây bản mới; PR của Claude tự gộp khi CI xanh.

### 18/12/2026 07:28 — «sửa luôn»: lề phải chart theo %

- 07:29 «khung thông tin nhỏ hơn một chút»: cài đặt chỉ báo trên chart «Cỡ chữ các bảng» Vừa → **Nhỏ** (không sửa mã); 07:30 «khung nhỏ theo chứ» → «Độ rộng các bảng» 0 (tự động) → **30%** vì ở chế độ tự động hàng Xu hướng có độ rộng cố định 5,5%/ô nên khung không co theo chữ (25% thì cắt chữ). Đã lưu bố cục. Có thể sửa mã sau: ô Xu hướng tự động co theo cỡ chữ.
- Chart TV (Chrome): lề phải đổi từ cố định 200 nến sang **50% bề rộng** → nến cuối luôn ở giữa ở mọi mức zoom (thay cách «margin 200 bars» 13/12). Đã lưu bố cục, tải lại vẫn giữ; secPhan v2.1.0 bám đúng nến.

### 18/12/2026 07:21–07:27 — chart Chrome «lệch nến»; «dán giúp» → script TV «secPhan 2.1.0»

- Người dùng báo trên Chrome: chỉ báo lệch, không chạy theo nến, không biến động trong nến. Nguyên nhân: 07:09–07:22 Claude mở TV ở trình duyệt riêng để kiểm 2.1.0 → TV chỉ 1 phiên/tài khoản nên Chrome mất dữ liệu trực tiếp. Đã đóng phiên đó; kiểm trên Chrome: kéo thang giá, nhãn/vùng SL/TP bám đúng giá. Lề phải chart cố định 200 nến (nến cuối sát mép trái khi nến to) — chưa đổi, chờ người dùng.
- «dán giúp»: mở script đã lưu «secPhan 2.0.0» qua nút Source code trên Chrome, dán mã main 2.1.0 (SHA256 3a649694… khớp sau đổi CRLF→LF), Save → **bản 230**, Rename → **«secPhan 2.1.0»**; chart XAUUSD 15m chạy v2.1.0 không lỗi; đặt lại khung nhìn, lưu bố cục. Không Publish. Bản 2.0.0 còn ở bản 229 trong lịch sử script.

### 18/12/2026 07:16 — «mặc định gộp»

- Luật mới: PR của Claude tự gộp vào main khi kiểm tra (CI) xanh, không cần chờ người dùng nói «gộp». Gộp PR 48 (2.1.0, gồm đợt 8–9) → Release v2.1.0; PR 47 đóng vì đã nằm trong PR 48. Dán đè script TV vẫn chờ người dùng.

### 18/12/2026 07:11 — luật hướng dẫn: hỏi khi xây bản mới

- Người dùng: «việc xây dựng hướng dẫn sẽ hỏi khi xây bản mới, không tự phải làm mặc định». Đã sửa «Đã ưng» 15c (Phần A) và dòng trạng thái Phần A. Luật cũ 17/12 13:33 (mỗi bản kèm PDF) không còn là mặc định.

### 18/12/2026 07:07 — chọn «Đổi 2 ô, giữ 10/3 còn lại» → làm 2.1.0 (nhánh claude/v2.1.0-st)

- Pine: Cá nhân hoá thêm Supertrend theo loại × khung (Mỹ + Chỉ số 4h 20/5, Crypto 45m 10/2,5) sau 4 hồ sơ theo mã; ô này thoát theo khung xem (đúng cách đo đợt 9). Số bản 2.1.0, LICH-SU, LOGIC, README, test 51/51.
- Biên dịch TV (Untitled, đệm 400 dòng): ~97.890/100.256 token (chừa ~2.360).

### 18/12/2026 00:24–00:40 — ĐÃ ĐO đợt 9 (tham số Supertrend)

- 17 lượt, 0 lỗi; chi tiết docs/KET-QUA-TV-DOT9.md, số liệu nghien-cuu/ket-qua/dot9/tong_hop.txt.
- Theo luật khoá trước, đạt rõ: Mỹ + Chỉ số 4h → 20/5, Crypto 45m → 10/2,5; sát ngưỡng: Vàng/bạc 45m 7/3, Mỹ 45m 7/5 (vẫn lỗ). 13 ô còn lại giữ 10/3; bộ tốt nhất quá khứ thường tụt ở nửa sau.
- Đề xuất chờ chốt: chỉ đổi 2 ô đạt rõ, giữ 10/3 còn lại, đo lại cuốn chiếu trước khi phát hành. Chưa sửa Pine. Chart trả về XAUUSD 15m, đã gỡ script đo.

### 18/12/2026 00:22 — «Nghiên cứu tối ưu nhất» → đợt 9: lưới tham số Supertrend theo loại × khung, chọn NGOÀI MẪU

- Lý do chọn: đợt 3–8 đã đo phần thoát, mô hình, bộ lọc vào; tham số Supertrend (lõi tín hiệu) mới chỉ có 4 hồ sơ cá nhân hoá theo mã, mặc định vẫn 10/3 cho mọi loại. Đợt 8 cho thấy 10/4, 14/2 lệch rõ theo loại (Mỹ 4h, VN 1D, Crypto 45m).
- Lưới: chu kỳ ATR 7/10/14/20 × hệ số 1,5/2/2,5/3/3,5/4/5 = 28 bộ; cơ sở 10/3. Cùng 40 mã × 15m/45m/4h/1D, 5.000 nến, vào/ra theo Supertrend đảo (như đợt 8). Script nghien-cuu/dot9/tradingview_dot9.pine (sinh bởi tao_dot9.py).
- Luật khoá trước khi đo: mỗi loại × khung, chọn bộ có hệ số lời/lỗ gộp cao nhất ở NỬA 1 (mỗi bộ cần ≥ 15 lệnh/mã trung bình ở nửa 1); nhận bộ đó chỉ khi ở NỬA 2 (ngoài mẫu) nó hơn 10/3 cả hệ số lời/lỗ gộp lẫn tổng % gộp VÀ tổng % tốt hơn ở ≥ 2/3 số mã. Không đạt → giữ 10/3. Chưa sửa Pine.

### 18/12/2026 00:21 — «Chốt lại»: chốt kết quả đợt 8

- Người dùng chốt: giữ phần VÀO của secPhan như 2.0.0, không thêm bộ lọc ADX/EMA200/RSI/CCI/Stoch/điểm E/khối lượng/Choppiness, không đổi tham số Supertrend. Không đổi Pine, không đổi số phiên bản. Ghi vào Phần 1.

### 18/12/2026 00:10–00:19 — người dùng chọn «Đo ngay, ngắt phiên Chrome» → ĐÃ ĐO đợt 8

- Đo trên TV (built-in browser, Untitled script, không Save/Publish): 19 lượt, 140 mã×khung, 0 lỗi. Chi tiết: docs/KET-QUA-TV-DOT8.md, số liệu nghien-cuu/ket-qua/dot8/tong_hop.txt.
- Kết quả: chỉ 10/190 phép thử đạt luật khoá trước (≈ mức may rủi), rải rác không thành quy luật. RSI/CCI/Stoch/Choppiness gần như trùng cơ sở; ADX/EMA200 bỏ ~½ lệnh và mất nhịp dài.
- Đề xuất: giữ phần VÀO như 2.0.0. Chưa sửa secPhan.pine.
- Sau đo: gỡ script đo, chart trả về OANDA:XAUUSD 15m chỉ còn «secPhan v2.0.0»; script đã lưu «secPhan 2.0.0» không bị ghi đè.

### 18/12/2026 00:07 — «Nghiên cứu nguyên tắc và phân tích để tìm ra phương án tối ưu hơn» → đợt 8 (bộ lọc VÀO lệnh), CHƯA ĐO

- Rà đợt 3–7: đợt 4–7 tối ưu phần THOÁT; phần VÀO vẫn là Supertrend đảo (lệnh dương 30–45%, lời dựa vào vài nhịp dài). Đợt 3: RSI/CCI/Stoch… dùng để bắt ĐẢO CHIỀU ≈ 50% (không có lợi thế), hội tụ ≥ 3 công cụ hiếm.
- Giả thuyết đợt 8: dùng chúng làm bộ lọc THUẬN xu hướng tại lúc Supertrend đảo (vào khi cùng chiều, không thì đứng ngoài tới lần đảo sau), mỗi lần đổi một yếu tố, so với cơ sở K (thoát theo khung xem): ADX>20, giá cùng phía EMA200, RSI>50, CCI>0, Stoch>50, RSI+CCI+Stoch cùng chiều (điểm E), KL ≥ MA20, Choppiness<61,8, Supertrend 10/4, 14/2.
- Quy tắc chọn khoá trước khi đo: thắng khi tổng % và hệ số lời/lỗ tốt hơn cơ sở ở ≥ 2/3 số mã của loại × khung VÀ cùng chiều ở cả hai nửa thời gian; mã cần ≥ 30 lệnh cơ sở.
- Script: nghien-cuu/dot8/tradingview_dot8.pine (8 mã/lượt qua request.security, kết quả đọc từ runtime.error, không lưu từng lệnh). 40 mã đợt 7 × 15m/45m/4h/1D, tới 5000 nến.
- Chưa đo: TradingView đang mở trên Chrome của người dùng (TV chỉ cho 1 phiên/tài khoản; kết nối sẽ ngắt phiên của người dùng) → hỏi người dùng thời điểm đo.

### 17/12/2026 17:46–17:48 — «bạn làm»: dán bản rút gọn chữ vào script TV, giữ tên «secPhan 2.0.0»

- PR45 đã gộp (main 25d1e01, workflow xanh, Release v2.0.0 giữ nguyên, không ghi đè).
- TV: mở script đã lưu «secPhan 2.0.0» (bản 228) qua nút Source code của chart, dán mã main (SHA256 7c413fd6… khớp sau khi đổi CRLF→LF), Save → **bản 229**; chart OANDA:XAUUSD 15m tự chạy bản 229, tính xong không lỗi; cài đặt chart giữ nguyên; đã lưu bố cục. Không Publish. Bản trước khi rút gọn chữ còn ở bản 228 trong lịch sử script TV.

### 17/12/2026 17:16–17:45 — project mới; «triển khai tiếp»: rút gọn chữ lấy chỗ trống token (nhánh claude/nen-token-chu, CHƯA phát hành)

- Người dùng mở project mới, hỏi «token là của cái nào» → giới hạn token biên dịch Pine của TradingView (100.256), không phải token Claude.
- «triển khai tiếp cho secPhan» → làm mục 1 đề xuất: lấy chỗ trống token. Đo thật bằng trình biên dịch TV (Untitled script riêng, chèn thêm khối đệm biết trước số token để TV báo tổng, không đụng script đã lưu, gỡ bản thử khỏi chart): **2.0.0 = ~100.145/100.256** (chừa ~110). Mô-đun mô hình giá + nến ≈ 10.200 token; chữ tooltip/hướng dẫn tốn nhiều hơn tưởng (chuỗi của f_explain dùng ở nhiều chỗ).
- Người dùng chọn «Rút gọn chữ tooltip/hướng dẫn» (không bỏ mô hình nến). ĐÃ LÀM [hiển thị]: rút gọn tooltip menu, chú thích bảng (f_explain, Lệnh, Trạng thái, Tín hiệu), bảng hướng dẫn 4 trang; chi tiết bỏ ra đã có ở HUONG-DAN.md (thêm danh sách mô hình «Theo loại»). So mã: bỏ hết chuỗi thì giống hệt main → không đổi tín hiệu/SL/TP/vẽ.
- Kết quả đo TV: **~94.765/100.256 (chừa ~5.490 token)**; biên dịch và chạy được trên XAUUSD 15m (bản thử, đã gỡ). 51/51 test đạt.
- 17:33 người dùng: «giữ 2.0.0 đã» → không đổi số bản, chưa phát hành, chưa dán đè script TV. Khi phát hành: sinh lại PDF, kiểm «Đã ưng» trên chart, dán đè script «secPhan 2.0.0».

### 17/12/2026 17:08 — người dùng xoá project Claude này

- Trước khi xoá: mọi thứ đã ở GitHub (main, nhánh forPhan/robPhan, tag lưu trữ, Release). Chép thêm tick VN ngày 17/12 (DỞ DANG, lịch thu đã tắt 16:27) vào du-lieu-vn/tick/2026-12-17. Bộ nhớ project đã tóm trong Phần 0 và Phần A của nhật ký này. Mở project mới: thêm kho phucduckhanh/secPhan, đọc CLAUDE.md và docs/NHAT-KY.md.

### 17/12/2026 17:00–17:03 — gọn danh mục nhánh: ĐÃ XONG (người dùng chạy Terminal 17:03)

- Kiểm GitHub: kho còn đúng 3 nhánh main, forPhan, robPhan; tag `luu-tru-v1` a344ff8, `luu-tru-v2` d943788, `luu-tru-v3` 53a2c94 đúng đầu các nhánh cũ. CLAUDE.md sửa: bản lưu là tag.

- Người dùng: chỉ để 3 nhánh main (secPhan), forPhan, robPhan; các bản lưu trữ gộp lại. Cách: đổi nhánh `luu-tru-v1/v2/v3` thành tag cùng tên (tag giữ đủ lịch sử, như `luu-tru-tv-v2`, `luu-tru-wip-350` trước đây). Claude không đẩy tag được (403, auto mode chặn) → người dùng chạy Terminal.
- Lần 1 chạy nhầm trong thư mục robPhan → xoá 3 nhánh luu-tru ở kho robPhan CŨ (kho secPhan không đổi). Kho robPhan cũ chỉ còn main 06cb91d = nhánh `robPhan` của secPhan, không tag/Release → người dùng 17:03 «robPhan xoá hết cũng được» (xoá kho cũ ở GitHub Settings, người dùng tự làm).
- Lệnh chạy lại (đúng kho, chạy ở đâu cũng được): `cd /tmp && rm -rf luu-tru-tam && git init -q luu-tru-tam && cd luu-tru-tam && git fetch https://github.com/phucduckhanh/secPhan.git refs/heads/luu-tru-v1:refs/tags/luu-tru-v1 refs/heads/luu-tru-v2:refs/tags/luu-tru-v2 refs/heads/luu-tru-v3:refs/tags/luu-tru-v3 && git push https://github.com/phucduckhanh/secPhan.git refs/tags/luu-tru-v1 refs/tags/luu-tru-v2 refs/tags/luu-tru-v3 && git push https://github.com/phucduckhanh/secPhan.git --delete refs/heads/luu-tru-v1 refs/heads/luu-tru-v2 refs/heads/luu-tru-v3`. Xong thì sửa CLAUDE.md (bản lưu là tag, không phải nhánh).

### 17/12/2026 16:49–17:05 — «Làm» góp ý bảng 14:11, GIỮ SỐ 2.0.0

- Người dùng 16:49 «vẫn chưa sửa mấy note à» (= làm góp ý 14:11 ngay); 16:49 «vẫn lưu 2.0.0 nhé»; 16:51 «sửa xong lưu ver 2.0.0» → **không đổi số thành 2.0.1**: cập nhật đè 2.0.0 trên main và script TV «secPhan 2.0.0». Bản 2.0.0 sáng (trước khi sửa bảng) còn nguyên ở nhánh `luu-tru-v2`, tag/Release `v2.0.0` và bản 225 trong lịch sử script TV.
- ĐÃ LÀM [hiển thị], không đổi tín hiệu/SL/TP/thoát:
  1. Bỏ dòng **Nguồn** (sàn:mã + loại volume vào tooltip dòng Loại và tiêu đề). «Supertrend nguồn» → **Supertrend**, giá trị gọn «↑ TĂNG · 3665.914».
  2. **Tín hiệu 2 dòng**: «15m · thoát 5m» / «theo mã: nhỏ hơn 1 bậc +6.5% · khung xem +0.2%».
  3. **Xu hướng 7 ô** (1m/5m/15m/45m/4h/1D bật, 1W tắt); số cột bảng = số ô đang bật nên không còn ô trống/ô giãn do gộp nhầm (lỗi cũ: ô cuối gộp với các cột trống); ô rộng cố định 5,5% khi độ rộng bảng tự động.
  4. **Giờ sàn → giờ VN**: «16:55 VN · đang mở phiên» / «nghỉ phiên»; giờ gốc sàn trong tooltip.
  5. **Lịch phiên theo giờ VN, tự đổi giờ hè Mỹ**: Vàng «Mở 06:05 → 04:59 hôm sau / T2–T7 (giờ VN) · nghỉ ~1 giờ/ngày»; Ngoại tệ «Mở 05:05 → 04:59 hôm sau … nghỉ ~6 phút/ngày»; Mỹ «Mở 21:30 → 04:00 hôm sau / phiên T2–T6 (giờ VN)»; Crypto «Mở cả tuần 24/7»; VN «T2–T6 · sáng 09:00–11:30 / chiều 13:00–14:45».
  6. **Giờ biến động**: dòng 2 «lúc này bằng 91% mức trung bình ngày» (thay «giờ này 0.9×»), cam khi ≥130%.
- Kiểm trên chart TV (XAUUSD 15m, script «secPhan 2.0.0» bản 226–228): biên dịch được, bảng đúng như trên. «Đã ưng» 1, 3, 4, 5, 6, 7 đạt trên bảng; phần vẽ (8–12) không đổi mã.
- Sửa CLAUDE.md: script TV đã lưu nay là «secPhan 2.0.0» (không còn bitPhan).

### 17/12/2026 16:42 — 3 dự án trong một kho, chạy độc lập; lưu 2.0.0

- Người dùng: «Vậy là secPhan sẽ có 3 bản phải không» / «chạy độc lập hay có liên quan» / «hoàn thiện nốt những gì còn dở phía trên và lưu 2.0.0».
- Kho secPhan: `main` = secPhan (Release tag `vX.Y.Z`); `forPhan` = dự án forPhan bắt đầu từ secPhan 2.0.0 (tag `forPhan-vX.Y.Z`); `robPhan` = robot MT5, lịch sử riêng (tag `robPhan-vX.Y.Z`). Chạy độc lập: sửa nhánh này không đổi nhánh kia; muốn mang sửa lỗi sang thì chép/gộp chọn lọc.
- ĐÃ LÀM: dong-bo.yml chỉ chạy trên main và claude/** (trước chạy mọi nhánh); phat-hanh.yml vốn chỉ chạy trên main; quy ước nhánh/tag ghi vào CLAUDE.md; nhánh lưu `luu-tru-v2` = trạng thái kho bản 2.0.0 (cùng Release v2.0.0 + PDF).
- (16:49–17:05 đã làm góp ý 14:11, giữ số 2.0.0 — xem mục trên.)

### 17/12/2026 16:38–16:41 — dọn nhánh; robPhan thành nhánh của secPhan

- Người dùng mở nhánh `forPhan` (để xây forPhan) → đã đưa lên ngang main (2.0.0).
- Nhánh `claude/project-thread-6fqrt8` (nến ngày VN 11/12, main đã có bản mới hơn) → người dùng xoá bằng Terminal.
- «xoá robPhan là như thế nào? Có thể đưa thành 1 nhánh của secPhan không?» → người dùng chép kho robPhan vào nhánh `robPhan` (06cb91d, 8 commit, lịch sử riêng không chung gốc với main; workflow build MT5 chỉ chạy tay). Kho GitHub robPhan riêng vẫn còn: chỉ xoá sau khi kiểm đủ (Release .ex5, issue, cài đặt); khuyên Archive trước vì xoá kho không hoàn tác.
- Kho còn các nhánh: main, forPhan, luu-tru-v1, luu-tru-v3, robPhan. CLAUDE.md, README cập nhật «robot ở nhánh robPhan».

### 17/12/2026 16:33 — lưu ghi chú robPhan vào nhật ký (trước khi xoá project)

- Người dùng hỏi xoá project được chưa; mở project mới đọc GitHub làm tiếp được (CLAUDE.md → NHAT-KY). Tệp `robPhan-ghi-chu.md` chỉ có ở thư mục project → người dùng «lưu vào nhật ký». Nguyên văn tệp (ghi 11/12/2026, việc thuộc robot MT5, kho phucduckhanh/robPhan; secPhan không vốn/phí/lợi nhuận tiền):

> 1. **Lịch "Lọc danh sách mã" 6:04 sáng hằng ngày** (CRON_TZ=Asia/Ho_Chi_Minh 4 6 * * *). Không đặt ở secPhan vì tiêu chí lọc là "cộng R sau phí ở 3 mốc toàn kỳ / 2 năm / 6 tháng". Nội dung lịch: secPhan docs/LICH.md mục 2. Xếp theo R sau phí 6 tháng, bằng nhau thì theo 2 năm (người dùng chưa xác nhận). Bước cập nhật danh sách theo dõi TradingView phần "secPhan chọn" cần Chrome trên Mac. Dữ liệu CP VN dùng chung: /mnt/project-files/secphan/du-lieu-vn (lịch "Thu dữ liệu VN cuối phiên" 15:10 T2–T6 vẫn chạy ở secPhan).
> 2. **Chuyển từ kho secPhan sang robPhan** khi secPhan làm bản 1.0.0: thư mục `mt5/` (robot v3.5.0), `kiem-thu/` (s1–s78, có phí), phần lợi nhuận của `docs/NGHIEN-CUU.md`, workflow build MT5 (`.github/workflows/build-mt5.yml`). Bản cũ của secPhan sẽ cất ở nhánh `luu-tru-v3`. Release/tag cũ v1.0.0–v3.5.0 (có tệp .ex5) sẽ bị xoá khỏi secPhan; bản .ex5 cũ còn ở OneDrive > Claude > secPhan.
> 3. **Danh sách chờ cho robot** (bảng ghi chú mục 72): SL 2,5 ATR cả 3 mã cần kiểm theo năm; vàng vào sớm khi có nến nhấn chìm/búa + khối lượng > 1,5–2 lần MA20 + cùng quy chiếu; xem lại phân bổ 50/30/20 (BTC nhạy mốc nến 45'); so robot với TradingView trên demo Pepperstone; mục 52 (lệnh con), 56 (ETH 15') chờ quyết.
> 4. **Quản lý vốn, margin, tối đa hoá lợi nhuận tiền** (người dùng 14:32): yêu cầu chốt lời "bảo toàn và phát triển vốn, tối đa hoá lợi nhuận", tỷ lệ margin theo loại mã (CP VN 1:1, vàng/crypto 1:100, chỉnh được). Người dùng chọn: secPhan chỉ làm phần kỹ thuật (chốt theo % khối lượng tại mức giá kỹ thuật, ô đòn bẩy chỉ để xem ký quỹ %). Phần tính khối lượng theo vốn, lãi/lỗ tiền, tối ưu theo lợi nhuận sau phí làm ở robPhan.
> 5. **Đối chiếu khi secPhan 1.0.0 xong**: robot nên build theo logic tín hiệu và cách chốt lời của secPhan 1.0.0 (bảng ghi chú mục 77–83), rồi mới thêm phần vốn/phí riêng của robot.

- Trạng thái sau đó (17/12): lịch «Lọc danh sách mã» không đặt ở secPhan; lịch «Thu dữ liệu VN» đã tắt 16:27; mt5/ đã bỏ khỏi main (còn ở nhánh luu-tru-v3); Release/tag cũ v1.0.0–v3.5.0 GIỮ NGUYÊN (người dùng đổi ý 11/12 mục 99, không xoá).

### 17/12/2026 16:25 — TẠM DỪNG thu dữ liệu VN cuối phiên

- Người dùng hỏi mục đích lịch «Thu dữ liệu VN cuối phiên». Trả lời: lịch chạy 15:10 thứ Hai–thứ Sáu, thu nến 1' và nến ngày (26 mã + VNINDEX, VN30, VN30F1M) cho các script `nghien-cuu/` chấm khung. Lịch cũng lưu khớp lệnh từng giao dịch, nước ngoài mua/bán, room và sổ lệnh cuối phiên, là những thứ TV không cho tải và nguồn miễn phí chỉ giữ vài ngày. Dữ liệu đẩy lên `du-lieu-vn/` để máy nào cũng dùng được.
- Người dùng: «tạm thời ghi chú lại nhật ký», «chưa thu dữ liệu giai đoạn này», «Dữ liệu Việt Nam khó chứ dữ liệu khác trên TV có mà».
- Đã làm: dừng lượt thu 17/12 giữa chừng, không đẩy gì lên kho (`du-lieu-vn/` trên main vẫn tới phiên 16/12). Thư mục dự án còn `tick/2026-12-17/` dở dang (6 mã), để nguyên. Lịch chạy hằng ngày đã tạm tắt, chưa xoá. Script `thu_vn.py` và `tai_ngay.py` giữ nguyên ở thư mục dự án.
- Giai đoạn này kiểm nghiệm bằng dữ liệu có sẵn trên TV. Muốn thu lại thì bật lịch là chạy tiếp.

### 17/12/2026 14:11 — góp ý bảng thông tin (CHƯA LÀM, chờ «làm»; 16:24 «tiếp tục» = phát hành nốt 2.0.0)

- Nguyên văn: «Bảng thông báo sửa Supertrend, không có nguồn để ngắn gọn. Trình bày lại thông tin ngắn gọn, Tín hiệu có thể chia thành 2 dòng nếu dài quá, Xu hướng đang để khoảng cách chưa đều giữa các khung, có thể thêm các khung giờ dài hơn để nhìn tổng quan, Giờ sàn nên chuyển qua giờ VN, lịch phiên ghi dễ hiểu hơn, giờ biến động có chỗ "giờ này 1.0x" khó hiểu.»
- Đề xuất cho **2.0.1 [hiển thị]** (không đổi tín hiệu):
  1. Bỏ dòng «Nguồn» (mã đã ở tiêu đề, sàn:mã vào tooltip tiêu đề); «Supertrend nguồn» → «Supertrend», giá trị gọn «↑ TĂNG · 3665.914».
  2. Tín hiệu tách 2 dòng trong ô: «15m · thoát 5m» / «theo mã: nhỏ hơn 1 bậc +6.5% · khung xem +0.2%».
  3. Xu hướng: các ô khung rộng đều nhau; thêm khung dài để nhìn tổng quan: 7 ô 1m/5m/15m/45m/4h/1D/1W, mặc định bật 1m/5m/15m/45m/4h/1D, 1W tắt (mỗi ô một lần nạp dữ liệu, cần kiểm giới hạn thời gian và token gói Basic).
  4. Giờ sàn → giờ VN: «16:25 VN · đang mở phiên» (giờ sàn gốc trong tooltip).
  5. Lịch phiên theo giờ VN, câu dễ hiểu, vd Vàng: «Mở 05:05 → 03:59 hôm sau (T2–T7 giờ VN), nghỉ ~1 giờ mỗi ngày».
  6. Giờ biến động: thay «giờ này 0.9×» bằng «lúc này bằng 90% mức trung bình ngày» (hoặc «sôi động hơn TB 30%»).
- Thêm vào danh sách «Đã ưng» khi làm xong: không dòng Nguồn; giờ hiển thị theo giờ VN.

### 17/12/2026 13:33–16:30 — «Làm»: secPhan 2.0.0 ĐÃ LÀM

- Đợt 7 đo TV (272 lượt, 40 mã × 15m/45m/4h/1D, 0 lỗi): docs/KET-QUA-TV-DOT7.md. Mặc định thoát **Theo mã → loại**: 56 cặp mã × khung đủ mẫu (≥30 lệnh, thắng cả hai nửa) dùng kết quả riêng; còn lại theo loại × khung (Ngoại tệ mọi khung nhỏ hơn 1 bậc; Vàng/bạc, Mỹ, VN ≤15m nhỏ hơn 1 bậc, khác theo khung xem; Crypto 45m–4h nhỏ hơn 1 bậc, khác theo khung xem). 1m cho thoát (Vàng/Mỹ) và thoát sớm VN: chưa thắng cả hai nửa → giữ Tắt (điểm D).
- Pine: «Supertrend» ghi đủ; «Nhóm mã» → «Loại mã»; ô Tham chiếu hiện lại; dòng Tín hiệu ghi «theo mã: đo …» / «theo loại …: x/y mã …». Vượt giới hạn token (106.801 > 100.256) → nén bảng quy tắc và rút chú thích (điểm B, không bỏ chức năng).
- Hướng dẫn đầy đủ docs/HUONG-DAN.md + docs/secPhan-huong-dan-2.0.0.pdf đính kèm Release v2.0.0.
- **Kiểm «Đã ưng» trên chart** (GBPUSD 15m, BTCUSDT 45m, FPT 1D, XAUUSD 15m): đạt 1–12, 15, 15b, 15c; chi tiết docs/CHAT-LUONG-2.0.0.md. So mã với 1.10.0: không đổi điều kiện BUY/SELL/SL/TP.
- TV: script đã lưu nay «secPhan 2.0.0» (bản 225), chart OANDA:XAUUSD 15m chạy v2.0.0, «Hiện lịch sử» bật, bố cục đã lưu; đã gỡ script đo đợt 6. Không Publish.
- Điểm F: các ghi chú 14/12 «chưa làm» về bố cục Xu hướng/Tham chiếu và thoát sớm khi khung nhỏ cùng đảo đã gắn nhãn «ĐÃ LÀM (1.7.0–1.8.0)»; RSI/CCI/Stochastic gắn «Để sau 2.0.0 (điểm E)».

### 17/12/2026 13:33 — CHỐT phương án 2.0.0; hướng dẫn thành 1 file PDF phát hành cùng bản

- Người dùng: «Rà soát làm phương án tốt nhất, hướng dẫn xây thành 1 file pdf phát hành cùng bản».
- Chốt theo đề xuất 13:26 (phương án tốt nhất): A đợt 7 đo thêm mã từng loại (≥30 lệnh, cùng chiều 2 nửa thời gian; VN sau cùng), mặc định thoát mã → loại; B thiếu token thì rút gọn tooltip, không bỏ chức năng; C hướng dẫn đầy đủ + bảng hướng dẫn trên chart 4 trang tóm tắt khớp nội dung; D đo lại 1m thoát Vàng/Mỹ và thoát sớm CP VN trong đợt 7, chỉ đổi nếu vượt; E phối hợp nhiều chỉ báo để sau 2.0.0; F sửa nhãn các ghi chú 14/12 đã làm thành «ĐÃ LÀM».
- Hướng dẫn: nguồn docs/HUONG-DAN.md → sinh **1 file PDF** (`secPhan-huong-dan-X.Y.Z.pdf`, tiếng Việt đủ dấu) đính kèm Release vX.Y.Z mỗi bản; PDF cũng lưu ở docs/ để đối chiếu. Mỗi bản sau cập nhật cùng nội dung sửa. Thêm vào danh sách «Đã ưng» và quy trình phát hành.
- Thứ tự khi «làm»: đợt 7 đo → sửa Pine → hướng dẫn + PDF → kiểm «Đã ưng» trên chart → phát hành v2.0.0 → cập nhật script TV.

### 17/12/2026 13:29–13:31 — CHỐT: mặc định thoát chỉ 2 bậc mã → loại (không có nhóm)

- 13:29 «Giải thích lại» (mã → nhóm → loại). 13:31 người dùng: «Không có nhóm, chỉ là loại mà đã từng chia ở 3.5.0».
- Chốt: mặc định khung thoát theo **mã** (đã đo riêng đủ mẫu trên TV) → nếu chưa có thì theo **loại** (5 loại như 3.5.0: Vàng/bạc, Crypto, Cổ phiếu Mỹ + Chỉ số, Cổ phiếu VN, Ngoại tệ/CFD/khác). KHÔNG chia nhóm/ngành con. Dòng Tín hiệu ghi «theo mã» hoặc «theo loại». Thay nội dung mục 13:11 và điểm A mục 13:26 (bỏ «nhóm»).

### 17/12/2026 13:26 — «Rà lại 1 lượt cuối xem có cần trao đổi thống nhất gì trước khi làm» (chờ trả lời)

Phạm vi 2.0.0 đã ghi: (1) Supertrend ghi đủ tên; (2) sửa ô Tham chiếu trống; (3) «Theo nhóm» thêm Crypto 1D theo khung xem + 15m nhỏ hơn 1 bậc; (4) dòng Tín hiệu ghi quy tắc đang áp dụng + số đo; (5) mặc định thoát theo bậc mã → nhóm → loại; (6) hướng dẫn đầy đủ; (7) tag v2.0.0.
Điểm cần người dùng chốt (đề xuất của Claude kèm theo):
- A. Mặc định riêng mã cần **đợt 7 đo thêm**: đề xuất mỗi loại 6–8 mã phổ biến × 15m/45m/4h/1D, mã chỉ có mặc định riêng khi ≥30 lệnh và kết quả cùng chiều ở cả 2 nửa thời gian; còn lại theo nhóm/loại. CP VN sau cùng.
- B. Pine sát trần 100.256 token: nếu thiếu chỗ thì rút gọn chữ tooltip (chi tiết chuyển sang docs/HUONG-DAN.md), không bỏ chức năng.
- C. Hướng dẫn: bản đầy đủ ở docs/HUONG-DAN.md; bảng hướng dẫn trên chart giữ 4 trang tóm tắt, khớp nội dung.
- D. Hai ý đợt 6 mẫu nhỏ (1m thoát cho Vàng/Mỹ, thoát sớm cho CP VN): đo lại trong đợt 7, chỉ đổi mặc định nếu vượt.
- E. Nghiên cứu phối hợp nhiều chỉ báo (RSI+CCI+Stochastic+khối lượng, ghi 14/12): đợt 3 đo từng công cụ ~50%, hội tụ ≥3 hiếm → để sau 2.0.0.
- F. Các ghi chú 14/12 «CHƯA LÀM» về bố cục Xu hướng/Tham chiếu, thoát sớm khi khung nhỏ cùng đảo đã làm ở 1.7.0–1.8.0 → sửa nhãn thành «ĐÃ LÀM» để khỏi nhầm.

### 17/12/2026 13:22–13:23 — người dùng đã xoá nhánh bằng Terminal

- Đã xoá 34 nhánh; tạo tag `luu-tru-tv-v2`, `luu-tru-wip-350` trước khi xoá `tv-v2`, `wip-350`. Kiểm lại trên GitHub: còn đúng `main`, `luu-tru-v1`, `luu-tru-v3`, `claude/project-thread-6fqrt8`.
- Để nhánh PR không tích lại: đề nghị người dùng bật «Automatically delete head branches» (Settings → General → Pull Requests). Chưa bật thì nhánh ghi chú này (claude/nhat-ky-1323) còn lại sau khi gộp.

### 17/12/2026 13:11 — mặc định thoát theo từng mã, nhóm, loại (CHƯA LÀM, chờ «làm»)

- Người dùng (về 2 tinh chỉnh «Theo nhóm» đợt 6): «Để mặc định theo từng mã, nhóm, loại cổ phiếu».
- (ĐÃ SỬA 13:31: bỏ bậc nhóm, chỉ mã → loại) Ghi cho 2.0.0: mặc định khung thoát chọn theo bậc **mã → nhóm/ngành → loại tài sản → khung xem**: mã đã đo đủ mẫu trên TV thì dùng kết quả riêng của mã; chưa đủ thì theo nhóm (vd nhóm ngành cổ phiếu); chưa có thì theo loại (Ngoại tệ/CFD, Vàng/bạc, Crypto, Mỹ + Chỉ số, CP VN), gồm 2 quy tắc đợt 6 (Crypto 1D theo khung xem; 15m nhỏ hơn 1 bậc). Dòng Tín hiệu ghi rõ đang theo bậc nào («riêng mã» / «theo nhóm» / «theo loại») + số đo (13:08).
- Cần đo thêm trên TV cho mặc định riêng mã/nhóm cổ phiếu (đợt 6 mới có 2–4 mã mỗi loại); ngưỡng đủ mẫu và cách chống khớp quá mức (chia đoạn thời gian) ghi trong hướng dẫn 2.0.0.

### 17/12/2026 13:09–13:10 — xoá nhánh cũ bằng Terminal; «dọn hết những gì không cần»

- 13:09 người dùng muốn lệnh Terminal để tự xoá nhánh (Claude bị 403). 13:10 «dọn hết những gì không cần».
- Kiểm: trong kho không còn tệp thừa (out/, __pycache__ không được theo dõi; tài liệu/script cũ đã vào luu-tru từ PR25). Chỉ còn nhánh: 33 nhánh làm việc đã gộp + `tv-v2`, `wip-350` (dự án cũ, nội dung riêng, không có ở nhánh/tag lưu trữ nào) → lệnh cho người dùng tạo tag `luu-tru-tv-v2`, `luu-tru-wip-350` trước rồi mới xoá. Danh sách + SHA ở docs/luu-tru/nhanh-cu-17-12-2026.md. Giữ main, luu-tru-v1, luu-tru-v3, claude/project-thread-6fqrt8.

### 17/12/2026 13:08 — đề xuất đợt 6 cũng hiện trên bảng thông tin, mặc định theo từng loại (CHƯA LÀM, chờ «làm»)

- Người dùng (trả lời về Crypto 1D thoát khung xem, 15m thoát nhỏ hơn 1 bậc): «Những cái này cũng thêm vào bảng thông tin, đo mặc định theo từng loại.»
- Ghi cho 2.0.0: (1) «Theo nhóm» thêm 2 quy tắc: Crypto ở 1D thoát theo khung xem; khung 15m thoát nhỏ hơn 1 bậc cho mọi nhóm; (2) dòng Tín hiệu trên bảng ghi rõ quy tắc đang áp dụng theo loại mã + khung và lý do, vd «15m · thoát 5m · theo nhóm (15m: mọi nhóm)», «1D · theo khung xem · theo nhóm (Crypto 1D)»; tooltip nêu số đo đợt 6 của loại đó; (3) mỗi mặc định theo loại đều dựa trên số đo TV theo nhóm (đợt 4, đợt 6), bảng mặc định theo nhóm × khung ghi trong hướng dẫn 2.0.0.

### 17/12/2026 13:05–13:06 — đánh số theo chuẩn GitHub; «kiểm tra lại kỹ, làm đâu ghi chú đó»

- 12:55 «Nguyên tắc đánh ver theo đúng github quy định» → thẻ chọn; 13:05 người dùng chọn **«2.0.0, tag v2.0.0»**: từ 2.0.0 đánh số SemVer MAJOR.MINOR.PATCH, Release/tag dạng `vX.Y.Z` (chuẩn GitHub). Tag cũ `secPhan-1.x` và `v1.0.0`–`v3.5.0` giữ nguyên. Đã sửa dòng quy tắc trong CLAUDE.md; đổi `TAG` trong .github/workflows/phat-hanh.yml làm cùng lượt 2.0.0 (chờ «làm»).
- Lưu ý trùng tag cũ: kho đã có tag `v2.4.0`, `v3.2.0`, `v3.2.1`, `v3.3.0`, `v3.4.0`, `v3.4.1`, `v3.5.0` (dự án cũ). Workflow dừng nếu tag đã có → khi tới số trùng (vd 2.4.0) phải hỏi người dùng (bỏ qua số đó, vd 2.3.x → 2.5.0), không xoá tag cũ.
- 13:06 người dùng (trả lời về ô Tham chiếu trống): «Vậy phải kiểm tra lại kỹ, làm đâu ghi chú đó để còn nhớ những gì đã ưng và thống nhất».
  - Đã so toàn bộ mã 1.10.0 với 1.9.0 (tag secPhan-1.9.0): ngoài phần mô hình, chỉ đổi 2 chỗ gom mã: (1) dòng bảng thông tin vào hàng đợi vẽ cuối → **lỗi duy nhất tìm thấy: ô khung Tham chiếu bị ghi đè** (ô «Chỉ xem/Lọc» vẫn đúng); (2) bảng hướng dẫn gom vào mảng: chữ và thứ tự 4 trang y hệt 1.9.0, không lỗi. Các dòng bảng khác, tooltip, mặc định giữ nguyên.
  - Từ nay: mỗi bản (a) so mã với bản trước, (b) đi hết **danh sách «Đã ưng — kiểm trước mỗi bản»** ở đầu Phần A trên chart TV, (c) ghi kết quả kiểm vào Phần 0 cùng mục phát hành. Điều mới được người dùng ưng thì thêm vào danh sách đó ngay trong lượt.

### 17/12/2026 12:55 — yêu cầu cho 2.0.0: bản hướng dẫn đầy đủ (CHƯA LÀM, chờ «làm»)

- Nguyên văn: «Bắt đầu từ 2.0.0, cần: Lập một bản hướng dẫn đầy đủ về secPhan, ghi rõ hết các bản chất ta đã làm như công cụ nào, như thế nào thì quyết, kết hợp những gì, ra chỉ số ra sao, đã thử nghiệm và kết quả sao, mặc định là tốt nhất chưa, đối với từng chỗ lựa chọn trong menu cũng nên phân tích và có khuyến cáo (nếu tích vào hay thay đổi sẽ ra sao, điểm lợi, điểm chưa được là sao).. Lưu ý các thông tin trên bảng hướng dẫn, giải thích cách đọc và sử dụng để giao dịch lợi nhuận tối đa nhất. Sau đó, các bản tiếp theo hoàn thiện cùng nội dung chỉnh sửa.»
- Kế hoạch: viết lại docs/HUONG-DAN.md thành hướng dẫn đầy đủ 2.0.0: (1) công cụ và cách ra quyết định (Supertrend, EMA50/200, động lượng, khối lượng, khung tham chiếu, ★ xác nhận, SL/TP 5 phần); (2) bảng thông tin từng dòng: cách đọc; (3) từng lựa chọn menu: mặc định, nếu đổi thì sao, lợi/hại, số liệu đo TV (đợt 3–6); (4) mặc định đã tốt nhất chưa theo nhóm/khung; (5) cách dùng theo nhóm mã và khung khuyến nghị; (6) giới hạn. Bảng hướng dẫn trong chỉ báo khớp nội dung này. Từ 2.0.0 mỗi bản cập nhật hướng dẫn cùng thay đổi.
- Lưu ý nguyên tắc dự án: secPhan không tính vốn/phí/lợi nhuận tiền; «lợi nhuận tối đa» diễn giải là cách dùng tín hiệu có tỉ lệ thuận lợi cao nhất theo số liệu đo (% lệnh dương, lời/lỗ theo % giá), không phải lời khuyên đầu tư.
- Danh sách cho 2.0.0 (chờ «làm»): đề xuất đợt 6 (Crypto 1D thoát khung xem; 15m thoát nhỏ hơn 1 bậc), Supertrend ghi đủ tên, sửa ô Tham chiếu trống, hướng dẫn đầy đủ.

### 17/12/2026 12:53–12:54 — ghi chú cho bản 2.0.0 (CHƯA LÀM, chờ «làm»)

- 12:53 «Bản mới lưu ý trước khi nói làm» → chỉ ghi, chưa sửa Pine.
- 12:54 «Khung thông tin, ST ghi rõ tên, không viết tắt. Phần tham chiếu hiện tham chiếu chuẩn, bản này khác bản trước đã có»:
  - Bảng thông tin: thay «ST» bằng «Supertrend» (dòng «ST nguồn» → «Supertrend nguồn», «ST 1.06934» → «Supertrend 1.06934», tooltip, hướng dẫn).
  - Dòng «Tham chiếu»: 1.7.0–1.9.0 hiện ô khung tham chiếu chuẩn theo mã + mũi tên (vd «4h ↑»); 1.10.0 ô này TRỐNG. Nguyên nhân (lỗi của 1.10.0): dòng bảng chuyển sang hàng đợi vẽ cuối (giảm token), nên f_row vẽ sau ghi đè ô khung do f_frameCell vẽ trước. Sửa: vẽ ô khung sau vòng lặp dòng.
- Dọn kho: GitHub chặn xoá nhánh từ môi trường Claude (403) → danh sách nhánh cũ ở docs/luu-tru/nhanh-cu-17-12-2026.md, người dùng tự xoá nếu muốn; giữ claude/project-thread-6fqrt8 (dữ liệu VN chưa có trong main).

### 17/12/2026 12:52 — chọn «Dọn gọn, giữ đủ bản lưu trữ» → đã dọn kho cho 2.0.0

- Nhánh `luu-tru-v1` = toàn bộ kho bản 1.10.0 (a344ff8). Tài liệu CHAT-LUONG/PHAT-HANH 1.3.0–1.9.0 và kiem-chung-1.3.x → docs/luu-tru/1.x/; NGHIEN-CUU.md (VN 11/12) → docs/luu-tru/; 10 script nghiên cứu cũ → nghien-cuu/luu-tru/; kiem-thu/2026-12 → kiem-thu/luu-tru/; bỏ mt5/ và __pycache__ khỏi main. Giữ ở chỗ cũ: native-*.json (workflow phát hành theo dõi), kiem-chung-1.4.0 (script đang dùng), du-lieu-vn/, backups/. build.py không đóng gói CHAT-LUONG-1.3.0 nữa. Nhánh làm việc cũ: chưa xoá được (xem mục 12:54). Tag/Release giữ nguyên.

### 17/12/2026 12:50 — «Trước khi làm, dọn lại toàn bộ trên github để bắt đầu bản mới này là ver 2.0.0»

- Bản tinh chỉnh từ đợt 6 sẽ là **secPhan 2.0.0**. Đã chụp toàn bộ main (1.10.0) vào nhánh `luu-tru-v1` (a344ff8).
- Đề xuất (thẻ chọn, chờ người dùng): «Dọn gọn» = xoá 26 nhánh làm việc claude/codex đã gộp; tài liệu 1.x (CHAT-LUONG, PHAT-HANH, kiem-chung, native) vào docs/luu-tru/1.x/; script nghiên cứu cũ vào nghien-cuu/luu-tru/; bỏ mt5/ khỏi main (còn ở luu-tru-v3); giữ du-lieu-vn/, backups/, nhật ký, mọi tag/Release.
- Phát hiện: GitHub chỉ còn 1 Release (secPhan-1.10.0); tag mọi bản cũ còn đủ; workflow phát hành không xoá Release → đã báo người dùng.

### 17/12/2026 12:47 — «Mình cần để lưu trữ để có thể dùng tiếp tục bất cứ lúc nào»

- Đã lưu: mã, số liệu, kết quả đợt 3–6 và nhật ký trên GitHub (main); khối «ĐỌC TRƯỚC — trạng thái 17/12 13:00» đầu Phần A; bản sao KET-QUA-TV-DOT5/DOT6 ở thư mục dự án; chart TV về EURUSD 45m với secPhan 1.10.0, gỡ bản đo, bật lại «Hiện lịch sử» (bị tắt trong lúc đo), lưu bố cục.

### 17/12/2026 12:26–12:46 — «Bạn đo lại hết và cho nhận xét, khuyến nghị» → đợt 6

- Đợt 6: script đo sinh từ 1.10.0 (nghien-cuu/tao_dot6.py), đổi lựa chọn bằng ô cài đặt; 383 lượt trên TV, 52 mã×khung. Kết quả: docs/KET-QUA-TV-DOT6.md.
- 12:45 «bạn đang đo mã của sàn nào?»: OANDA (ngoại tệ, vàng/bạc), BINANCE (crypto), BATS (Mỹ, nguồn miễn phí TV), HOSE (VN, chỉ 1D).
- 12:46 «tất cả đã đưa lên nhật ký chưa?»: đến 12:25 đã ghi; các mục 12:26 trở đi ghi ở đây.
- Kết luận: mặc định 1.10.0 tốt nhất trong các lựa chọn hiện có. Đề xuất (chờ «làm»): Theo nhóm thêm Crypto 1D thoát theo khung xem, 15m thoát nhỏ hơn 1 bậc mọi nhóm. Khung: Mỹ 4h/1D, tránh Mỹ 15m và Crypto 4h. Lọc tham chiếu tăng lời/lỗ nhưng giảm lệnh (giữ tắt). 1m thoát (Vàng/Mỹ) và Thoát sớm (VN) có dấu hiệu tốt, mẫu nhỏ, chưa đổi.

### 17/12/2026 12:25 — «Những lựa chọn tốt nhất đã để mặc định chứ»

- Kiểm code 1.10.0: Thoát theo khung nhỏ = Theo nhóm (tốt nhất đợt 4); 1m BUY/SELL/thoát tắt và Khung nhỏ cùng đảo = Tắt (đo không cải thiện); RSI/WT Tự động (tắt cho CP VN, đợt 3); Mô hình hiện = Theo nhóm, công tắc tổng tắt (lợi thế nhỏ, tham khảo).
- Chưa đo riêng: «Lọc vào theo khung tham chiếu» (tắt), «Hoãn thoát sớm khi động lượng + hoạt động còn khoẻ» (bật) → đề xuất đo ở đợt 6 khi người dùng bảo làm.

### 17/12/2026 12:05 — «so các ver đã làm, bản nào hiệu quả nhất, chuẩn báo hơn cả»

- Trả lời: dùng 1.10.0. Tín hiệu MUA/BÁN/SL/TP của 1.8.0 = 1.9.0 = 1.10.0 (1.9.0/1.10.0 chỉ thêm mô hình tham khảo). Cải thiện đã đo duy nhất: 1.8.0 thoát «Theo nhóm» (đợt 4: Ngoại tệ dương 38%→53%, TB +0,011%→+0,023%; Crypto 44%→56%, TB ngang; Vàng/Mỹ giữ thoát theo khung xem vì TB tốt hơn). 1.4.1–1.7.1 chủ yếu hiển thị/lựa chọn, lõi Supertrend không đổi.
- Chưa có so đối đầu mọi bản (cả 3.5.0) trên cùng dữ liệu TV → đề xuất đợt 6 nếu người dùng bảo làm.

### 17/12/2026 09:42–11:45 — «Triển khai luôn» → đợt 5 (27 mô hình) và secPhan 1.10.0

- 09:42 «đo kết quả 10 nến là sao?»: cách 1 = sau 10 nến giá đi đúng chiều mô hình không (so nền cùng mã×khung). Thêm cách 2 cho công bằng: tới mục tiêu sách giáo khoa trước điểm huỷ trong 30 nến, tính R. 09:45 «Triển khai luôn»; 09:46 «phải kiểm tra và so sánh để lựa chọn phương án tối ưu»; 09:57 «đúng».
- Đợt 5 đo trên TV 52 mã×khung (12 mã × 15m/45m/4h/1D + HOSE FPT/VCB/HPG/VNM 1D), 27 mô hình, 2 cách chấm. Lần 1 lỗi điểm huỷ búa/người treo cổ quá sát → sửa 1R đối xứng, đo lại. Kết quả: docs/KET-QUA-TV-DOT5.md.
- Kết luận: mô hình nến ngang nền ở mọi nhóm/khung (mẫu lớn), vẫn giữ cả (người dùng); mô hình giá có lợi thế nhỏ theo nhóm, 1D tốt hơn khung nhỏ. Bộ «Theo nhóm»: Ngoại tệ/CFD Bướm; Vàng/bạc Tam giác tăng, Ba lính/Ba quạ; Crypto Đỉnh đôi, Tam giác cân, Nêm tăng, Gartley; Mỹ Cờ, Đáy đôi, VĐV ngược, Tam giác cân, Nêm giảm, Chữ nhật, Marubozu; VN Cờ, Tam giác giảm, Tam giác cân, Harami, Marubozu.
- **secPhan 1.10.0**: 27 mô hình, mặc định tắt; «Mô hình hiện» Theo nhóm (khuyến nghị) / Tất cả / Chỉ mô hình giá / Chỉ mô hình nến; dòng «Mô hình» ghi % đúng và TB R đo trên chart đang xem. Pine vượt giới hạn 100.256 token và thời gian Basic → gom thành hàm, hàng đợi mảng, nhãn chỉ 300 nến cuối. Kiểm TV EURUSD 45m, SPY 1D. Script đã lưu nay «secPhan 1.10.0» (bản 224, so khớp nguồn); chart EURUSD 45m giữ cài đặt, bố cục đã lưu.

### 17/12/2026 09:22–09:27 — «Đã so sánh hiệu quả chưa»; mô hình phổ biến; «Trao đổi đã»

- 09:22 «Đã so sánh hiệu quả chưa»: các lựa chọn thoát (đợt 4) đã so; mô hình giá 1.9.0 mới tự đo trên EURUSD, chưa so theo nhóm.
- 09:26 người dùng: «cờ, cua… là ví dụ, phải nghiên cứu các mô hình phổ biến». 09:27: «Trao đổi đã, khi nào chốt xong bảo làm thì làm cả thể» → DỪNG đo/sửa, chỉ trao đổi. Bản thử đã gỡ khỏi chart; script đo nháp ở nhánh `claude/dot5-mo-hinh` (chưa gộp, chưa chạy xong).
- ĐỀ XUẤT chờ chốt (đợt 5 rồi bản 1.10.0 làm một lượt):
  - Danh sách ~20 mô hình phổ biến: biểu đồ (cờ/cờ đuôi nheo, đỉnh đôi, đáy đôi, vai-đầu-vai và ngược, tam giác tăng/giảm/cân, nêm tăng/giảm, chữ nhật); harmonic (AB=CD, Gartley, Dơi, Bướm, Cua); nến (nhấn chìm, búa/sao băng, sao mai/sao hôm, ba nến cùng chiều). Cốc tay cầm, đỉnh/đáy ba để sau (hiếm, khó nhận dạng chắc).
  - Đo trên TV: 12 mã 45m (4 nhóm như đợt 4), VN 1D sau cùng; mỗi mô hình: số lần, % đúng chiều sau 10 nến, dịch chuyển TB theo ATR, so tỉ lệ nền ~50%.
  - Chỉ đưa vào secPhan mô hình tốt hơn nền rõ ở nhóm đó; mặc định theo nhóm; vẫn tắt mặc định tổng nếu không mô hình nào vượt rõ; bảng ghi % đúng theo nhóm.
  - Câu hỏi: khung đo (45m hay thêm 1h/4h/1D), số nến đo kết quả (10), có giữ mô hình nến không.
  - 09:41 người dùng chốt khung: «Đo theo khung hiện tại, khung nào cũng đo» → trong chỉ báo, tỉ lệ đúng tính theo khung đang xem (mọi khung); nghiên cứu đo nhiều khung (5m, 15m, 45m, 1h, 4h, 1D) cho từng nhóm để chọn mặc định. Còn chờ: số nến đo kết quả, có giữ mô hình nến; rồi «làm».
  - 09:42 người dùng: «Mô hình nến là quan trọng mà, giữ cả» → giữ toàn bộ; mở rộng nhóm nến phổ biến: nhấn chìm, búa/người treo cổ, sao băng/búa ngược, doji (chuồn chuồn, bia mộ), harami, đường xuyên/mây đen, nhíp đỉnh/đáy, sao mai/sao hôm, ba chàng lính/ba con quạ, marubozu, nến trong (inside bar). Còn chờ: số nến đo kết quả (đề xuất 10, xem thêm 5 và 20); rồi «làm».

### 17/12/2026 07:40–07:50 — secPhan 1.9.0: mô hình giá (góp ý 12, việc cuối của 13 góp ý)

- Cờ/cờ đuôi nheo, harmonic Bướm và Cua; mặc định tắt (Cài đặt «6. Mô hình giá (tham khảo)»). Tỉ lệ đúng từng loại đo trên chart đang xem (giá sau 10 nến đi đúng chiều), hiện ở nhãn và dòng «Mô hình».
- Kiểm TV EURUSD 45m: không lỗi, Cờ 5/5, Bướm 1/1, Cua chưa có mẫu (mẫu nhỏ). Script đã lưu cập nhật «secPhan 1.9.0» (bản 223), chart giữ cài đặt người dùng, bố cục đã lưu.
- 13 góp ý 16/12 đã làm hết. Còn mở: đo tỉ lệ đúng mô hình giá trên nhiều mã theo nhóm (nếu người dùng muốn).

### 17/12/2026 07:28–07:40 — «Hoàn thiện và làm đi» → secPhan 1.8.0, cập nhật script TV

- Người dùng 07:28 «Hoàn thiện và làm đi»: làm theo các khuyến nghị đang chờ (2 thẻ: khung thoát theo nhóm, lưu đè script TV) và mục 9.6.
- **1.8.0:** «Thoát theo khung nhỏ» thêm «Theo nhóm (khuyến nghị)», là mặc định: Ngoại tệ/CFD/khác và Crypto thoát nhỏ hơn 1 bậc; Vàng/bạc, Mỹ + Chỉ số, CP VN và mã có hồ sơ riêng TV theo khung xem. Dòng Tín hiệu ghi «45m · thoát 15m · theo nhóm». Trạng thái thêm «· đang âm x%» và «· khung nhỏ ngược (…)» (khi «Khung nhỏ cùng đảo» Tắt). Hết lệch 2, lệch 3 của mục 07:20.
- **Hết lệch 1:** script đã lưu trên TV dán đè 1.8.0 (kiểm hash), Save (bản 222), đổi tên «secPhan 1.8.0»; Add to chart, gỡ v1.4.0, giữ cài đặt người dùng («Hiện lịch sử» bật), lưu bố cục. Kiểm EURUSD, BTCUSDT, XAUUSD 45m: không lỗi.
- Từ nay mỗi bản Pine: dán đè script đã lưu, Save, đổi tên, thay bản trên chart, lưu bố cục.
- Tiếp theo: 1.9.0 mô hình giá (góp ý 12: cờ, bướm, cua; mặc định tắt, kèm tỉ lệ đúng đo trên TV).

### 17/12/2026 07:20 — rà các điều đã chốt so với 1.7.1 (người dùng 06:53 «rất nhiều thứ chốt rồi nhưng bạn đang cố quên»)

- **1.7.1 [hiển thị] đã phát hành** (PR12): bảng hướng dẫn nền trong; chữ hướng dẫn sửa dòng 1m (ô tích riêng) và dòng Xu hướng (chọn/bật khung, Tham chiếu dòng riêng) — trước vẫn ghi «Công tắc 1m đổi cả vào và thoát», «5 ô 1m·5m·15m·45m·R».
- **Lệch 1 — quy trình cập nhật TV bị bỏ từ 1.4.1:** quy tắc cũ «sửa Pine → lưu TV, đổi tên script, lưu bố cục». Script đã lưu vẫn «secPhan 1.3.0», chart chạy v1.4.0 nên người dùng chưa thấy 1.4.1–1.7.1. 07:18 lưu đè bị auto mode chặn → hỏi người dùng (thẻ quyết định).
- **Lệch 2 — mục 9.6 kế hoạch chưa làm:** dòng Trạng thái vẫn «Giữ · động lượng + hoạt động khoẻ» kể cả khi lệnh đang âm; chưa tách hướng ST / động lượng / thay đổi giá từ điểm vào / xung đột khung nhỏ (khi «Khung nhỏ cùng đảo» Tắt thì không báo). Đề xuất: thêm «· đang âm x%» / «· khung nhỏ ngược (1m,5m)» vào Trạng thái; chờ «làm».
- **Lệch 3 — khung thoát mặc định theo từng nhóm mã** (chốt 11/12 22:47: sau ma trận đặt khung thấp mặc định theo loại mã và hiện trên bảng): có số đợt 4, đang chờ người dùng chọn ở thẻ.
- Đã đúng: Xu hướng chọn/bật, xếp nhỏ→lớn, nền khung đang xem, ↑ xanh/↓ đỏ cả ô Tham chiếu; lịch sử ẩn mặc định; giá trục phải tắt mặc định, ST/EMA bật; bảng thông tin trong 90%; bản quyền tím trên phải; vùng SL/TP dừng ở nến cuối; không vốn/phí.

### 17/12/2026 06:50–07:15 — đợt 4: đo trên TV các lựa chọn (góp ý 13), «Đã làm chưa?» 06:57

- Đo xong A gốc, B 1m vào, C thoát nhỏ hơn 1 bậc, D thoát sớm khung nhỏ trên 12 mã 45m. Kết quả và khuyến nghị: [KET-QUA-TV-DOT4.md](secPhan/docs/KET-QUA-TV-DOT4.md). Tóm tắt: C tăng % lệnh dương ở mọi mã (+8 đến +20 điểm), TB tốt hơn ở Ngoại tệ, ngang ở Crypto, kém ở Vàng/bạc và Mỹ; D và B không cải thiện rõ → để Tắt. Đề xuất: C mặc định «Tự động» cho Ngoại tệ và Crypto; chờ người dùng chốt.
- 06:53 «làm luôn đi» (bảng hướng dẫn nền trong) → 1.7.1 [hiển thị]. 06:53 «Mình thấy rất nhiều thứ chốt rồi nhưng bạn đang cố quên» → rà lại các điều đã chốt (Phần A «Các yêu cầu phải giữ», mục 9–10 Phần B, Phần 1, memory hiển thị).

### 17/12/2026 06:47 — «bảng thông tin từ 1.4.0 đã không che nến và các chỉ báo, với các bảng khác nên sửa theo vậy tránh che»

- Bảng thông tin dùng nền trong theo «Độ trong nền bảng thông tin» (mặc định 90%). Bảng hướng dẫn còn nền gần đặc (`cPanel`, độ trong 6–8%) nên che nến; dòng bản quyền đã không có nền. Đề xuất: bảng hướng dẫn dùng chung độ trong 90% như bảng thông tin (khung viền giữ). Ghi vào đợt build kế tiếp (1.7.1 [hiển thị] hoặc gộp 1.8.0), chờ người dùng «làm».

### 17/12/2026 06:25–06:40 — secPhan 1.7.0 (mục 10, 11, 4, mục 9; tắt mặc định)

- Hàng Xu hướng: 5 ô chọn khung + bật/tắt (mặc định 1m, 5m, 15m, 45m bật; 1h tắt), chỉ hiện khung bật, xếp nhỏ → lớn; khung tham chiếu (vd 3h/4h) xuống dòng «Tham chiếu» riêng kèm chế độ Chỉ xem/Lọc.
- «Khung nhỏ cùng đảo ngược lệnh»: Tắt / Chỉ cảnh báo / Thoát sớm (cả khi lỗ); cần ≥2 khung nhỏ hơn khung xem đang bật và cùng ngược lệnh. Mặc định Tắt.
- «SL / TP tạm theo giá trong nến (nét đứt)»: mặc định tắt; giá tạm ghi thêm trong ô SL/TP của bảng.
- Chỉ nạp 5000 nến khi bật lịch sử (hoặc thoát sớm), không thì 2000/600 → giảm vượt giới hạn thời gian.
- Kiểm TV EURUSD 45m (`native-1.7.0.json`), đã gỡ bản thử, hiện lại v1.4.0. Tiếp: đo theo nhóm (1m vào lệnh, thoát khung nhỏ, thoát sớm) → đề xuất mặc định; rồi 1.8.0 mô hình giá.

### 17/12/2026 06:22 — «Vẫn chưa làm đủ các việc đã ghi chú»; «Vùng khuyến nghị vẫn đang vẽ quá nến hiện tại»

- 1.6.1 [hiển thị]: vùng SL/TP hiện tại vẽ tới `time` của nến cuối (1.5.1 dùng `time_close` = giờ mở nến tương lai nên vẫn dài thêm 1 nến). Kiểm TV EURUSD 45m: mép vùng trùng nến cuối (`native-1.6.1.json`). Lưu ý: script đã lưu trên TV của người dùng vẫn là v1.4.0 (vùng dài thêm 2 nến) cho tới khi dán bản mới.
- Rà ghi chú, còn thiếu 6 việc, người dùng muốn làm hết: (4) SL/TP theo giá trong nến; (12) mô hình giá; (11) chỉ nạp nhiều nến khi bật «Hiện lịch sử»; (13) thống kê mọi lựa chọn → mặc định (thiếu: vào 1m, khung thoát nhỏ, thoát sớm); mục 9 Phần B cảnh báo/thoát sớm khi khung nhỏ cùng đảo (cả khi lỗ); mục 10 Phần B bố cục bảng (tham chiếu dòng riêng, chọn/bật từng khung, xếp nhỏ→lớn). Kế hoạch: 1.7.0 (mục 10, 11, 4, mục 9 – tắt mặc định) → đo TV theo nhóm → 1.8.0 mô hình giá.

### 16/12/2026 22:43 – 17/12 00:12 — «làm»: secPhan 1.6.0 (áp dụng đợt 3)

Người dùng 22:43: «làm» cho 4 đề xuất (a–d) của đợt 3. Đã làm (không đổi điều kiện BUY/SELL/SL/TP):
- (a) Không thêm bộ lọc công cụ/hội tụ mặc định.
- (b) Tooltip ★: «★ là SỐ XÁC NHẬN, không phải xác suất».
- (c) Dòng «Giờ biến động» trong bảng (bật/tắt ở Hiển thị), dưới «Lịch phiên»: giờ VN đỉnh của nhóm + mức giờ hiện tại so trung bình ngày, cam khi ≥ 1.3×; tự đổi theo giờ hè Mỹ. VN, CFD/khác: «chưa đo cho nhóm này».
- (d) «Điểm RSI / WaveTrend tham khảo» thành Tự động/Bật/Tắt; Tự động tắt cho Cổ phiếu VN.
- Kiểm TV (biên nhận `kiem-thu/chi-bao/native-1.6.0.json`): EURUSD 45m «20h–23h, 14h–17h · giờ này 0.9×», XAUUSD «20h–23h, 8h–10h», BTCUSDT «20h–23h», FPT 1D «chưa đo». Đã gỡ bản thử, hiện lại v1.4.0 của người dùng (v1.4.0 vẫn báo vượt giới hạn thời gian ở EURUSD 45m; 1.5.x/1.6.0 không lỗi).

### 16/12/2026 22:12–22:36 — đợt 3: đo trên TV theo nhóm mã (đã đo xong, chưa sửa Pine)

Người dùng 22:12: «Tiếp tục thực hiện theo ghi chú». Chạy tạm `nghien-cuu/tradingview_dot3.pine` trên TV (không Save/Publish) cho 16 mã theo 5 nhóm, khung 45m (VN: TV Basic chỉ có 1D). Kết quả và bảng: [KET-QUA-TV-DOT3.md](secPhan/docs/KET-QUA-TV-DOT3.md). Tóm tắt:
- (1)(8) Công cụ đơn (RSI, Stoch, CCI, MACD, WT, phân kỳ RSI/MACD, EMA50/200, KL lớn, DMI) đều ~50% sau 10 nến ở mọi nhóm, không ổn định giữa hai nửa mẫu. VN 1D: tín hiệu đảo chiều quá mua/bán chỉ 41–45%. Hội tụ ≥3 công cụ trong 3 nến hầu như không có.
- (9) Số ★ không tăng đều theo tỉ lệ đúng ở nhóm nào → ★ là số xác nhận, không phải xác suất.
- (7) Giờ biến động rõ theo nhóm (giờ VN mùa đông): Ngoại tệ 20–22h và 14–16h; Vàng/bạc 20–22h và 8–9h; Crypto 20–22h; Mỹ nến đầu 21:30 (~1.9×).
- Đề xuất chờ người dùng chốt: (a) không thêm bộ lọc công cụ/hội tụ mặc định cho nhóm nào; (b) tooltip ★ ghi «số xác nhận, chưa chứng minh tăng tỉ lệ đúng»; (c) thêm dòng «Giờ biến động» vào bảng theo nhóm mã (góp ý 7); (d) VN không dùng tín hiệu đảo chiều quá mua/bán. Chưa đo: thoát sớm khi khung nhỏ đảo (mục 9 Phần B), hội tụ cửa sổ 5–10 nến.

### 16/12/2026 22:11 — thứ tự nghiên cứu đợt 3 theo NHÓM mã

Người dùng: «Thứ tự theo từng nhóm mà». Đợt 3 đo và ghi kết quả theo 5 nhóm như ô «Nhóm mã»: Ngoại tệ/CFD → Vàng/bạc → Crypto → Cổ phiếu Mỹ + Chỉ số → Cổ phiếu VN sau cùng. Mỗi nhóm đo nhiều mã đại diện, kết luận và mặc định theo nhóm, không theo từng mã lẻ. Chưa bắt đầu, chờ người dùng nhắn «tiếp».

### 16/12/2026 22:01–22:06 — secPhan 1.5.1 [hiển thị]

- 22:01 người dùng: «khung màu và khuyến nghị đang vẽ dài hơn nến hiện tại». Nguyên nhân: vùng hiện tại kết thúc `time_close + 2 nến`, mũi tên SL/TP tới `bar_index + 2`. Sửa: vùng dừng ở mép phải nến hiện tại.
- 22:04 người dùng: «mũi tên chỉ khuyến nghị cách nến cuối cùng 1 nến thôi» → mũi tên SL/TP tới `bar_index + 1`. Đã kiểm TV EURUSD 45m (`native-1.5.1.json`).

### 16/12/2026 21:55–22:05 — đợt 2 = secPhan 1.5.0

- 22:00 người dùng chọn (thẻ quyết định): ô tích 1' cho MUA/BÁN = vào lệnh khi ST 1' đảo CÙNG chiều ST khung xem đã đóng; tích thoát 1' = thoát theo 1' (2 nến, còn lời); ô không tích theo khung xem; tích cả 3 = chế độ 1' cũ.
- (3) «Thoát theo khung nhỏ» thêm «Tự động: nhỏ hơn 1 bậc» (1m→5m→15m→45m→1h→4h→1D) và chọn tay 45m/1h/4h.
- (9) ★ 1–5: 1 nền + động lượng cùng chiều + KL ≥ MA20 + giá cùng phía EMA50/200 + khung tham chiếu cùng chiều. Chưa đo tỉ lệ đúng theo số ★ (đợt 3).
- (11) Giảm nạp nến: ô Xu hướng khung nhỏ 600 nến (trước 5000); request LTF khi không dùng 50 nến.
- Kiểm TV EURUSD 45m (biên nhận `kiem-thu/chi-bao/native-1.5.0.json`): mặc định giữ lệnh như 1.4.1, hiện ★★★★☆; tích 1' BUY+SELL → «SELL 1.07426 · 1m · 16/12 11:01»; thoát tự động → 15m. Không lỗi quá thời gian.

### 16/12/2026 21:40–21:55 — «làm luôn đi»: đợt 1 = secPhan 1.4.1 [hiển thị]

Người dùng: «làm luôn đi». Làm theo 3 đợt như tổng hợp 21:32. Đợt 1 (bản 1.4.1, chỉ hiển thị, nhánh `claude/secphan-1.4.1`):
- (2) Vùng SL/TP bắt đầu đúng nến tín hiệu: `zoneTime.push(time)` (giờ mở nến); chế độ 1m dùng giờ mở nến 1m (`tc - 60000`). Kiểm trên TV (OANDA:EURUSD 45m, SELL 1.07428 16/12 11:00): vùng bắt đầu đúng nến mũi tên vào chỉ tới, 1.4.0 lệch sang nến sau. Lưu ý: đường chấm của nhãn BUY/SELL đặt lùi 2 nến (kiểu 3.5.0), mũi tên ngang mới chỉ đúng nến tín hiệu.
- (5) % sau SL/TP: nhãn «SL 1.07310 (+0.11%)», «TP 1.06701 (+0.68%) ✓»; bảng «1.07310 · +0.11%». % tính theo giá vào, dấu theo chiều lệnh.
- (10) Rê chuột vào «secPhan ver 1.4.1»: «Copyright © 2026 phucduckhanh All rights reserved», email, Telegram t.me/phucduckhanh (sửa lỗi gõ te.me cũ).
- (11) Đo: bật Profiler của TV thì chính script này trên EURUSD 45m vượt giới hạn thời gian gói Basic (hiện bảng mời nâng cấp) → không đo từng dòng bằng Profiler được trên Basic. Đợt 2 sẽ đo bằng cách bật/tắt từng phần (ô Xu hướng, hỗ trợ/kháng cự, lịch sử, 1m) rồi mới chọn cách giảm.
- Biên nhận: `kiem-thu/chi-bao/native-1.4.1.json`. Không Save/Publish script trên TV; đã gỡ bản tạm, giữ nguyên v1.4.0 của người dùng trên chart.
- Tiếp: đợt 2 (6) tách 1m cho MUA/BÁN/thoát, (3) khung thoát nhỏ hơn 1 bậc, (9) ★ 1–5, kèm đo thời gian; đợt 3 nghiên cứu TV (1, 7, 8, mục 9 Phần B); cuối (4), (12).

### 16/12/2026 21:32 — Tổng hợp và nghiên cứu (đọc mã 1.4.0, CHƯA sửa Pine/build)

Người dùng: «Tổng hợp và nghiên cứu». Gộp 13 góp ý 21:27 với kế hoạch mục 7–10 ([Phần B](#phan-b-ke-hoach)); đọc `tradingview/secPhan.pine` 1.4.0 để tìm nguyên nhân. Thước đo cho mọi lựa chọn (góp ý 13): số lệnh, % lệnh đúng hướng, biến động giá trung bình theo % và theo ATR, phần trả lại so với đỉnh lời, lỗ lớn nhất, đo riêng từng nhóm mã/mã/khung và ngoài mẫu; secPhan không tính tiền/vốn/phí.

**Nhóm 1 — lỗi/đúng đắn, đã rõ nguyên nhân, sửa được ngay khi chốt:**
- **(2) Vùng SL/TP lệch sang nến sau.** Nguyên nhân trong mã: vùng vẽ bằng `polyline` với `xloc.bar_time`, mỗi nến đẩy `zoneTime.push(time_close)` (dòng ~506; chế độ 1m đẩy `tc` là giờ đóng nến 1m, dòng ~715). `xloc.bar_time` đặt theo giờ MỞ nến, mà giờ đóng nến i = giờ mở nến i+1, nên vùng bắt đầu từ nến sau. Không phải do nến 1m. Sửa: dùng `time` (giờ mở nến tín hiệu) cho điểm đầu vùng; chế độ 1m quy về giờ mở nến khung xem chứa nến 1m đó. Nhãn BUY/SELL dùng `bar_index` nên đã đúng nến. Ý người dùng về 1m: chỉ để xác nhận trong khung 1m, tránh mua/bán dồn làm nhiễu tích tắc, không dời điểm vẽ.
- **(11) Lỗi quá thời gian tập lệnh.** Mỗi nến gọi tới ~9 request: 5 ô Xu hướng (1m/5m/15m/45m + tham chiếu, khung nhỏ hơn chart dùng `security_lower_tf` 5000 nến), thoát khung nhỏ, khung tham chiếu, bộ máy 1m, hỗ trợ/kháng cự. Hướng: (a) khi tắt «Hiện lịch sử» chỉ tính đầy đủ trên N nến gần nhất (vd 300–500), bật mới tính hết; (b) giảm `calc_bars_count` của các request nến con; (c) không gọi request cho ô Xu hướng/hỗ trợ-kháng cự đang tắt. Phải đo bằng Profiler trên TV (mã/khung từng lỗi) trước khi chọn; đánh đổi: trạng thái lệnh cần lịch sử nên cửa sổ ngắn có thể khác lệnh hiện tại.
- **(10) Bản quyền khi rê chuột.** Tooltip hiện «© 2026 @phucduckhanh · secPhan ver 1.4.0 / Bảo lưu mọi quyền…». Đổi thành «Copyright © 2026 phucduckhanh All rights reserved» + email + telegram; cần người dùng xác nhận email muốn công khai trong script.
- **(5) % sau SL, TP.** Nhãn/bảng đang ghi giá; thêm khoảng cách % so với giá vào (vd «SL 1471.01 (−0,11%)», «TP 1404.08 (+4,65%)»). Chỉ hiển thị.

**Nhóm 2 — lựa chọn mới, cần thiết kế + đo đối chứng bật/tắt:**
- **(6) Nến 1m chọn riêng từng việc.** Hiện một công tắc `useMinute` áp cho cả BUY, SELL, thoát. Đề xuất 3 ô tích: «1m cho BUY», «1m cho SELL», «1m cho thoát»; mặc định theo kết quả đo từng nhóm.
- **(3) Khung cho tín hiệu thoát.** Hiện «Thoát theo khung nhỏ» chọn 1/2/3/5/15 hoặc tắt. Thêm «Tự động: nhỏ hơn 1 bậc» theo dãy 1m→5m→15m→45m→1h→4h→1D (vd 45m thoát theo 15m, 1D theo 4h), giữ lựa chọn 1m và chọn tay. Đo: lệnh đúng/sai, phần lời giữ được, thoát nhầm.
- **(4) Bộ SL/TP «nhảy theo nhịp giá trong nến».** Vùng hiện tại theo nến đã đóng (đúng, giữ). Thêm lựa chọn (mặc định tắt) vẽ SL/TP tạm tính theo giá đang chạy của nến hiện tại, màu khác (vd viền nét đứt). Giới hạn: TV chỉ có giá trong nến ở thời gian thực; nến quá khứ chỉ tái hiện được nếu lấy nến con (tốn thêm request).
- **(9) Đánh số ★ 1–5 theo số xác nhận.** Hiện chỉ có 1 ★ (động lượng cùng chiều). Đề xuất đếm: ST đổi chiều (nền), động lượng cùng chiều và đang tăng, khối lượng ≥ MA20, giá cùng phía EMA50/200, khung tham chiếu cùng chiều, (RSI/WT/phân kỳ nếu đạt kiểm). Chỉ dùng nếu đo thấy tỉ lệ đúng tăng dần theo số ★ ở từng nhóm; ghi rõ là mức xác nhận kỹ thuật, không phải lời khuyên vốn («mua thử/tất tay» chỉ là cách người dùng đọc).

**Nhóm 3 — nghiên cứu lớn trên dữ liệu TV (theo [Phần B](#phan-b-ke-hoach), thứ tự EURUSD, XAUUSD, XAGUSD, ETH, BTC, cổ phiếu Mỹ theo nhóm, VN sau cùng):**
- **(1)+(8) + mục 7–8 kế hoạch:** đo từng công cụ (RSI, CCI, Stochastic, MACD, WaveTrend, ADX/DMI, Bollinger/Keltner, OBV/MFI/khối lượng, cấu trúc đỉnh-đáy, phân kỳ RSI/MACD) rồi phối hợp «nhiều công cụ cùng báo đảo chiều»; so với ST đơn lẻ: tỉ lệ đúng hướng, độ trễ, nhịp bỏ lỡ, tín hiệu nhiễu.
- **(7) Khung giờ biến động mạnh:** tính trên TV biên độ trung bình (ATR%/range) theo từng giờ của phiên, theo nhóm mã, 60–120 ngày; bảng thông tin ghi «giờ biến động mạnh» theo mã đang xem. Làm được bằng Pine trên chính chart, không cần dữ liệu ngoài.
- **Mục 9 kế hoạch:** thoát sớm khi các khung nhỏ cùng đảo trước ST4h, cả khi đang lỗ (bật/tắt).
- **(12) Mô hình giá (lá cờ, bướm, cua…):** mặc định tắt; mô hình harmonic (bướm/cua) cần zigzag + tỉ lệ Fibonacci, nặng và dễ quá thời gian; đề xuất làm sau cùng, bắt đầu với lá cờ/cờ đuôi nheo, đo xác suất khớp trước khi hiện.
- **(13)** Mọi lựa chọn đều có bảng thống kê đối chứng và khuyến nghị mặc định theo nhóm/mã; lưu cả kết quả không đạt.

**Đề xuất thứ tự khi người dùng chốt «làm»:** đợt 1 = (2), (5), (10), đo Profiler cho (11) (sửa nhỏ, ít rủi ro); đợt 2 = (6), (3), (9) cùng phép đo bật/tắt; đợt 3 = nghiên cứu TV (1)(8)(7) + mục 9; cuối cùng (4), (12). Nghiên cứu TV cần dán tạm script nghiên cứu vào ô script duy nhất của gói Basic rồi dán lại secPhan.

### 16/12/2026 21:27 — danh sách góp ý cho bản sau (nguyên văn, chưa làm)

1. Nghiên cứu các công cụ kỹ thuật: khi nhiều công cụ cùng cho tín hiệu đảo chiều thì khả năng chắc chắn cao hơn; đánh giá, so sánh.
2. Khung chỉ báo đang lệch nến: tín hiệu vào lệnh phải vẽ từ đúng nến đó, hiện đang lệch sang nến sau (có thể nhầm với nến 1'). Áp dụng nến 1' là để so trong khung 1', tránh mua/bán quá mạnh làm tín hiệu nhiễu trong tích tắc.
3. Chọn bộ cho tín hiệu thoát hàng theo nến nhỏ hơn 1 bước, hoặc 1', hoặc chọn cụ thể từng khung.
4. SL/TP điều chỉnh theo từng nến là đúng; bổ sung lựa chọn hiện/ẩn một bộ hình nhảy liên tục theo từng nhịp giá trong nến, màu khác để phân biệt.
5. Sau SL, TP bổ sung tỉ lệ %.
6. Lựa chọn 1' chọn riêng cho thoát hàng, MUA, BÁN, hoặc gộp từng loại (kiểu ô tích).
7. Thống kê các khung giờ biến động mạnh trong ngày để khuyến nghị ở bảng thông tin.
8. Nghiên cứu kỹ các bộ công cụ đánh giá, chọn tín hiệu xu hướng, đảo chiều (vd phân kỳ…).
9. Đánh số ★ theo số tín hiệu xác nhận xu hướng (mua thử → mua tất tay), tối đa 5★.
10. Bản quyền khi rê chuột: «Copyright © 2026 phucduckhanh All rights reserved» kèm email, telegram.
11. Một số mã/khung báo lỗi tập lệnh quá thời gian: có thể chỉ truy cập tối đa khi bấm xem lịch sử khuyến nghị để hạn chế không?
12. Vẽ các mô hình giá có thể xảy ra (lá cờ, bướm, cua…), kiểm xác suất đúng; mặc định tắt, bật bằng lựa chọn.
13. Với tất cả lựa chọn: thống kê, so sánh hiệu quả theo lợi nhuận hoặc số lệnh đúng/sai, đưa ra khuyến nghị mặc định.

Liên quan đã có: mục 7–10 kế hoạch ở [Phần B](#phan-b-ke-hoach) (RSI/CCI/Stochastic + khối lượng, nhiều họ chỉ báo, thoát sớm đa khung, bố cục Xu hướng/Tham chiếu).

### 16/12/2026 21:27 — gộp ghi chú về một file

Người dùng: «Dọn lại thành 1 file để sau này khỏi loãng về ghi chú». Đã gộp `TIEP-NOI.md` (Phần A), `KE-HOACH-NGHIEN-CUU-TV-TIEP.md` (Phần B), `DANH-SACH-CHO-CHOT.md` (Phụ lục) vào file này, nội dung giữ nguyên; bản cũ còn trong lịch sử git (commit 6af7406). Nguyên văn trò chuyện 08–11/12 (Phần 3 cũ, ~600 KB) chuyển sang [docs/luu-tru/NHAT-KY-nguyen-van-08-11-12-2026.md](https://github.com/phucduckhanh/secPhan/blob/c9cc9ed84aeb61f61fe0bd36deaf921c486d4ff7/docs/luu-tru/NHAT-KY-nguyen-van-08-11-12-2026.md). Không đổi Pine, tham số hay phát hành.

### 16/12/2026 10:25 — đồng bộ kho

Người dùng: «Cập nhật lại toàn bộ repo, lưu ý các ghi chú đã lưu». Thread thiết kế hiển thị (dừng ở 1.2.1) đã đồng bộ với main 1.4.0 và đọc lại ghi chú; không đổi Pine. Câu 12/12 08:14 («lưu vào ghi chú để thực hiện một lượt» — 5 nhóm mã như 3.5.0) đã làm trong 1.3.0 (ô «Nhóm mã»).

<a id="forphan"></a>

## forPhan (chép từ nhánh `forPhan` 18/12/2026)

forPhan là sản phẩm độc lập, bắt đầu từ secPhan 2.0.0; secPhan là đường cơ sở để so sánh. Các mục trao đổi mới của forPhan ghi ở Phần 0 với nhãn [forPhan]. Mục dưới đây là bàn giao và phương án đã có ở nhánh `forPhan` (trước là `docs/FORPHAN-KE-HOACH-TRIEN-KHAI.md` của nhánh đó).

### Bàn giao forPhan v1.0.0 — 17/12/2026 (chép từ nhánh forPhan)

#### Phạm vi và nguyên tắc

- `forPhan` là nhánh phát triển độc lập với `secPhan`; secPhan chỉ là đường cơ sở để so sánh. Các ý tưởng tốt từ các bản trước được học hỏi, nhưng forPhan không phụ thuộc runtime vào secPhan.
- Mục tiêu: tín hiệu nhanh và nhạy hơn, hạn chế bỏ sót nhịp mạnh, đồng thời giữ độ chuẩn; không gọi bất kỳ công thức nào là tối ưu lợi nhuận khi chưa có kiểm thử ngoài mẫu.
- TP và SL được thiết kế độc lập: SL theo cấu trúc + ATR; TP theo dư địa kỹ thuật; TP ladder không suy ra từ khoảng SL. Các phần mới chỉ ở chế độ nghiên cứu/thử nghiệm cho đến khi có walk-forward.

#### Đã triển khai

1. Đổi nhận diện Pine thành `forPhan v1.0.0`, thêm cảnh báo sớm, tiếp diễn/breakout và vào lại sau pullback; các cảnh báo này advisory, không tự thay BUY/SELL xác nhận.
2. Hoàn thiện 7 khung xu hướng: 1m, 5m, 15m, 45m, 4h, 1D, 1W; tự loại khung trùng và xếp theo thời lượng.
3. Thêm Event Engine với các sự kiện vào sớm, breakout, tiếp diễn, vào lại, xác nhận, TP1/TP2/TP3, trailing và thoát.
4. Thêm risk profiles theo 5 nhóm tài sản, TP max/ladder/trailing mô phỏng và chính sách ưu tiên mã → loại → khung.
5. Nhập whitelist hồ sơ khảo sát: OANDA:XAUUSD 45m ST14/2; OANDA:XAGUSD 45m ST7/3; BINANCE:ETHUSDT 45m ST14/2; BATS:COST 1D ST14/2. Hồ sơ chỉ áp dụng khi khớp đúng provider, mã và khung.
6. Thêm dataset/evaluator/backtest protocol để so sánh công bằng secPhan và forPhan; mã chưa có hồ sơ dùng tham số cơ sở.
7. Đã sửa lỗi Pine tuple: `f_riskProfile` dùng `switch`, không dùng ternary trả về tuple. Đã thêm output ẩn `plot(close, "forPhan output", display = display.none)` để indicator luôn có output hợp lệ.
8. Đã chạy 74 test tự động đạt; kiểm tra định dạng Git không lỗi.

#### Trạng thái GitHub

- Nhánh local và remote: `forPhan`.
- Đã commit bản nền tại `7133d18` và merge với cập nhật remote tại `a1bb812`.
- Đã push thành công lên `https://github.com/phucduckhanh/secPhan/tree/forPhan`.
- Khi tiếp tục, phải fetch remote trước; không force-push và không ghi đè cập nhật secPhan 2.0.0 trên nhánh remote.

#### Lỗi TradingView đã gặp và cách xử lý

- `Ternary operations cannot return tuples (CE10163)`: do bản cũ còn `group == 0 ? [..]`; thay toàn bộ `f_riskProfile` bằng khối `switch` ở trên.
- `An indicator must contain ... (CE10246)`: bản đã thêm `plot(close, "forPhan output", display = display.none)` ngay sau `indicator()`.
- Nếu TradingView vẫn báo lỗi cũ, kiểm tra nội dung đang là bản cũ/unsaved; dòng đầu phải là `forPhan`, hàm rủi ro phải bắt đầu bằng `switch group`, không còn chuỗi `group == 0 ? [`.

#### Việc còn lại theo thứ tự

1. Dán đúng file full mới nhất vào Pine Editor, Save/Add to chart và ghi nhận kết quả native compile; không coi test Python là thay thế compile TradingView.
2. Kiểm tra hiển thị trên ít nhất ETHUSDT 45m, XAUUSD 45m và COST 1D; giữ cảnh báo sớm/tiếp diễn/vào lại tắt ở lần kiểm tra đầu.
3. So sánh secPhan và forPhan trên cùng mã, provider, khung, lịch sử và quy tắc vào/thoát; lưu signal latency, recall nhịp mạnh, expectancy, PF, DD, MFE/MAE và số nhịp bỏ sót.
4. Chạy walk-forward với giai đoạn giữ lại chưa dùng để chọn công thức; chỉ sau khi đạt tiêu chí mới xem xét bật chính sách forPhan mặc định.
5. Sau khi native compile và so sánh đạt, mới tag/release `forPhan v1.0.0`; không xoá secPhan trước khi có bản quay lui và kết quả đối chiếu.

#### Quy tắc tiếp tục để không gián đoạn

- Mỗi lần bắt đầu: `git fetch origin forPhan`, đọc mục bàn giao này, kiểm tra `git status`, rồi chạy test trước khi sửa.
- Không sửa TP/SL hoặc bật mặc định chỉ vì một vài biểu đồ nhìn tốt; mọi thay đổi phải có dataset và test đi kèm.
- Không dùng dữ liệu của một provider/mã/khung cho mã khác; hồ sơ thiếu dữ liệu phải fallback rõ ràng.
- Khi TradingView báo nhiều lỗi, xử lý lỗi đầu tiên rồi biên dịch lại; không sửa đồng loạt theo các lỗi dây chuyền.

#### Bổ sung 18/12/2026 — chốt việc phải làm hết

- Người dùng yêu cầu chốt toàn bộ nội dung đã thống nhất và triển khai, không bỏ qua bước khó. Đã thêm cổng dữ liệu thí nghiệm (`forphan_experiment.py`) và cổng phát hành (`forphan_release_gate.py`).
- Release gate bắt buộc đủ 4 biên nhận: native compile TradingView, OHLC thô đúng feed/mã/khung, so sánh secPhan–forPhan cùng dữ liệu, và walk-forward. Thiếu bất kỳ mục nào thì chưa được gọi là `forPhan v1.0.0` đã kiểm chứng.
- Đã chạy 26 test forPhan và 56 test hợp đồng/hồ sơ: đều đạt. Dữ liệu hiện có trong kho vẫn chủ yếu là bảng tổng hợp; chưa được dùng để giả lập kết quả cho 3 chế độ mới.
- Việc còn phụ thuộc bên ngoài: người dùng cần giữ TradingView/Pine Editor để xác nhận native compile và cung cấp/cho phép lấy OHLC thô từ đúng feed. Sau khi có, chạy lần lượt `Bắt nhịp mạnh`, `Cân bằng`, `Bảo toàn`, so sánh với secPhan, rồi walk-forward; không nâng mặc định trước khi release gate mở.

#### Bảng việc phải làm — triển khai đến cùng

| Giai đoạn | Việc | Trạng thái / điều kiện hoàn tất |
|---|---|---|
| A | Giữ nhánh `forPhan` độc lập, fetch trước khi sửa, không force-push | Đã làm; remote sạch |
| B | Pine nhận diện `forPhan v1.0.0`, 7 khung, alert riêng, 3 chế độ advisory | Đã làm; cần native compile xác nhận |
| C | Chuẩn hóa Event Engine, risk/TP/SL mô phỏng và chính sách mã → loại → khung | Đã làm; chưa nối mặc định vào exit lõi |
| D | So sánh tín hiệu secPhan–forPhan cùng dataset, đo latency/recall/bổ sung/bỏ sót | Đã làm bộ công cụ; cần dữ liệu OHLC thật |
| E | Cổng dữ liệu: feed, mã, khung, thời gian, warm-up, phí, slippage, lookahead | Đã làm; từ chối dữ liệu tổng hợp thiếu OHLC |
| F | Chạy 3 chế độ Bắt nhịp mạnh/Cân bằng/Bảo toàn trên cùng dữ liệu | Chưa đủ OHLC thô |
| G | Walk-forward: in-sample → validation → out-of-sample, không chọn theo OOS | Chưa chạy; bắt buộc trước đổi mặc định |
| H | Native compile và kiểm trực tiếp ít nhất ETHUSDT/XAUUSD/COST | Chưa có biên bản native mới |
| I | Soát giao diện, alert, nhãn không che nến, giới hạn Basic | Chờ H |
| J | Chốt cấu hình tốt nhất theo recall + precision + expectancy + DD, không chỉ lợi nhuận | Chờ F/G/H |
| K | Tag/release `forPhan v1.0.0`, giữ secPhan làm rollback | Chưa phát hành |

Mỗi lần tiếp tục phải làm phần đầu tiên còn thiếu trong bảng, cập nhật trạng thái và commit vào nhật ký. Không chuyển sang bước sau chỉ vì bước trước khó hoặc chưa có dữ liệu.

#### Kiểm tra triển khai toàn bộ — 18/12/2026

- Đã chạy lại 28 test `test_forphan*.py` và 56 test hợp đồng/hồ sơ: **84/84 đạt**.
- Release gate hiện trả về `ready = false`, bị chặn đúng 4 biên nhận: `native_compile`, `raw_ohlc`, `comparison`, `walk_forward`.
- Nhánh local khớp `origin/forPhan`, không có thay đổi chưa commit.
- Không đánh dấu hoàn tất bốn mục trên khi chưa có bằng chứng TradingView/OHLC; đây là blocker dữ liệu/thực thi, không phải bỏ qua việc.

#### Xác nhận TradingView — 18/12/2026

- Người dùng xác nhận `forPhan v1.0.0` hiển thị đúng trên TradingView với `BTCUSD`, khung `45 phút`.
- Đã ghi biên bản `kiem-thu/chi-bao/native-forphan-1.0.0.json`, đối chiếu source commit `1a93c2e`.
- Phạm vi xác nhận chỉ là indicator render trên chart; chưa coi là bằng chứng hiệu quả, lợi nhuận, walk-forward hoặc an toàn giao dịch.
- Workspace mới không phải Git root; repo chính nằm tại thư mục con `forPhan`, nhánh `forPhan`, remote đúng GitHub.

#### OHLC thô Binance — 18/12/2026

- Thêm `scripts/download_binance_ohlc.py` để tải klines công khai từ Binance Spot, kiểm tra liên tục/quan hệ OHLC và lưu metadata.
- Đã thu `BTCUSDT` và `ETHUSDT`: 17.280 nến 15m mỗi mã, tạo 5.759 nến 45m từ đúng ba nến 15m liên tiếp; không nội suy, nhóm thiếu bị loại.
- Dữ liệu đã qua cổng schema/warm-up/lookahead. Đây mới là biên nhận dữ liệu; chưa phải kết quả comparison hoặc walk-forward.


### Phương án triển khai tiếp (trước là docs/FORPHAN-KE-HOACH-TRIEN-KHAI.md)

#### Phương án được chọn

1. Giữ `forPhan` và `secPhan` độc lập; dùng cùng dữ liệu, provider, timezone,
   phí, slippage và quy tắc vào/thoát.
2. Dùng raw OHLC Binance cho `BINANCE:BTCUSDT` và `BINANCE:ETHUSDT` 45m.
   Khung 45m được tạo từ ba nến 15m liên tiếp; giữ lại cả nguồn 15m.
3. Port các biểu thức Pine có ảnh hưởng tín hiệu sang Python theo từng lớp:
   Supertrend/ATR → EMA/volume/momentum → breakout → Event Engine → trade
   evaluator. Mỗi lớp phải có fixture và test, không dùng proxy để mở gate.
4. Với `OANDA:XAUUSD` và mã Mỹ, chỉ chạy khi có OHLC đúng provider; không
   dùng Binance hay nguồn khác để thay thế.
5. Chạy 3 mode trên cùng cửa sổ dữ liệu, chọn tham số chỉ trên in-sample,
   khóa lại ở validation, rồi báo cáo out-of-sample.

#### Điều kiện dừng

- Không có raw OHLC đủ warm-up hoặc có gap: dừng dataset đó.
- Tín hiệu Python không khớp fixture/Pine: dừng comparison.
- Thiếu comparison hoặc walk-forward: không tag/release `forPhan v1.0.0`.

Kiểm tra nhanh bằng `python3 scripts/forphan_gate_report.py`.

Môi trường kiểm thử nghiên cứu dùng `python3 -m pip install -r
requirements-research.txt`; các dependency này chỉ phục vụ kiểm thử/phân
tích, không thay thế biên dịch Pine trên TradingView.

#### Signal export

`tradingview/secPhan.pine` có ba plot ẩn dành cho xuất dữ liệu chart:
`forPhan export event code`, `forPhan export event price` và `forPhan export
event time`. Bit code được ghi ngay trên nến phát sinh sự kiện. Sau khi dán
file mới vào Pine Editor và compile, dùng chức năng Export chart data để lấy
CSV; không dùng giá nhìn trên màn hình thay thế cho CSV. CSV đó là đầu vào cho
`scripts/compare_signal_exports.py` sau khi tách thành event rows.

#### Tiêu chí chọn mặc định

Không có một mode “tối ưu nhất” chung chỉ từ BTC/ETH hoặc từ proxy. Bộ chọn
chỉ cho phép đề xuất mặc định khi cùng một mode đồng thời đạt OOS expectancy
 dương, PF > 1, drawdown dưới ngưỡng, có comparison đo được và vượt secPhan ở
 mọi context đã đăng ký. Nếu các mã chọn mode khác nhau, giữ mặc định an toàn
 và báo `NO_DEFAULT`; cấu hình theo mã được ưu tiên.

<a id="robphan"></a>

## robPhan

- **18/12/2026 12:25 — đã chốt đủ thiết kế, chờ «làm»** (đang tạm dừng, người dùng ưu tiên secPhan). Kế hoạch dưới đây là việc làm khi người dùng nói «làm».

### Kế hoạch triển khai robPhan 1.0.0 (ghi 18/12/2026 12:25, CHƯA LÀM)

**Đã chốt:** sàn Exness; trần sụt vốn 30% (đo ngoài mẫu); danh mục EURUSD, GBPUSD, USDJPY, XAUUSD, BTCUSD + US500, US30, USTEC; vốn là ô nhập EA; khung ≥ 45m; chọn tham số walk-forward (dò 2 năm, kiểm 6 tháng kế, trượt); demo ≥ 2 tuần trước tiền thật. Học từ dự kiến: secPhan v2.1.1 (logic = 2.1.0, Supertrend theo loại × khung), forPhan (quy trình in-sample/validation/out-of-sample).

**Điểm kỹ thuật phải xử lý (phân tích 12:25):**
1. **MT5 không có khung 45m** (chỉ M1…M30, H1, H2, H3, H4, H6, H8, H12, D1). EA tự gộp 3 nến M15 thành nến 45m, mốc nến tính theo giờ UTC giống TradingView (giờ máy chủ Exness là GMT+0; Dukascopy UTC). Phải kiểm mốc nến 45m của EA khớp chart TV cùng mã trước khi chạy demo.
2. **Lot nhỏ nhất 0,01 với vốn nhỏ:** vàng, chỉ số và BTC có thể không đặt được lệnh đủ nhỏ để giữ rủi ro một lệnh trong mức cho phép. Quy tắc: lệnh nào ở 0,01 lot vẫn vượt rủi ro tối đa thì **bỏ qua, không làm tròn lên**; bộ mô phỏng đếm số lệnh bị bỏ và báo mã nào không hợp với vốn hiện tại. Khi vốn tăng, mã tự được mở lại.
3. **Rủi ro và trần sụt vốn:** rủi ro mỗi lệnh mặc định 1% (dò 0,5–2% trong walk-forward); tổng rủi ro mở tối đa ~4%; giới hạn mã cùng chiều USD (EURUSD/GBPUSD/USDJPY tương quan cao). **Cầu dao:** sụt từ đỉnh vốn chạm ~25% thì giảm nửa rủi ro, chạm 30% thì ngừng mở lệnh mới, chờ người dùng xem lại. Đòn bẩy tài khoản Exness có thể rất cao; EA tự giới hạn ký quỹ dùng (ô nhập), không dựa vào đòn bẩy sàn.
4. **Phí và swap theo đặc tả Exness:** spread theo mã × giờ (rộng lúc mở phiên Á và quanh 05:00 giờ VN rollover), phí hoa hồng theo loại tài khoản, swap qua đêm và ngày swap ba lần (ngoại tệ/vàng thứ Tư; chỉ số và crypto theo bảng Exness, crypto tính cả cuối tuần). Mô phỏng dùng bảng đặc tả ghi trong kho (không có số dư); EA đọc spread/swap thật bằng SymbolInfo, ghi nhật ký để đối chiếu với giả định mô phỏng trong 2 tuần demo. Kiểm thêm trượt giá (slippage) giả định 0,5–1 spread.
5. **Dữ liệu:** ngoại tệ, vàng, chỉ số: Dukascopy (UTC); BTC: data.binance.vision. Giá Exness lệch nguồn (BTC Exness chạy cả cuối tuần, chỉ số có giờ nghỉ khác) → chỉ dùng mốc nến và hướng tín hiệu từ nguồn, phí/swap từ đặc tả Exness. Không lưu nến vào kho. Cuối tuần và khoảng trống giá (gap) phải mô phỏng: SL khớp tại giá mở cửa nếu gap qua SL.
6. **Tín hiệu:** chuyển logic secPhan v2.1.1 sang Python và MQL5. **Kiểm khớp 3 bên** trên cùng đoạn dữ liệu: lệnh Python = lệnh MT5 Strategy Tester (xuất CSV) = tín hiệu secPhan trên TV. Lệch thì sửa trước khi đo lợi nhuận.
7. **Tham số dò trong walk-forward** (thay cho các câu hỏi chờ của bản nháp cũ, chọn bằng số liệu ngoài mẫu thay vì hỏi): lọc tham chiếu bật/tắt; hồ sơ theo mã hay theo loại; SL k×ATR (2–3); dời SL hoà vốn +1R/+1,5R hoặc kéo theo ATR; vàng vào sớm theo nến nhấn chìm/búa + khối lượng; phân bổ rủi ro theo mã. Giữ ít tham số, chọn vùng tham số ổn định (lân cận cũng lời) chứ không chọn một điểm đỉnh.
8. **Chỉ tiêu chọn:** lợi nhuận năm sau phí + swap cao nhất với sụt vốn ngoài mẫu ≤ 30%; báo kèm số lệnh, tỷ lệ thắng, R trung bình, tháng lỗ dài nhất, từng mã và từng năm. Mã nào âm sau phí ngoài mẫu thì bỏ khỏi rổ 1.0.0.
9. **Dịch .ex5 và chạy demo:** môi trường Claude không có MetaEditor → người dùng dịch bằng MetaEditor (MT5 Exness có bản macOS). EA cần máy bật liên tục: Mac để chạy suốt hoặc VPS (Exness có VPS miễn phí khi đủ điều kiện tài khoản). Workflow CI chỉ kiểm mô phỏng Python, không dịch MQL5.
10. **Cổng phát hành `robPhan-v1.0.0`** (đủ 4 biên nhận): (a) kiểm khớp tín hiệu 3 bên; (b) walk-forward ngoài mẫu đạt chỉ tiêu mục 8; (c) dịch .ex5 không lỗi, chạy Strategy Tester khớp mô phỏng; (d) demo ≥ 2 tuần, phí/swap/trượt giá thực tế không xấu hơn giả định quá 20%.

**Hỏi người dùng khi bắt đầu làm:** (a) loại tài khoản Exness (Raw Spread/Zero/Standard) cho từng nhóm mã và tài khoản có miễn swap (Swap-free) không; (b) chạy demo trên Mac hay VPS; (c) có viết hướng dẫn cài đặt/PDF cho 1.0.0 không (CLAUDE.md: hỏi mỗi bản mới).

**Thứ tự làm:** bảng đặc tả Exness + bộ tải dữ liệu → mô phỏng Python có phí/swap/gap → chuyển tín hiệu secPhan + kiểm khớp → walk-forward theo thứ tự 5 loại (Ngoại tệ → Vàng → Crypto → Chỉ số; Việt Nam không áp dụng cho MT5) → EA MQL5 cùng đặc tả → người dùng dịch, Strategy Tester → demo 2 tuần → phát hành.

- **18/12/2026 11:20 — robPhan mới đang ở bước thiết kế:** bản thiết kế ở Phần 0 mục 11:05–11:20 (Claude Doc). Sàn chính: Exness (người dùng đang dùng; rẻ nhất trong so sánh 03/2026). Chưa viết mã; chờ chốt trần sụt vốn, danh mục, vốn, nguồn dữ liệu Mỹ, rồi người dùng nói «làm».
- **18/12/2026 11:03:** người dùng giao xây **robPhan mới hoàn toàn**, dựa trên secPhan và forPhan, mục tiêu hiệu quả tối ưu và lợi nhuận cao nhất. Mỗi bản robPhan ghi «Học từ» bản nào của secPhan/forPhan.
- Trước đó: 10:41 bỏ hẳn robPhan, nhánh `robPhan` xoá 10:47 (xem Phần 0). Robot MT5 cũ (theo secPhan 3.5.0, kiểm thử s1–s78 có phí) còn ở tag `luu-tru-v3`/`luu-tru-v1`; bản nháp robPhan 1.0.0 sáng 18/12 còn ở PR #54 (`refs/pull/54/head`, tệp `mt5/robPhan.mq5`).
- Ghi chú dưới đây chép từ nhật ký của bản nháp 1.0.0 (nhánh `robPhan`, PR #54) để robPhan mới dùng làm đầu vào: câu hỏi chờ chốt, việc chờ từ robot cũ, điều đã thống nhất (tài khoản demo Pepperstone, cộng R sau phí + swap). Ghi chú robot 11/12 (`robPhan-ghi-chu.md`) ở Phần 0 mục 17/12 16:33.

### Ghi chép bản nháp robPhan 1.0.0 (18/12/2026 sáng, đã bỏ)


#### 18/12/2026 10:31 — đủ 5 loại mã, Việt Nam sau cùng
- Người dùng: «Sửa lại, việt nam là sau cùng, đủ 5 nhóm theo thứ tự đã thống nhất». Thứ tự đã thống nhất ở secPhan (16/12 22:11): Ngoại tệ/CFD → Vàng/bạc → Crypto → Cổ phiếu Mỹ + Chỉ số → Cổ phiếu VN sau cùng. Quy tắc cũ «chỉ lấy và lưu dữ liệu Việt Nam» đã bị thay (secPhan 16/12) bằng «đủ 5 loại, Việt Nam sau cùng».
- Đã sửa robot: ô Loại mã đủ 5 loại theo thứ tự trên (thêm Cổ phiếu VN: chỉ MUA, chỉ số hai chiều, tham chiếu Ngày); LOGIC.md mục 1 thành bảng 5 loại. Kiểm thử robot sẽ theo cùng thứ tự, Việt Nam sau cùng.

#### 18/12/2026 10:21–10:30 — làm lại robPhan từ đầu, bản 1.0.0
- Người dùng mở thread «Xây robPhan». Chọn hướng: xây robot theo tín hiệu secPhan 2.1.0 (thay cho chạy demo bản cũ trước, hay làm danh sách chờ trên bản cũ).
- Kho riêng phucduckhanh/robPhan: kiểm qua GitHub API, chỉ có nhánh main ở 06cb91d, trùng đầu nhánh `robPhan` cũ; không tag, Release, issue, PR. Báo người dùng xoá được (người dùng tự xoá ở Settings).
- Người dùng: «Toàn bộ nhánh robPhan dọn sạch hoặc xoá tạo lại thành bản mới», «bắt đầu ver đầu tiên», «xoá hết cái cũ». Đã làm: xoá toàn bộ tệp cũ (robot theo secPhan 3.5.0, kiem-thu s1–s78, tài liệu chép từ secPhan); bản mới đánh số robPhan 1.0.0. Lịch sử git cũ vẫn còn trước commit dọn (Claude không được đẩy ép nhánh). Thử tạo tag lưu trữ `luu-tru-robPhan-v1` nhưng bị chặn đẩy tag.
- «ghi nhật ký lấy ver theo cùng ver của secPhan»: Claude hiểu là đánh số 2.1.0 theo secPhan, người dùng «Không đúng rồi», rồi «bắt đầu ver đầu tiên». Đang dùng: số bản A.B.C cùng cách của secPhan, robPhan đếm từ 1.0.0; nhật ký cùng cấu trúc NHAT-KY của secPhan. Chờ người dùng xác nhận.
- robPhan 1.0.0 viết lại `mt5/robPhan.mq5` (giữ phần vốn/rủi ro/thông báo/nhật ký lệnh/đóng lỗi thử lại từ robot cũ). Chưa dịch được trong môi trường Claude (không có MetaEditor).

### Phần A — Trạng thái và việc chờ

**Trạng thái (18/12/2026):** robPhan 1.0.0 trên nhánh, chưa dịch .ex5, chưa kiểm thử sau phí, chưa chạy demo Pepperstone. Logic: docs/LOGIC.md.

**Câu hỏi chờ người dùng chốt:**
1. Lọc tham chiếu: robot 1.0.0 mặc định TẮT cho khớp secPhan 2.1.0. Robot cũ (11/12, mục 60b secPhan) giữ lọc 3 giờ/4 giờ vì an toàn. Giữ tắt hay bật?
2. Hồ sơ theo mã (XAUUSD/ETH 45' 14/2) đo trên OANDA/Binance, robot chạy giá Pepperstone: dùng (mặc định) hay chỉ dùng theo loại?
3. SL bảo hiểm: k×ATR như robot cũ (vàng 3, crypto 2) hay 2,5 ATR cho cả 3 mã?
4. Kiểm thử sau phí + swap theo thứ tự 5 loại (Ngoại tệ/CFD → Vàng/bạc → Crypto → Mỹ + Chỉ số → Việt Nam sau cùng): bắt đầu khi người dùng nói «làm». Nguồn nến: Dukascopy (ngoại tệ, vàng/bạc, chỉ số), data.binance.vision (crypto), dữ liệu VN sẵn có của secPhan; không lưu nến vào kho.
5. Có viết hướng dẫn cài đặt/sử dụng robPhan 1.0.0 không?

**Việc chờ khác (từ robot cũ, chưa kiểm lại với logic mới):**
- Dời SL khi lệnh có lời (người dùng 11/12): kiểm các kiểu hoà vốn +1R/+1,5R, kéo theo k×ATR; lưu ý kéo sát đường Supertrend trong nến bị quét (robot cũ: +149R so với +425R).
- Vàng vào sớm khi nến nhấn chìm/búa + khối lượng > 1,5–2 lần MA20 + cùng tham chiếu (robot cũ: +20 đến +88R, crypto không lợi).
- Xem lại phân bổ 50/30/20 (BTC nhạy mốc nến 45').
- Lọc danh sách mã theo lợi nhuận sau phí + swap (chọn mã vào rổ, tỷ trọng).
- Dịch .ex5: workflow chỉ chạy tay và nằm trên nhánh robPhan (GitHub chỉ cho bấm chạy tay workflow có ở nhánh mặc định), nên dễ nhất là người dùng dịch bằng MetaEditor trên máy Windows.
- Chạy demo Pepperstone, đối chiếu lệnh với secPhan 2.1.0 trên TradingView (cùng mã, khung 45').

### Phần 1 — Đã thống nhất
- robPhan = robot MT5 tự giao dịch theo tín hiệu secPhan; phần vốn, rủi ro, phí, swap, phân bổ, kiểm thử sau phí ở đây (secPhan không có).
- Tài khoản: demo Pepperstone MT5 (bản MT5 riêng của Pepperstone, máy chủ Pepperstone-Demo, máy Windows bật liên tục). Tài khoản TradingView của Pepperstone không thấy lệnh MT5. Lệnh robot chốt tay được bằng app MT5 điện thoại.
- Thống kê cộng R từng lệnh sau phí + swap; chọn phương án lời cao nhất, kiểm theo năm và nhiều mốc nến.
- Bản đầu tiên của nhánh làm lại: robPhan 1.0.0 (18/12/2026), tag `robPhan-vX.Y.Z`.

# Lịch sử secPhan (giữ nguyên các phần cũ của nhật ký secPhan)

<a id="phan-a-trang-thai"></a>

## Phần A. Trạng thái và tiếp nối (trước là TIEP-NOI.md)

### ĐỌC TRƯỚC — trạng thái 18/12/2026 10:30 (thay các dòng trạng thái cũ bên dưới)

- **Bản hiện hành: secPhan 2.1.2** (18/12/2026, [hiển thị]: ô Xu hướng co theo cỡ chữ, ADX14 bối cảnh; logic = 2.1.0: Supertrend theo loại × khung, Mỹ + Chỉ số 4h 20/5, Crypto 45m 10/2,5; đợt 9; 2 ô này thoát theo khung xem — đợt 10 xác nhận). Token ~97.890/100.256 (trống ~2.360). Đợt 8: bộ lọc vào lệnh không ổn định, giữ phần vào. Từ 2.0.0 đánh số SemVer, tag `vX.Y.Z`; bản 1.x giữ tag `secPhan-1.x`; bản lưu dạng tag `luu-tru-v1/v2/v3`.
- Mã: `tradingview/secPhan.pine`; hướng dẫn đầy đủ docs/HUONG-DAN.md (sinh PDF: `python3 scripts/huong_dan_pdf.py X.Y.Z`, build hiện vẫn đòi PDF — chỉ sinh khi người dùng đồng ý làm hướng dẫn cho bản đó, 18/12 07:11; 2.1.0: người dùng chọn có (07:15)); lịch sử docs/LICH-SU.md; logic docs/LOGIC.md.
- **TradingView của người dùng:** script đã lưu duy nhất «secPhan 2.1.2» (bản 232; 231 = 2.1.1, 230 = 2.1.0, 229 = 2.0.0 trong lịch sử). Chart OANDA:XAUUSD 15m chạy v2.1.1, «Hiện lịch sử» bật, lề phải mặc định TV (10 nến), bảng thông tin chữ Nhỏ + rộng 30%; bố cục đã lưu. Bản mới: mở script qua nút Source code của chart (hoặc Pine Editor → Recently used) → dán đè → Save → Rename «secPhan X.Y.Z» → kiểm chart → lưu bố cục. Không Publish. **TV chỉ 1 phiên/tài khoản:** Claude dùng trình duyệt khác sẽ ngắt Chrome của người dùng (18/12: chart lệch, không chạy theo nến) → làm trên Chrome của người dùng, hoặc hỏi trước và đóng phiên khi xong.
- **Pine sát trần 100.256 token** (2.0.0 phải nén): thêm gì cũng phải rút chữ/gom hàm; giữ kiểu simple cho tham số request.security_lower_tf.
- **Nghiên cứu TV** (VN sau cùng, chỉ dữ liệu TV): đợt 3 công cụ + giờ biến động; đợt 4 thoát khung nhỏ; đợt 5 mô hình; đợt 6 đo lại mọi lựa chọn; **đợt 7 thoát theo mã → loại** (KET-QUA-TV-DOT7.md).
- **Kho nhiều dự án (16:42):** main = secPhan; nhánh `forPhan` (dự án mới, từ 2.0.0), `robPhan` (robot MT5); bản lưu là tag `luu-tru-v1` 1.10.0, `luu-tru-v2` 2.0.0, `luu-tru-v3` 3.5.0 (17:03, không còn nhánh lưu trữ). Chạy độc lập; tag riêng `forPhan-v…`, `robPhan-v…`.
- Góp ý bảng 14:11 ĐÃ LÀM 17:05, giữ số 2.0.0 (người dùng 16:51). Để sau: phối hợp nhiều chỉ báo (điểm E).
- Cách đo lại: `python3 nghien-cuu/tao_dot6.py` → dán `nghien-cuu/dot6/tradingview_dot6.pine` vào Untitled indicator → đổi ô cài đặt bằng TradingViewApi, đọc dòng `DOT6|` ở Pine logs → `nghien-cuu/dot6/tong_hop.py`.
- Quy tắc: tiếng Việt; chỉ sửa khi người dùng nói «làm»/«triển khai»; mỗi trao đổi ghi Phần 0; giữ mọi bản cũ; từ 2.0.0 tag `vX.Y.Z` (bản 1.x giữ tag `secPhan-1.x`).

### Đã ưng — kiểm trước mỗi bản (người dùng 13:06: «làm đâu ghi chú đó để còn nhớ những gì đã ưng và thống nhất»)

So mã với bản trước (`git diff <tag trước> -- tradingview/secPhan.pine`), rồi kiểm từng dòng dưới đây trên chart TV. Lỗi nào thấy: ghi Phần 0, sửa trước khi phát hành. Điều mới được ưng: thêm vào đây.

*Bảng thông tin*
1. Tiêu đề «secPhan vX.Y.Z» trái; «MÃ · khung» sát mép phải, khung viết kiểu TV (1m, 5m, 15m, 1h, 4h, 1D).
2. Hàng Xu hướng: 7 ô chọn/bật, mặc định 1m/5m/15m/45m/4h/1D (1W tắt), ô rộng đều không ô trống, xếp nhỏ→lớn, nền khác ở khung đang xem, ↑ xanh tăng / ↓ đỏ giảm.
3. Dòng Tham chiếu riêng: **ô khung tham chiếu chuẩn theo nhóm có mũi tên** (vd «4h ↑») + ô «Chỉ xem/Lọc» (lỗi 1.10.0: ô khung trống).
4. Viết đủ tên, không viết tắt: «Supertrend» (không «ST», có từ 2.0.0), «quy chiếu/tham chiếu» (không QC); không chữ «gợi ý».
5. Dòng Tín hiệu ghi khung thực tế và quy tắc đang dùng (vd «45m · thoát 15m · theo loại Crypto: …» / «theo mã: đo …»); Trạng thái có «đang âm x%», «khung nhỏ ngược»; dòng Giờ biến động; Mô hình (khi bật).
6. Nền bảng trong (90%), không che nến/chỉ báo; bảng hướng dẫn cũng nền trong; bản quyền tím trên phải, tooltip email/telegram.
7b. Không có dòng Nguồn (sàn:mã trong tooltip); Tín hiệu dài thì xuống 2 dòng; Giờ sàn, Lịch phiên, Giờ biến động ghi theo **giờ VN**, chữ dễ hiểu (không «0.9×»).
7. Rê nhãn trái: ý nghĩa; rê kết quả phải: số liệu. Chữ trên chart ngắn 1–2 dòng, chi tiết trong tooltip.

*Vẽ trên chart*
8. Cột khuyến nghị bên phải như 3.5.0: mũi tên ngang thẳng đúng giá, chỉ trùng/quá gần mới góc vuông, không chéo; mũi tên cách nến cuối 1 nến.
9. Nhãn SL cam «SL giá (%)», TP có %; vùng SL cam; vùng mục tiêu 5 phần đậm→nhạt, không chữ 1/5; vạch chấm mảnh ở mỗi mức.
10. Vùng SL/TP bắt đầu đúng nến tín hiệu, **dừng ở nến cuối** (không vẽ quá nến hiện tại); đường TP/SL bậc thang, cập nhật từng nến.
11. Nhãn vào/đóng sát nến, không chèn nhau, không chèn nến; MUA dưới, BÁN trên; SL/TP tạm trong nến nét đứt màu khác.
12. Lịch sử mặc định ẩn; giá trục phải tắt mặc định; Supertrend/EMA50/200 bật.
12b. Chart: lề phải **mặc định TV (10 nến)** (18/12 10:20, bỏ 50% của 07:28); bảng thông tin «Cỡ chữ» Nhỏ, «Độ rộng các bảng» 30% (18/12 07:28–07:30).

*Lựa chọn và mặc định*
13. Menu: lựa chọn trước, thông số số để dưới. Ô tích 1m riêng cho BUY/SELL/thoát; 1m vào chỉ cùng chiều Supertrend khung xem.
14. Thoát khung nhỏ mặc định «Theo mã → loại» (2.0.0, đợt 7); «Khung nhỏ cùng đảo» Tắt; lọc tham chiếu tắt; Mô hình mặc định tắt, «Mô hình hiện» Theo nhóm; Cá nhân hoá bật (4 hồ sơ).
15. Không vốn, phí, đòn bẩy, lợi nhuận tiền; 5 loại mã như 3.5.0; calc_bars_count 2500.
15c. Hướng dẫn đầy đủ (HUONG-DAN.md + PDF): **hỏi người dùng khi xây bản mới**, không tự làm mặc định (18/12 07:11; thay luật 17/12 13:33 «mỗi bản kèm PDF»). Bản không làm hướng dẫn thì Release không kèm PDF mới.
15b. Phân loại mã chỉ 5 loại như 3.5.0, không chia nhóm/ngành con; mặc định riêng chỉ theo mã đã đo, còn lại theo loại (13:31).

*Sau khi phát hành*
16. Dán đè script đã lưu trên TV, Save, đổi tên «secPhan X.Y.Z» (người dùng có thể bảo giữ số cũ, như 17/12 16:51), chart chạy bản mới, giữ «Hiện lịch sử» BẬT, lưu bố cục. Không Publish.


**Chỉ dẫn mới nhất sau phát hành: kế hoạch nghiên cứu tiếp theo CHƯA BẮT ĐẦU.** Người dùng yêu cầu ghi vào GitHub để làm lần sau, “hiện chưa làm”. Lần cập nhật tài liệu này không chạy nghiên cứu TV, không thu/đo dữ liệu mới, không đổi tham số hoặc phát hành. Khi người dùng yêu cầu tiếp tục nghiên cứu, triển khai [kế hoạch đã ghi](#phan-b-ke-hoach). Chỉ dẫn này ưu tiên hơn các đoạn cho phép chủ động nghiên cứu/build trước đây.

Đọc tiếp đầu [NHAT-KY.md](#phan-1), [hướng dẫn sử dụng](secPhan/docs/HUONG-DAN.md), [LOGIC.md](secPhan/docs/LOGIC.md) và [KET-QUA-TV.md](secPhan/docs/KET-QUA-TV.md). Giữ các lựa chọn đã chốt, không yêu cầu người dùng nhắc lại.

**[Để sau 2.0.0 — điểm E 17/12]** **Bổ sung14/12/2026, chưa làm:** thêm phép thử RSI + CCI + Stochastic theo vùng/cắt ngưỡng/điều kiện đồng thời, có/không khối lượng, để đo cải thiện định hướng và đánh đổi nhiễu/độ trễ/bỏ nhịp theo nhóm/mã. Xem [mục7 kế hoạch](#7-ý-tưởng-bổ-sung-14122026-rsi--cci--stochastic--khối-lượng). Chưa thêm chỉ số/bộ lọc, đổi ngưỡng hoặc mặc định trong bản hiện tại.

**[Để sau 2.0.0 — điểm E 17/12]** **Mở rộng14/12/2026, chưa làm:** nghiên cứu nhiều bộ chỉ báo có công thức chuẩn/kiểm được, so sánh từng thành phần và phối hợp, hiệu chỉnh theo loại/nhóm/mã/nguồn/khung/phiên. Không chỉ giới hạn RSI–CCI–Stochastic. Danh sách họ ứng viên, cách kiểm và lưu kết quả ở mục8 kế hoạch; chưa chọn bộ thắng hoặc sửa mặc định.

**[ĐÃ LÀM 1.7.0–1.8.0 — ghi 17/12]** **Bổ sung14/12/2026, chưa làm:** nghiên cứu cảnh báo/thoát sớm khi các khung nhỏ cùng giảm trước ST4h đảo (và đối xứng cho SELL); đo riêng tín hiệu đang lỗ vì LTF cũ chỉ thoát sớm khi còn lời. Tách nghĩa “Giữ, còn khoẻ” khỏi lời/lỗ và khuyến nghị giữ giao dịch thực. Xem mục9 kế hoạch; chưa sửa logic/nhãn hoặc tạo alert.

**[ĐÃ LÀM 1.7.0–1.8.0 — ghi 17/12]** **Chốt bổ sung14/12/2026, chưa làm:** bản sau nghiên cứu một lựa chọn thoát sớm **cả khi đang lỗ**, khi khung nhỏ đồng thuận giảm trước ST4h đảo; tách khỏi lọc vào và LTF cũ yêu cầu còn lời. Thử bật/tắt theo nhóm/mã, đo thoát nhầm và bỏ lỡ nhịp hồi; chưa chốt ngưỡng/mặc định. Chi tiết ở phần bổ sung mục9 kế hoạch.

**[ĐÃ LÀM 1.7.0–1.8.0 — ghi 17/12]** **Chốt14/12/2026: bố cục cũng CHƯA LÀM.** Ghi mục10 kế hoạch: chuyển4hR/khung tham chiếu xuống Tham chiếu, tách ô khung và Chỉ xem/Lọc có màu hướng; cho phép thêm/chọn khung khác ở hàng Xu hướng. Người dùng yêu cầu làm sau; đã hoàn lại mã bố cục thử, giữ nguyên Pine hiện tại.

**[ĐÃ LÀM 1.7.0–1.8.0 — ghi 17/12]** **Bổ sung chốt14/12/2026, CHƯA LÀM:** hàng Xu hướng cho chọn và bật/tắt từng khung độc lập; mặc định giữ1m/5m/15m/45m. Tham chiếu hiển thị riêng ở dưới. Yêu cầu này xác định danh sách mặc định còn để mở ở mục10; chưa sửa mã hoặc phát hành.

**[ĐÃ LÀM 1.7.0–1.8.0 — ghi 17/12]** **Bổ sung14/12/2026, CHƯA LÀM:** các khung chọn/bật xếp theo thời lượng nhỏ→lớn; khung đang xem có nền khác; mũi tên tăng xanh/giảm đỏ áp dụng cả hàng Xu hướng và ô Tham chiếu riêng. Giữ mặc định1m/5m/15m/45m, xem bổ sung mục10 kế hoạch. Chỉ ghi chú, không sửa mã hiện tại.

### Trạng thái thực tế

- **Đã phát hành 1.4.0 lúc 22:11:03 ngày 13/12/2026**, PR3, merge `aeac99c02bb97d9d057b2224b734b02c84460663`. [Release](https://github.com/phucduckhanh/secPhan/releases/tag/secPhan-1.4.0). Tải lại lúc 22:12:07 kiểm outer SHA và đủ 37 tệp manifest đạt, commit sạch/native hash khớp. [Biên bản tải lại](secPhan/docs/kiem-chung-1.4.0/release-verification.json). Giữ bất biến 1.3.0/1.3.1 và mọi bản cũ.
- Chỉ nghiên cứu **TradingView**, giữ đúng provider:ticker/khung/phiên/múi giờ. Các ý Exness, Pepperstone và tài khoản đã bị người dùng rút lại. VN nghiên cứu sau cùng, không lấy mới intraday.
- **Cá nhân hoá (khảo sát TV) mặc định bật**, tắt về tham số tay/cơ sở. Bốn hồ sơ: OANDA:XAUUSD 45m ST14/2; OANDA:XAGUSD 45m ST7/3; BINANCE:ETHUSDT 45m ST14/2; BATS:COST 1D ST14/2. Chỉ biểu đồ chuẩn, phiên regular và chiều đã đo; lọc tham chiếu/thoát LTF riêng tắt. Mỗi request dùng hồ sơ đúng khung của nó. Ngoài phạm vi dùng cơ sở, ghi rõ trên bảng. Chưa có bằng chứng tối ưu ngoài mẫu.
- Đã lưu **51 ngữ cảnh × 9 ST × 3 đoạn = 1.377 dòng**, thêm **20 ngữ cảnh × 9 ý tưởng vào sớm = 180 dòng**. Bằng chứng gốc/CSV ở `docs/kiem-chung-1.4.0`; công thức `nghien-cuu/tradingview_profiles.pine` và `tradingview_research.pine`. Báo cáo tái tạo bằng `python3 scripts/analyze_tv_profiles.py`, kiểm bằng `--check`.
- Có danh mục **31 cổ phiếu / 15 nhóm**, nguồn thực BATS/Cboe One khi TV chuyển feed. Đã đo AVG30 và đặc thù 60 phiên: giá×KL, CV KL, ATR%, gap/ATR. Chưa xếp hạng lợi nhuận. Không áp tham số COST sang cả ngành.
- Đã có biên bản native **1.4.0** cho mã cuối `d07e5cd`, SHA256 `c0aeb63bbe73a5391398a61c0431bb3ea8e40366837a8651c127919db2bc4735`. Đối chiếu nội dung GitHub trùng mã thử, lưu và reload giữ indicator2500 bars trên ETH45m. Đã hợp nhất/phát hành và tải kiểm hash. Chi tiết giới hạn ở `native-1.4.0.json`.

### Bổ sung mới nhất khi kiểm native

Cài đặt theo ảnh hưởng: Tín hiệu/Cá nhân hoá → lọc → thoát/mục tiêu → tham số → hiển thị, khuyến nghị làm mặc định và đứng đầu; không biến thứ tự các lựa chọn chưa đo thành thứ hạng hiệu quả. Tên mã ở tiêu đề bảng căn phải, secPhan version đậm, nhãn cột trái đậm rõ. Hình thức khác để sau.

Mã88e7879 đã compile và render BTC/ETH45m, ETH profile ON14/2/OFF10/3 đúng; sau đổi input gặp giới hạn thời gian Basic. Đang giảm từ3 ST xuống1 ST/ngữ cảnh và dừng tìm TP ngay khi có đáp án. Sau sửa kiểu simple và adapter riêng, bản cuối d07e5cd đã chạy kiểm nguồn1m/bốn hồ sơ/ngoài phạm vi/vùng4h và1M; có48 bài kiểm, gồm10.000 ca bất biến tìm TP. Bản cũ đã gỡ khỏi chart, bản mới lưu/reload được. Không dùng lỗi hoặc kết quả của bản trung gian làm biên bản đạt mã cuối.

### Các yêu cầu phải giữ

- Mục tiêu: đo rồi điều chỉnh từng chỉ số theo loại thị trường → ngành/nhóm → từng mã → nguồn/khung/phiên, cân bằng độ trễ, đảo sai, nhịp bỏ lỡ và phần biến động giữ được. RSI/WT/EMA/TP chưa được tối ưu bởi lưới ST. Tiêu chí bốn hồ sơ là sàng lọc cả ba đoạn đã xem; chưa đủ ngưỡng mạnh 30 lệnh mỗi đoạn gần nhất. Không gọi là ngoài mẫu chưa xem.
- Năm nhóm gốc giữ nguyên. Thứ tự nghiên cứu EURUSD, XAUUSD, XAGUSD, ETH, BTC, tiếp đến cổ phiếu Mỹ phân nhóm. Không dùng kết quả VN hoặc robot cũ làm bằng chứng cho mặc định TV.
- Nguồn 1m là lựa chọn mặc định tắt, tác động cả BUY/SELL/thoát/đảo chiều; các chỉ số cùng nguồn. Thoát LTF riêng là lựa chọn khác, không dùng đồng thời. Chưa đưa MA co/hồi RSI/WT vào làm cửa vào bắt buộc vì kết quả vào sớm khác nhau theo mã/khung và mẫu còn ít.
- TP chỉ dời thuận; ghi chạm mục tiêu cũ trước khi dời và giữ TP gốc/dấu mốc. Không tự thoát chỉ vì chạm TP. Không bắt chờ nến đẹp gây bỏ nhịp.
- BUY/SELL/SL/TP; khuyến nghị cách nến cuối 5 nến, trùng thì giãn và nối góc vuông. Lịch sử cũ mặc định ẩn. Giá khuyến nghị trục phải mặc định tắt, ST và EMA mặc định bật có nút ẩn riêng. EMA50/200 nét2 đậm, màu khác nhau.
- Năm ô hướng 1m/5m/15m/45m/tham chiếu, tên TradingView 1h; mũi tên tăng xanh/giảm đỏ, nền đánh dấu khung đang xem. Trái ghi Xu hướng.
- Nền bảng thông tin trong 90%, tooltip trái ý nghĩa/công thức, phải số liệu/tiêu chí/kịch bản có điều kiện. Bảng đầy đủ có thêm EMA/động lượng/khoảng còn lại/kịch bản. Hai bảng có rộng/cao dòng/chữ dùng chung hoặc chỉnh riêng hướng dẫn. Hướng dẫn 4 trang mặc định tắt, cuối các công tắc hiện/ẩn.
- HT/KC mờ mặc định tắt, chọn ngắn/trung/dài, chỉ pivot đã xác nhận, không vẽ lùi về pivot chưa biết. Không đổi tín hiệu.
- Copyright mặc định trên phải, tím trần, tooltip email phucduckhanh@gmail.com, Telegram te.me/phucduckhanh. Người dùng trực tiếp đã tắt bản quyền và bật hướng dẫn, bảng dưới phải: bảo toàn khi thay bản trên chart. Mã gốc dùng ETH45m trước nghiên cứu; kiểm live trước khi khôi phục.
- Bố cục nến giữa bằng chart margin200 bars đã lưu lúc16:00 ngày13/12; Pine không ép được. Nền bảng trong là lựa chọn người dùng sau khi giải thích giới hạn z-order.
- Không tiền/vốn/margin/đòn bẩy. Lịch phiên theo feed/sản phẩm chỉ lịch chuẩn tuần, không chứng nhận nghỉ lễ/bảo trì/quyền khớp lệnh. Chart nghiên cứu ghi Indicative data.

### Cách phát triển tiếp

Bước 1–3 đã hoàn tất cho 1.4.0, giữ làm quy trình cho bản sau. Bước 4–5 thuộc kế hoạch **chưa triển khai**, chỉ làm khi người dùng yêu cầu tiếp tục; không cần lặp thu toàn bộ số liệu đã lưu.

1. `python3 scripts/build.py --output out` chạy kiểm mã và tính nhất quán số liệu; cần numpy,pandas. Không phải trình biên dịch Pine.
2. Biên dịch đúng mã cuối trên TV, kiểm bốn hồ sơ bật/tắt/ngoài phạm vi, nguồn1m, bảng/tooltip/4 trang/size và HT/KC ba hạn. Ghi receipt `kiem-thu/chi-bao/native-1.4.0.json` theo điều thực thấy, SHA256 phải khớp Pine.
3. `python3 scripts/build.py --output out --require-native`; commit sạch, CI/PR rồi phát hành tag mới `secPhan-1.4.0`. Tải lại kiểm outer SHA và mọi file manifest, không ghi đè release cũ.
4. Sau phát hành, thu đoạn mới chưa xem trên đúng nguồn/khung; khoá tiêu chí trước khi đo. Thử RSI/WT/EMA/Squeeze/TP riêng từng yếu tố, so với cơ sở rồi mới phối hợp. Giữ cả kết quả thất bại, đếm mẫu và nguyên nhân loại. Kiểm cuốn chiếu nhiều cửa sổ cùng lịch trước khi mở rộng hồ sơ ngành/nhóm.
5. Ghi ngày/nguồn/script hash/cửa sổ/tiêu chí/tham số/kết quả/quyết định và giới hạn vào journal + JSON/CSV, dùng lại báo cáo đã có để tiết kiệm usage. Chưa có parity từng sự kiện Pine/Python và kiểm alert realtime đầy đủ.

Không Publish script lên TV, không Save ghi đè bitPhan hoặc script cloud; dùng Untitled indicator. Không sửa MT5 hoặc xóa tag/release cũ. Browser2 từng dùng viewport1280×720 để mở PineEditor; phải reset viewport trước khi kết thúc.

Giới hạn cần giữ khi phát triển: hồ sơ COST đo As traded/TRD; Pine chưa tự phát hiện chế độ điều chỉnh cổ tức. Kiểm TRD hoặc tắt Cá nhân hoá nếu thay cơ sở giá; ghi vào hồ sơ thay vì tuyên bố tự chặn mọi ngữ cảnh. Nguồn Indicative/giới hạn Basic giải thích ở NGUON-DU-LIEU.md.

Bố cục cuối đã lưu và reload ETH45m với secPhan1.4.0,2500 bars; gỡ các bản thử/bản1.3.1 trên chart, không Save đè script cloud. Viewport thử đã reset. Người dùng hỏi nhãn dữ liệu trong ảnh; đã giải thích Open/Indicative/Get real-time theo nguồn/quyền TV, ghi popup cập nhật mỗi giây của Basic và không suy thành trễ15 phút. Việc còn cần bằng chứng: theo dõi ngoài mẫu mới, tối ưu từng chỉ số còn lại, parity/alert realtime và nghiên cứu VN sau cùng.

<a id="phan-b-ke-hoach"></a>

## Phần B. Kế hoạch nghiên cứu TV lần tiếp theo (trước là KE-HOACH-NGHIEN-CUU-TV-TIEP.md)

Ngày ghi: **13/12/2026, giờ Việt Nam**. Trạng thái: **CHƯA BẮT ĐẦU — ghi để triển khai lần sau**.

Yêu cầu người dùng: “Tiếp tục kiểm chứng trên dữ liệu TV, thống kê và tối ưu tham số riêng từng nhóm, từng mã, lưu đầy đủ kết quả và ghi chú vào repo.” Trong lần ghi kế hoạch này không mở phép thử, thu dữ liệu mới, thay tham số hoặc phát hành. Chỉ bắt đầu khi người dùng yêu cầu tiếp tục nghiên cứu. Không tạo lịch chạy tự động.

### 1. Mục tiêu và phạm vi

Tìm cấu hình bám sát nhịp giá, giảm nhiễu/độ trễ và cơ hội bỏ lỡ, giữ được phần biến động thuận tốt hơn. Tối ưu theo **loại thị trường → ngành/nhóm → từng mã → nhà cung cấp TV/khung/phiên/cơ sở giá**. Không dùng một bộ cho mọi tài sản hoặc suy kết quả một mã thành cả ngành. Không khẳng định tối đa lợi nhuận tương lai.

Chỉ lấy nến/giá/hoạt động hoặc khối lượng trên TradingView. Giữ năm nhóm tài sản đã thống nhất; dùng danh mục31 cổ phiếu/15 nhóm để chọn đại diện, không thay năm nhóm gốc. Ưu tiên EURUSD → XAUUSD → XAGUSD → ETH → BTC, sau đó các nhóm cổ phiếu Mỹ. VN để sau cùng, không lấy mới intraday nhằm tiết kiệm usage. Không nghiên cứu tích hợp sàn/tài khoản.

### 2. Điểm xuất phát đã lưu — không thu lại từ đầu

- Bản cơ sở: [secPhan1.4.0](https://github.com/phucduckhanh/secPhan/releases/tag/secPhan-1.4.0), merge `aeac99c02bb97d9d057b2224b734b02c84460663`.
- [Kết quả TV](secPhan/docs/KET-QUA-TV.md):51 ngữ cảnh ×9 ST ×3 đoạn =1.377 dòng, và20 ngữ cảnh ×9 ý tưởng vào sớm =180 dòng.
- [Danh mục cổ phiếu](secPhan/docs/DANH-MUC-TV.md):31 mã/15 nhóm, nguồn thực, AVG30 và các đặc thù60 phiên đã ghi.
- [Bằng chứng gốc, CSV và hash](secPhan/docs/kiem-chung-1.4.0/), [tiêu chí và bốn hồ sơ khảo sát](secPhan/cau-hinh/ho-so-tham-so-tv.json), [biên bản Pine](https://github.com/phucduckhanh/secPhan/blob/secPhan-1.4.0/kiem-thu/chi-bao/native-1.4.0.json).
- Công cụ: `nghien-cuu/tradingview_profiles.pine`, `nghien-cuu/tradingview_research.pine`; báo cáo tái tạo bằng `scripts/analyze_tv_profiles.py`. Đọc mã/biên bản và dùng lại số liệu trước khi yêu cầu chart tính lại.

Các đoạn cũ đã được xem; không dùng lại rồi gọi là ngoài mẫu chưa xem. Bốn hồ sơ là hiệu chỉnh khảo sát, chưa có kiểm chứng mạnh cho mọi nhóm/mã. Các phép thử ST/vào sớm chưa mô phỏng đầy đủ cách vào close, TP động, nguồn1m và thoátLTF của sản phẩm.

### 3. Thứ tự công việc khi được tiếp tục

| Bước | Việc làm | Đầu ra bắt buộc |
|---|---|---|
|1|Khoá phiên bản mã, nguồn, cửa sổ và tiêu chí trước khi xem kết quả mới|Biên bản thiết kế phép thử có ngày/hash, giả thuyết và giới hạn số bộ sẽ thử|
|2|Đối chiếu bộ tính nghiên cứu với tín hiệu thực của1.4.0|Danh sách điểm khớp/lệch, nguyên nhân và giới hạn; không lấy mô hình thoát khác làm bằng chứng toàn sản phẩm|
|3|Kiểm độ bền mốc ST10/3 và bốn hồ sơ hiện có trên giai đoạn mới|Kết quả cùng điều kiện, mẫu/exclusion theo từng nguồn/mã/khung; giữ cả hồ sơ thất bại|
|4|Thử riêng ATR/hệ sốST, RSI, WaveTrend, EMA, Squeeze/hoạt động và cách TP/thoát|Mỗi lần thay một yếu tố, có cấu hình cơ sở đối chứng; ghi tất cả tham số đã thử|
|5|Thử phối hợp vào sớm, nến khung nhỏ, MA co và break|Đo phần bắt sớm đổi lấy đảo sai/nhịp bỏ lỡ; không tự thêm mọi yếu tố thành cửa lọc bắt buộc|
|6|Kiểm cuốn chiếu và khái quát ngành/nhóm|Cửa sổ cùng lịch, nhiều mã, tách mã chưa dùng để chọn nếu muốn áp hồ sơ nhóm|
|7|Đề xuất chọn/giữ/loại cấu hình và phạm vi|Bảng đối chiếu cơ sở, lý do, trạng thái mức bằng chứng và ghi chú tiếp nối|

Làm nhóm nhỏ theo thứ tự trên, lưu ngay sau mỗi lượt. Không quét lưới lớn hoặc chạy lại toàn bộ danh mục chỉ để lấy kết quả đã có. Hình thức giao diện để sau phần kiểm chứng và logic.

### 4. Thiết kế phép thử và tiêu chí chọn

Trước mỗi lượt phải ghi: giả thuyết; tham số cơ sở; tập ứng viên hữu hạn và tham số lân cận; khoảng chọn/xác nhận/giữ lại mới; cách vào/thoát; xử lý gap, nến cùng chạm hai mức, lệnh cắt ranh giới và lệnh còn mở. Kiểm nến chuẩn, cùng nguồn/phiên/cơ sở điều chỉnh; chỉ quyết định bằng dữ liệu đã biết tại lúc tín hiệu.

Không chọn bộ thắng sau khi xem mọi đoạn rồi gọi là kiểm ngoài mẫu. Khi kết quả đã bị dùng để chọn, đánh dấu đoạn đó là đã xem; phép kiểm tiếp phải dùng đoạn mới. Thay tiêu chí sau khi xem phải tạo phiên bản thiết kế mới và lưu lý do, không ghi đè quy tắc cũ để hợp thức hoá bộ thắng.

Đối chiếu ít nhất:

- Số tín hiệu, số lệnh hoàn tất, số thiếu dữ liệu/bị loại/còn mở và mẫu của từng giai đoạn.
- Biến động thuận/nghịch chuẩn hoá ATR, kỳ vọng biến động và PF; phân biệt kết quả giá với lợi nhuận tài khoản.
- Sụt giảm chuỗi lệnh đóng; ghi riêng nếu chưa đo sụt giảm trong lệnh.
- Đảo sai/nhiễu, độ trễ, phần nhịp giữ được, cơ hội bỏ lỡ và chốt non. Khoá định nghĩa, cửa sổ so khớp và mẫu số trước khi đo; Noise3 cũ chỉ là một thước đo hẹp.
- Độ ổn định qua giai đoạn/xu hướng/đi ngang/biến động và tham số lân cận, với tiêu chí phân trạng thái dùng thông tin quá khứ.
- Khả năng chạy trên gói Basic, độ bao phủ1m, sai lệch Pine/bộ tính và các giới hạn chưa kiểm.

Ngưỡng cũ30 lệnh mỗi đoạn gần nhất là mức sàng tối thiểu, không tự chứng minh ý nghĩa thống kê. Mẫu thiếu: giữ “chưa đủ dữ liệu”, không hạ ngưỡng sau khi xem để gắn nhãn tối ưu. Ghi bất định/cỡ mẫu khi so sánh; không chọn chỉ theo tổng biến động cao nhất hoặc tỷ lệ thắng.

Hồ sơ nhóm cần nhiều mã và cửa sổ cùng lịch; hồ sơ từng mã cần đúng nguồn/khung/phiên đã đo. Không cộng các cửa sổ chồng nhau thành mẫu độc lập. Nếu chỉ một mã đạt, giữ phạm vi mã đó; chưa có hồ sơ đủ bằng chứng thì giữ cơ sở có ghi rõ, không mượn bộ thắng của mã khác.

### 5. Hồ sơ phải lưu sau mỗi lượt

Khi bắt đầu lượt mới, tạo thư mục riêng, ví dụ `docs/kiem-chung-tv/<run-id>/`; tên gồm ngày và mã lượt. Giữ nguyên thư mục bằng chứng1.4.0.

| Tệp/nội dung | Phải ghi |
|---|---|
|`README.md`|Mục tiêu, trạng thái planned/running/partial/completed, việc đã làm và bước tiếp|
|`manifest.json`|Ngày giờ UTC/VN, commit/hash Pine và công cụ phân tích, nguồn bằng chứng, hash các tệp|
|`experiment.json`|Nhóm/mã, provider:ticker, khung, phiên, múi giờ, loại chart, cơ sở giá, cửa sổ, toàn bộ ứng viên và tiêu chí khoá trước|
|Bằng chứng TV|Số liệu tổng hợp/tooltip hoặc ảnh cần thiết, khoảng nến và số nến thực, quyền/nhãn dữ liệu; không gọi là OHLC thô nếu không có xuất OHLC|
|`results.csv` hoặc JSON|Mọi cấu hình/giai đoạn, thước đo, mẫu số, loại trừ, dữ liệu thiếu và lý do; không chỉ giữ bộ thắng|
|`decision.md`|So với cơ sở, chọn/giữ/loại/chưa đủ mẫu, phạm vi áp dụng, giới hạn và việc kiểm tiếp|

Nếu lấy được sự kiện từng lệnh qua UI, lưu thêm giá/giờ/nguồn và cách đối chiếu; nếu chưa có, ghi rõ thiếu và không tự dựng kết quả như đã quan sát. Lượt gián đoạn hoặc lỗi phải giữ trạng thái partial/failed cùng lý do, không đánh dấu đạt. Không lưu mật khẩu, số dư hoặc dữ liệu tài khoản.

Cập nhật liên kết vào `KET-QUA-TV.md` hoặc báo cáo lượt tương ứng, `NGHIEN-CUU-TV.md`, `NHAT-KY.md` và `TIEP-NOI.md`. Chỉ thay hồ sơ tham số/mặc định sản phẩm sau khi có kết quả, quyết định và bước triển khai được yêu cầu; không thay trong lần ghi kế hoạch này. Các lệnh tái tạo/check phải được ghi để lần sau dùng lại và tiết kiệm usage.

### 6. Những điểm cần kiểm trước khi tăng mức bằng chứng

- Nguồn TV thực tế có thể khác tên niêm yết: cổ phiếu Mỹ đã được cấp BATS/Cboe One. Ghi nhãn Indicative/quyền dữ liệu, không tự chứng nhận feed hợp nhất hoặc realtime đủ quyền.
- Hồ sơ COST đo As traded/TRD; Pine hiện chưa tự nhận biết đổi cơ sở điều chỉnh cổ tức. Phải kiểm và ghi cơ sở giá trước khi so sánh.
- Kiểm cả hồ sơ bật/tắt/ngoài phạm vi và nguồn1m, thiếu nến con, khử lặp alert/rollback. Không lấy kiểm giao diện hoặc kiểm mã thay cho kết quả chiến lược.
- Cập nhật tham số, xây bản Pine mới và phát hành là bước sau nghiên cứu; phải có biên bản native/hash đúng mã cuối. Giữ release cũ bất biến.

**Việc đầu tiên của lần sau:** đọc bằng chứng cũ và chọn một nhóm phép thử nhỏ theo thứ tự ưu tiên; ghi thiết kế/tiêu chí trước khi mở kết quả mới. Chưa làm bước này trong lần ghi kế hoạch.

### 7. Ý tưởng bổ sung 14/12/2026: RSI + CCI + Stochastic + khối lượng

**Trạng thái: CHƯA LÀM.** Ghi để nghiên cứu và thêm một phép thử khi triển khai bản mới; không thay mã Pine, mặc định hoặc bản1.4.0 hiện tại.

Giả thuyết người dùng: ba chỉ số có các khoảng giá trị gợi ý hướng BUY/SELL; phối hợp hoặc cùng thoả điều kiện, kết hợp khối lượng, có thể đưa ra định hướng chuẩn hơn. Đây là câu hỏi cần kiểm bằng số liệu, chưa phải kết luận hiệu quả.

Thiết kế phép thử khi được triển khai:

1. Định nghĩa rõ vùng chỉ số và sự kiện: nằm trong vùng, cắt ngưỡng, thoát vùng, hoặc đổi độ dốc. Phân biệt vùng quá mua/quá bán với xác nhận đảo chiều; không coi cứ vào cực trị là phải bán/mua. Ghi chính xác RSI period; CCI period/nguồn giá; Stochastic period, làm mượt %K/%D, ngưỡng và quy tắc cắt. Chưa chốt bộ số nào ở bước ghi chú này.
2. So sánh cùng nguồn/cửa sổ: cơ sở secPhan không có bộ phối hợp; từng chỉ số riêng; từng cặp; cả ba đồng thời; từng biến thể có/không xác nhận khối lượng. Tách thử cảnh báo bối cảnh khỏi thử làm điều kiện vào bắt buộc để đo ảnh hưởng thực.
3. “Đồng thời” phải ghi cụ thể là cùng một nến nguồn đã đóng. Nếu thử các sự kiện xảy ra trong một khoảng nến gần nhau, coi đó là biến thể riêng, khoá số nến trước khi xem kết quả; không tuỳ ý nới cửa sổ để khớp tín hiệu đẹp.
4. Khối lượng phải cùng nguồn TV và phiên. Thử thước đo tương đối như volume/đường trung bình hoặc biến đổi hoạt động; ghi ngưỡng/chu kỳ trước khi thử. Tách volume giao dịch với tick/hoạt động ở Forex/CFD. Thiếu volume phải có trạng thái riêng, không tự xem là điều kiện đạt hoặc xu hướng yếu.
5. Đo theo loại thị trường → nhóm/ngành → từng mã/nguồn/khung/phiên: chất lượng hướng sau các chân trời đã khoá, đảo sai, số tín hiệu, độ trễ, cơ hội bỏ lỡ, chốt non, MFE/MAE, kỳ vọng ATR và sụt giảm. Lưu mẫu số và mức thay đổi so với cơ sở. Ba chỉ số đều dựa trên giá nên đồng thuận không tự là ba bằng chứng độc lập hay xác suất thắng.
6. Kiểm nhiều trạng thái thị trường và giai đoạn mới chưa xem; kiểm tham số lân cận và giới hạn số biến thể để tránh chọn quá khớp. Bộ lọc chặt có thể bớt nhiễu nhưng trễ hoặc bỏ nhịp; chỉ đề xuất dùng khi có cải thiện đủ bền trong phạm vi rõ ràng. Mẫu thiếu hoặc kết quả xấu phải giữ nguyên và ghi lý do loại.
7. Lưu đầy đủ thiết kế, mã/hash, toàn bộ ngưỡng/chu kỳ/biến thể đã thử, nguồn/cửa sổ, kết quả CSV/JSON, bằng chứng TV và quyết định theo mục5. Không chỉ giữ bộ thắng. Nếu sau này có kết quả phù hợp, mới đề xuất lựa chọn trong Cá nhân hoá; việc bật mặc định cần bằng chứng riêng, chưa quyết định ở ghi chú này.

Đầu ra mong đợi: một báo cáo so sánh **RSI–CCI–Stochastic có/không khối lượng** với cơ sở, kết luận rõ giúp ở nhóm/mã/khung nào, đánh đổi gì, phần nào chưa đủ mẫu và có nên đưa vào bản mới hay không.

### 8. Mở rộng so sánh nhiều bộ chỉ báo — bổ sung14/12/2026

**CHƯA TRIỂN KHAI.** Người dùng đề nghị nghiên cứu thêm nhiều bộ chỉ báo chuẩn, thử nghiệm, so sánh và điều chỉnh tham số phù hợp từng loại thị trường/nhóm/từng mã. Không giới hạn nghiên cứu ở bộ RSI–CCI–Stochastic; không thêm tất cả vào sản phẩm trước khi có bằng chứng.

“Chuẩn” ở đây là công thức, nguồn giá/khối lượng, cách khởi tạo và điều kiện tín hiệu xác định rõ, đối chiếu được với tài liệu chính thức hoặc chỉ báo gốc trên TV. Không đồng nghĩa chính xác tuyệt đối hoặc đảm bảo lợi nhuận. Khi bắt đầu phải xác minh định nghĩa/phiên bản, không chọn chỉ vì tên phổ biến.

Các họ ứng viên để lập danh sách ngắn khi triển khai:

| Vai trò | Ví dụ để nghiên cứu, chưa phải cấu hình được chọn |
|---|---|
|Xu hướng|EMA/SMA, Supertrend, DMI/ADX, Aroon, Ichimoku|
|Động lượng/cực trị|RSI, CCI, Stochastic, MACD, WaveTrend|
|Biến động/co giãn|ATR, Bollinger Bands, Keltner Channels, Squeeze|
|Khối lượng/giá theo khối lượng|Volume tương đối, OBV, MFI, VWAP khi nguồn/phiên phù hợp|
|Cấu trúc/phá vỡ|Đỉnh đáy xác nhận, Donchian, hỗ trợ/kháng cự, phá vỡ và kiểm lại theo quy tắc cụ thể|

Quy trình: chọn giả thuyết theo đặc tính loại/nhóm/mã → lập danh sách ứng viên hữu hạn → thử từng thành phần so với cơ sở → ghép các vai trò bổ sung → bỏ thử từng thành phần để đo đóng góp → kiểm tham số lân cận, nhiều giai đoạn và đoạn mới chưa xem. Tách cảnh báo bối cảnh, điều kiện vào, điều kiện thoát và bộ chọn trạng thái thị trường. Không coi nhiều chỉ báo tương tự cùng đồng thuận là nhiều bằng chứng độc lập.

Mỗi phép thử giữ cùng nguồn TV/phiên/cơ sở giá/cửa sổ và quy tắc vào–thoát đối chứng. Ghi đủ độ chính xác hướng theo định nghĩa đã khoá, nhiễu/đảo sai, độ trễ, bỏ nhịp, phần biến động giữ được, MFE/MAE, kỳ vọng ATR, sụt giảm, cỡ mẫu, độ bền và tải tính Basic. Đối chiếu cả kết quả kém, không chỉ xếp bộ thắng theo một tổng điểm hoặc một cửa sổ đẹp.

Tối ưu theo loại thị trường → ngành/nhóm → mã → nguồn/khung/phiên; chỉ kế thừa bộ nhóm khi nhóm đã có bằng chứng, tham số riêng khi mã đủ mẫu. Không chuyển bộ thắng của một mã sang mọi mã. Lựa chọn bộ và chu kỳ/ngưỡng riêng phải có lý do, phạm vi, mức bằng chứng và kiểm ngoài mẫu; thiếu mẫu giữ cơ sở hoặc ghi chưa kết luận.

Lưu toàn bộ cấu hình/tham số đã thử, công thức/phiên bản/hash, dữ liệu/bằng chứng TV, kết quả và quyết định theo mục5; tạo bảng so sánh các bộ theo từng nhóm/mã, ghi giới hạn và việc tiếp theo. Chọn một số ít ứng viên mỗi lượt để tiết kiệm usage và giảm chọn quá khớp. Chỉ đề xuất đưa vào bản mới sau khi có kết quả; lần bổ sung ghi chú này không thu dữ liệu, chạy thử hoặc đổi mã/mặc định.

### 9. Cảnh báo/thoát sớm đa khung và diễn giải “Giữ, còn khoẻ” — 14/12/2026 — ĐÃ LÀM (1.7.0–1.8.0)

**CHƯA LÀM — ghi cho bản sau.** Người dùng yêu cầu nghiên cứu cảnh báo và thoát sớm khi các khung nhỏ cùng giảm mà4h chưa đảo, nhằm hạn chế tiếp tục giữ tín hiệu đang lỗ; dòng “Giữ, còn khoẻ” cần rõ hơn để tránh hiểu nhầm. Lần này chỉ ghi chú, không thay Pine, tham số, cảnh báo hoặc bản phát hành.

Bối cảnh ảnh BTCUSDT/Binance ngày14/12 khoảng11:18VN: chart4h ghi ST tăng45.803,14 và BUY50.577,87 trong khi giá khoảng47.281; các khung1m/5m/15m/45m giảm, tham chiếu4h trên chart nhỏ vẫn tăng. Trên chart4h, ô tham chiếu cuối chuyển sang1D giảm. Đây là mô tả ảnh người dùng, chưa phải kết quả mô phỏng hoặc xác nhận giá khớp.

Nội dung cần nghiên cứu khi triển khai:

1. Khoá định nghĩa “khung nhỏ cùng giảm”: những khung nào, số khung tối thiểu, ST/thước đo nào, số nến xác nhận và thời gian giữ đồng thuận. Chỉ dùng nến từng khung đã đóng, ghi thời điểm của từng ô; không cộng các khung chồng nhau thành các bằng chứng độc lập. Các ngưỡng chưa được chọn trong ghi chú này.
2. Tách ba biến thể để so sánh: chỉ cảnh báo suy yếu/xung đột đa khung; cảnh báo kèm điều kiện thoát sớm; giữ cách thoátST4h làm đối chứng. Phân biệt thoát một trạng thái BUY với mở SELL mới. Kiểm chiều đối xứng cho SELL khi khung nhỏ cùng tăng, nếu sản phẩm cho phép.
3. Đánh giá riêng tín hiệu đang lỗ, đang lời hoặc vừa mất phần biến động thuận; ghi chính xác giá vào, giá nguồn hiện tại và cách xác định lời/lỗ theo biến động giá. Bộ LTF cũ yêu cầu nến xác nhận vẫn còn lời nên không tự giải quyết trường hợp thoát sớm khi đang lỗ; không gọi thay đổi mới là tính năng đã có.
4. Thử tác dụng của động lượng, hoạt động/khối lượng, biến độngATR và mức đi ngược; so sánh với trường hợp nhịp hồi nhỏ rồi4h tiếp tục tăng. Đo mức lỗ tránh được, độ trễ thoát, thoát nhầm/chốt non, cơ hội phục hồi bị bỏ lỡ, số lần vào lại và nhiễu. Không tối ưu chỉ theo mục tiêu hết lệnh lỗ; phải đo đánh đổi mất nhịp thuận.
5. Thử riêng theo loại/nhóm/mã/nguồn/khung/phiên trên TV, nhiều trạng thái và đoạn mới chưa xem. So cùng quy tắc vào/thoát và cơ sở dữ liệu. Không suy từ một ảnh BTC thành bộ mặc định cho mọi mã; không cam kết tránh mọi khoản lỗ.
6. Rà soát diễn giải bảng: tách **hướng ST khung nguồn**, **động lượng/hoạt động**, **biến động giá từ điểm vào**, **xung đột khung nhỏ** và **trạng thái điều kiện thoát**. “Khoẻ” chỉ mô tả tiêu chí động lượng/hoạt động, không xác nhận đang có lời hoặc nên tiếp tục giữ giao dịch thực. Đề xuất câu chữ có điều kiện, ví dụ “ST4h còn tăng; khung nhỏ giảm; tín hiệu đang âm theo giá” khi đủ dữ liệu; đây là ý tưởng, chưa triển khai hoặc chốt nhãn.
7. Khi có kết quả mới đề xuất công tắc/chế độ và mặc định phù hợp; nêu rõ nguồn1m, LTF riêng và bộ lọc mới có tương tác gì. Kiểm cảnh báo không lặp/rollback và không dùng nến tương lai. Không tự tạo alert trên tài khoản ở bước ghi chú.

Lưu thiết kế, toàn bộ biến thể/ngưỡng, số liệu TV, mã/hash, kết quả tốt/xấu, cỡ mẫu/loại trừ và quyết định theo mục5. Đầu ra là báo cáo so với cơ sở và đề xuất diễn giải bảng, chỉ đưa vào bản mới sau khi có bằng chứng và yêu cầu triển khai.

#### Bổ sung yêu cầu lựa chọn thoát khi đang lỗ — 14/12/2026 — ĐÃ LÀM (1.7.0–1.8.0)

**CHƯA LÀM, dành cho bản sau.** Người dùng chốt thêm: bổ sung một lựa chọn cho phép thoát sớm cả khi tín hiệu/lệnh đang lỗ nếu các khung nhỏ cùng giảm, không phải chờ ST4h đảo; phải thử nghiệm theo từng nhóm và từng mã để tránh thoát nhầm, bỏ lỡ nhịp hồi.

Phạm vi đề xuất: công tắc/chế độ riêng, phân biệt rõ với Lọc vào theo khung tham chiếu và bộ thoátLTF cũ chỉ xét khi còn lời. Khi triển khai nghiên cứu, so sánh bật/tắt với cách thoát cơ sở; khoá danh sách khung nhỏ, số khung đồng thuận, số nến xác nhận, điều kiện dữ liệu thiếu, điều kiện huỷ cảnh báo và xử lý vào lại trước khi đo. Chưa chọn ngưỡng hoặc trạng thái mặc định cho lựa chọn mới.

Kiểm riêng trường hợp đang lỗ và đang lời; đo mức đi ngược/lỗ giảm được, thoát nhầm, nhịp hồi bị bỏ lỡ, chất lượng vào lại, nhiễu và độ trễ trên cùng nguồn TV/khung/phiên/cửa sổ. Phân tích theo loại thị trường → nhóm → từng mã, nhiều trạng thái và đoạn mới chưa xem; giữ cả cấu hình không đạt. Với SELL có thể nghiên cứu điều kiện đối xứng khi khung nhỏ cùng tăng nếu sản phẩm cho phép. Lưu đầy đủ thiết kế, tham số, kết quả, giới hạn và quyết định theo mục5. Không tự bỏ yêu cầu còn lời của LTF cũ hoặc thay logic/mặc định hiện tại trong lần ghi chú này.

### 10. Bố cục Xu hướng và Tham chiếu — ghi14/12/2026, CHƯA LÀM — ĐÃ LÀM (1.7.0)

Người dùng chốt chỉ ghi chú, thực hiện sau:

- Chuyển ô khung tham chiếu (ví dụ4hR) khỏi hàng Xu hướng xuống dòng Tham chiếu. Chia riêng ô khung/mũi tên và ô chế độ Chỉ xem/Lọc; thể hiện màu tăng/giảm theo hướng nến đã đóng, thiếu dữ liệu dùng trạng thái trung tính.
- Cho phép thêm/chọn các khung khác trong hàng Xu hướng, gồm ví dụ1h/2h/3h/4h. Chưa chốt số ô, danh sách mặc định hoặc cách bật/tắt; nghiên cứu bố cục dễ đọc, giới hạn tính toán và việc tránh trùng khung khi thực hiện.
- Khung tham chiếu có thể thay đổi theo nhóm/khung nguồn hoặc lựa chọn tay; không ghi cứng4h. Phân biệt thêm ô để xem với đổi nguồn quyết định và bật lọc điểm vào. Chỉ thay bố cục không tự đổi logic vào/thoát.

Đã hoàn lại mã bố cục từng sửa thử theo chỉ dẫn “Chưa làm, bổ sung ghi chú làm sau”; mã Pine và bài kiểm trở về bản trước. Chỉ lưu yêu cầu, chưa đưa vào chỉ báo, chưa kiểm native hoặc phát hành bố cục mới. Khi thực hiện sau phải cập nhật hướng dẫn/tooltip cho khớp bố cục và kiểm trên TV.

#### Chốt lựa chọn từng khung — bổ sung14/12/2026, CHƯA LÀM — ĐÃ LÀM (1.7.0)

Người dùng xác định thêm: cho phép **chọn khung và bật/tắt riêng từng khung** trong hàng Xu hướng. **Mặc định giữ bốn khung1m,5m,15m,45m**. Khung tham chiếu hiển thị riêng ở dòng bên dưới, không chiếm một ô của hàng Xu hướng. Yêu cầu này thay phần chưa chốt danh sách mặc định ở mục10; số ô tối đa/cách trình bày các khung bổ sung vẫn cần xác định khi triển khai. Chỉ ghi chú cho bản sau, chưa đổi Pine, input, mặc định hiện tại, bảng hoặc bản phát hành.

#### Thứ tự khung và màu hướng — bổ sung14/12/2026, CHƯA LÀM — ĐÃ LÀM (1.7.0)

Người dùng yêu cầu cho bản sau:

- Các khung được chọn/bật trong hàng Xu hướng phải tự xếp **từ thời lượng nhỏ đến lớn**, không theo thứ tự nhập hoặc so sánh chuỗi tên khung.
- Khung đang xem có **nền khác** để nhận biết vị trí; nền đánh dấu khung và màu mũi tên là hai thông tin riêng.
- Mũi tên **tăng xanh, giảm đỏ**, áp dụng cả các ô Xu hướng và **ô Tham chiếu riêng bên dưới**. Nếu Tham chiếu trùng khung đang xem thì cũng cần nhận biết nền khung đang xem; trường hợp bật lọc với khung không hợp lệ vẫn phải báo rõ theo quy tắc lọc.
- Thiếu dữ liệu dùng ký hiệu/màu trung tính, không giả định tăng/giảm. Khi triển khai cần kiểm nhiều lựa chọn khung, thứ tự phút/giờ/ngày, trạng thái bật/tắt và khả năng đọc khi màu nền đánh dấu kết hợp màu hướng.

Giữ mặc định1m/5m/15m/45m và lựa chọn bật/tắt từng khung đã chốt ở trên. Chỉ cập nhật ghi chú, chưa sửa Pine, màu/bố cục đang dùng hoặc phát hành mới.

<a id="phan-1"></a>

## Phần 1. Đã thống nhất (cập nhật tới 13/12/2026)

**Cập nhật 13/12/2026 — yêu cầu mới nhất, ưu tiên hơn phần cũ:**


- **[CHỐT 18/12/2026 — đợt 8] Phần VÀO giữ như 2.0.0:** đo 10 bộ lọc vào lệnh (ADX>20, EMA200, RSI>50, CCI>0, Stoch>50, điểm E, KL ≥ MA20, Choppiness<61,8, Supertrend 10/4, 14/2) trên 40 mã × 4 khung: chỉ 10/190 phép thử đạt luật khoá trước, không thành quy luật → không thêm bộ lọc vào lệnh mặc định. Chi tiết docs/KET-QUA-TV-DOT8.md. Các mục «điểm E» bên dưới coi như đã đo xong ở dạng bộ lọc vào.


- **[ĐÃ LÀM 1.7.0–1.8.0] Chốt bổ sung14/12/2026 — chưa làm:** người dùng yêu cầu bản sau có lựa chọn thoát sớm cả khi đang lỗ nếu các khung nhỏ cùng giảm, không chờ4h đảo; thử riêng từng nhóm/từng mã để tránh thoát nhầm và bỏ lỡ nhịp hồi. Đã bổ sung mục9 kế hoạch và điểm tiếp nối: tách công tắc khỏi lọc vào/LTF cũ, kiểm đối chứng bật/tắt, lưu đầy đủ kết quả; chưa chọn ngưỡng/mặc định, chưa sửa mã hoặc chạy thử.


- **[ĐÃ LÀM 1.7.0–1.8.0] Bổ sung14/12/2026 — chỉ ghi chú cho bản sau, chưa làm:** người dùng yêu cầu nghiên cứu cảnh báo/thoát sớm khi các khung nhỏ cùng giảm mà4h chưa đảo, tránh giữ tín hiệu lỗ; làm rõ dòng “Giữ, còn khoẻ”. Đã ghi mục9 kế hoạch: cảnh báo và thoát thử riêng, phân biệt sức động lượng với biến động giá từ điểm vào, đo lỗ tránh được cùng thoát nhầm/bỏ phục hồi, kiểm theo nhóm/mã và ngoài mẫu. Bộ LTF hiện tại chỉ thoát sớm khi còn lời, chưa bao phủ ý tưởng mới. Chưa đổi Pine/mặc định/nhãn hoặc tạo cảnh báo.


- **[Để sau 2.0.0 — điểm E] Bổ sung14/12/2026 — kế hoạch, chưa làm:** người dùng đề nghị nghiên cứu thêm nhiều bộ chỉ số chuẩn, thử và so sánh, điều chỉnh từng chỉ số phù hợp từng loại/mã. Đã mở rộng mục8 kế hoạch theo các họ xu hướng/động lượng/biến động/khối lượng/cấu trúc; yêu cầu công thức kiểm được, thử từng thành phần rồi phối hợp, đối chứng cơ sở và ngoài mẫu, lưu cả kết quả không đạt. Chưa thu dữ liệu, chạy nghiên cứu, chọn tham số hoặc thay Pine.


- **[Để sau 2.0.0 — điểm E] Bổ sung 14/12/2026 — chỉ ghi chú, chưa làm:** người dùng đề xuất nghiên cứu vùng chỉ số RSI, CCI, Stochastic định hướng BUY/SELL; thử phối hợp hoặc điều kiện đồng thời, kết hợp khối lượng để đánh giá có cải thiện định hướng không. Thêm phép thử riêng cho bản sau; tối ưu/kiểm theo nhóm và từng mã trên TV, giữ cả kết quả không đạt. Chưa thêm CCI/Stochastic hoặc bộ lọc mới vào Pine, chưa chọn ngưỡng/tham số mới và chưa chạy thử. Chi tiết ở mục7 kế hoạch nghiên cứu tiếp theo.


- **Yêu cầu sau phát hành — chỉ ghi để lần sau, hiện chưa nghiên cứu:** “Ghi vào github để triển khai việc nghiên cứu lần tiếp theo, hiện chưa làm. Tiếp tục kiểm chứng trên dữ liệu TV, thống kê và tối ưu tham số riêng từng nhóm, từng mã, lưu đầy đủ kết quả và ghi chú vào repo.” Trạng thái kế hoạch là **chưa bắt đầu**; lần cập nhật này chỉ viết tài liệu, không thu dữ liệu/đo mới, không đổi tham số hoặc build/phát hành mới. Ghi rõ tại đầu TIEP-NOI và kế hoạch riêng để ưu tiên hơn quyền chủ động triển khai ở các đoạn cũ. Khi người dùng yêu cầu tiếp tục nghiên cứu mới thực hiện kế hoạch.
- Người dùng hỏi số “2,500” cạnh tên chỉ báo: đây là `calc_bars_count = 2500`, giới hạn số nến khung chart tính ban đầu để giảm tải, có mục Calculation → Calculated bars trong cài đặt TV. Ví dụ chart45m là2.500 nến45m; các yêu cầu nến con có giới hạn riêng. Không sửa giá trị này trong lần viết tài liệu.
- Người dùng yêu cầu viết hướng dẫn sử dụng và cách lựa chọn phù hợp/tối ưu. Hoàn thiện `docs/HUONG-DAN.md` theo đúng1.4.0: cấu hình khởi đầu, vai trò từng lựa chọn, bốn hồ sơ ST khảo sát, đúng nguồn/khung/phiên/cơ sở giá, BUY/SELL/SL/TP, đa khung/nguồn1m/LTF, bảng và giới hạn kiểm chứng. Phân biệt cấu hình đang có bằng chứng khảo sát với cấu hình chưa được tối ưu riêng; không thêm bộ tham số hoặc khẳng định hiệu quả mới.

- **Hoàn tất phát hành 1.4.0:** PR3 hợp nhất main `aeac99c02bb97d9d057b2224b734b02c84460663` lúc 22:10:43 VN; build49126025428/release49126025420 đều success. Release `secPhan-1.4.0` công bố 22:11:03; tải lại 22:12:07, outer SHA và 37 tệp manifest khớp, không có tệp ngoài manifest, mã Pine khớp biên bản native và commit sạch. ZIP SHA256 `1bb7c078ede39d07c0efa6b546a87808d4f26bfe91fa5e98f389b85ad92ba7b5`. Gói và hai watchlist nằm outputs của workspace; biên bản repo `docs/kiem-chung-1.4.0/release-verification.json`. Không ghi đè bản cũ.
- Chốt điểm nối: đã lưu mã/build/bằng chứng/thất bại/tiêu chí/giới hạn để đọc repo làm tiếp. Không làm lại khảo sát 51 ngữ cảnh từ đầu; dùng script tái tạo. Tiếp theo cần đoạn mới chưa xem, kiểm cuốn chiếu cùng lịch theo nhóm, hiệu chỉnh riêng RSI/WT/EMA/Squeeze/TP, parity/alert realtime, kiểm cơ sở giá cổ tức; VN sau cùng. Bốn hồ sơ hiện tại là mặc định khảo sát có lựa chọn, không chứng nhận tối đa lợi nhuận hoặc mọi mã/ngành đều tối ưu.

- Chốt kiểm mã cuối `d07e5cd`, Pine SHA256 `c0aeb63bbe73a5391398a61c0431bb3ea8e40366837a8651c127919db2bc4735`:48 kiểm đạt (10.000 ca bất biến tìm TP), native biên dịch/chạy4 hồ sơ/nguồn1m/fallbackXAG5m/vùng4h/1M, tiêu đề căn phải và cột trái đậm. Đã lưu và reload ETH45m chỉ còn1.4.0,2500 bars, All changes saved; nội dung GitHub khớp mã thử82741 ký tự. Biên bản ghi riêng lỗi Basic ở88e7879, lỗi kiểu ởa00b5f9 và giới hạn chưa kiểm, không xoá thất bại.
- Người dùng gửi ảnh Open / Indicative data / Get real-time và hỏi mặc định hay của mình. Đã mở trực tiếp popup ETH/Binance: thị trường mở, dữ liệu cập nhật mỗi giây theo giới hạn Basic; đây là nhãn củaTV theo nguồn/quyền tài khoản, không dosecPhan tạo, không tự nghĩa trễ15 phút. Với cổ phiếu Mỹ TV mặc định có thể cấp Cboe. Ghi rõ nguồn thực và không chứng nhận đủ quyền realtime từ biểu tượng này; không mua gói hoặc đổi quyền.


- Bổ sung lúc kiểm 1.4.0: xếp công tắc theo mức quan trọng, cấu hình khuyến nghị/mặc định trước, các lựa chọn sau theo mức ưu tiên; hình thức để sau. Phần chức năng ưu tiên tín hiệu/Cá nhân hoá → lọc → thoát → thông số → hiển thị; không tự xếp mọi lựa chọn LTF thành thứ hạng lợi nhuận khi chưa có số liệu. Riêng bảng người dùng yêu cầu ngay: tên mã căn phải, secPhan version bôi đậm, chữ nhãn cột trái nổi hơn.
- Kiểm native mã88e7879: biên dịch/vẽ được BTC45m và ETH45m, ETH bật14/2/off10/3 đổi ST đúng; tooltip trái/phải, bảng đầy đủ, hướng dẫn Tổng quan/Công thức, HT/KC ngắn/trung có kết quả. Sau đổi nhiều input, TV báo Script takes too long to calculate trên ETH45m/gói Basic. Chưa đánh dấu đạt; đang giảm tính ST thừa và thoát vòng tìm TP khi đã có đáp án, giữ nguyên quy tắc chọn mức. Đã ẩn bản thử và hiện lại1.3.1 trong lúc sửa.


- Yêu cầu bổ sung nguyên văn: “Có lựa chọn và để mặc định tối ưu nhất, ghi lưu ý vào để sau này triển khai phát triển tiếp, trên cơ sở thử các dữ liệu đánh giá và lưu lại kết quả, tiết kiệm thời gian sau này.” Đã triển khai lựa chọn Cá nhân hoá, lưu đủ kết quả thắng/thua, công thức và phạm vi; chỉ gọi mặc định khảo sát tốt nhất trong các bộ qua tiêu chí đã xem, không gọi tối ưu tương lai. Thêm chặn hồ sơ trên chart tổng hợp (Heikin Ashi/Renko); chỉ biểu đồ chuẩn như dữ liệu khảo sát. Công cụ báo cáo kiểm tái tạo bằng `--check`, build chạy kiểm này để tránh JSON/CSV/bảng kết quả lệch nhau. Điểm tiếp nối chuẩn là `docs/TIEP-NOI.md`; các ý Exness và yêu cầu chỉ lưu VN bên dưới đã bị thay bằng TV-only/VN sau cùng.


- Người dùng bổ sung: có lựa chọn cấu hình, mặc định tốt nhất theo dữ liệu đã đánh giá; lưu kết quả/công thức/giới hạn để phát triển tiếp, tiết kiệm công kiểm lại. Triển khai **Cá nhân hoá (khảo sát TV), mặc định bật**, tắt dùng tham số tay/cơ sở. Phân biệt cấu hình khảo sát với đã kiểm chứng mạnh: ngưỡng30 lệnh mỗi đoạn chưa đạt, không được gọi tối ưu ngoài mẫu. Bộ khảo sát mặc định chỉ áp đúngnguồn/mã/khung đã đo, qua cả ba đoạn và tiêu chí giảm sụt giảm/nhiễu; phạm vi khác dùng cơ sở, ghi rõ. Lịch sử tính lại bằng cấu hình cố định mới là tái mô phỏng, không là bằng chứng ngoài mẫu.
- **Chốt cuối cùng, thay các ýExness/sàn ở dưới:** chỉ tập trung TradingView, không liên quanExness. Chỉ lấy dữ liệuTV; ghi nhà cung cấp thực theo từng mã, nến/giá/KL cùng nguồn và phiên, tín hiệu xác nhận theo nến đóng. Dừng hướng hồ sơ tài khoản và đối chiếu sàn. Danh mục hiện tại là danh mụcTV, phân ngành/nhóm để nghiên cứu, không phải danh mụcExness.
- **Tôn chỉ người dùng nhấn mạnh nhiều lần:** phải thống kê và điều chỉnh từng chỉ số/tham số theo tính chất loại thị trường → ngành/nhóm → từng cổ phiếu, nguồn/khung/phiên, để khuyến nghị bám sát, hiệu quả, giảm nhiễu và bỏ lỡ. Đây là công việc chính trước khi gọi tham số riêng tối ưu; kiểm giao diện và40 bài kiểm mã không thay cho bằng chứng chiến lược.
- Đã yêu cầu hoàn thiện/build bản mới ngay, không cần hỏi thêm; người dùng để máy và bận việc. Ghi đủ yêu cầu/kết quả/việc còn lại trong repo để người sau đọc tiếp được, tránh nhắc lại hoặc bỏ sót. Không chờ người dùng quay lại để làm các bước đã được phép.
- Chỉnh hướng mới nhất: **tập trung TradingView**. Nghiên cứu dữ liệu sẵn có trên TV, phân ngành/nhóm/mã/khung và hoàn thiện chỉ báo. Exness chỉ là ghi chú đối chiếu danh mục; dừng mở rộng cấu hình tài khoản/tích hợp/chi phí sàn, Pepperstone/sàn khác để sau. Các số AVG30 đã đọc trên TV giữ làm bằng chứng sàng lọc ban đầu, chưa gọi tối ưu lợi nhuận.
- Người dùng làm rõ: dùngTV làm chuẩn trước; sau này dùng vớiExness thì tìm mã/nguồn trênTV có sản phẩm và giá tương đồng. Không xây tích hợp tài khoản. Ánh xạ theo từng nguồn thực: kiểm tài sản/cặp tiền báo giá/loại hợp đồng/phiên và độ lệch giá cùng thời điểm; không suy từ tên mã hoặc chỉ hệ số tương quan. Chưa đối chiếu thì ghi chưa đo, không tự chứng nhậnOANDA/Binance/Cboe giốngExness.
- Ưu tiên nghiên cứu dữ liệuTradingView sẵn có, VN để sau cùng; không tải thêmVN intraday. Tối ưu phân cấp thị trường→ngành→nhóm→mã→khung, chỉ dùng tham số riêng khi kiểm chứng đủ mẫu và nhiều giai đoạn; chưa đủ thì kế thừa cấu hình nhóm đã kiểm, không giả gọi10/3 là tối ưu.
- Danh mục cổ phiếu ưu tiên khả dụngExness, chia ngành/nhóm, xem thanh khoản ổn định và hiệu quả chiến lược từng mã. Tách mã/khối lượng nguồn tham chiếuTV khỏi sản phẩmCFD/giờ mở lệnh/chiều giao dịch thực tại tài khoản. Ghi thiết kế đổi sangPepperstone/sàn khác theo hồ sơ tài khoản, không lưu định danh hoặc thông tin đăng nhập. Chưa có thống kê đủ thì ghiỨng viên, không xếp hạng lợi nhuận thực.
- Người dùng cho phép chủ động triển khai tiếp để build. Khuyến nghị mặc định cách nến cuối5 nến; hai EMA50/200 đậm/nét hơn, mặc định có giá trục phải và công tắc ẩn riêng. Bản quyền mặc định trên phải, màu tím trần, giữ tooltip liên hệ.
- Bảng Xu hướng phải đủ khung thấp hơn, tên giờ dùng1h theo TradingView. Chart đang lưu thực tế còn1.2.1; không coi các lỗi hiển thị bản cũ là bằng chứng lõi1.3.0 sai.
- Trạng thái từng mã có giờ, múi giờ, lịch/phiên và khoảng nghỉ theo đúng sàn/feed/sản phẩm. Không gán24/7 cho mọi crypto CFD, không dùng một lịch chung cho mọi cổ phiếu. Lịch chuẩn phải phân biệt ngày lễ, bảo trì, phiên mở rộng và dữ liệu cập nhật thực tế.
- Mục tiêu nghiên cứu: tối đa phần biến động giữ được, giảm độ trễ và bỏ nhịp; đánh đổi với đảo sai phải đo riêng. Nghiên cứu phối hợp nến khung nhỏ, mẫu nến và công cụ khác, theo loại→nhóm→mã/khung. Nếu đưa cách vào sớm vào sản phẩm, đặt dưới lựa chọn **Cá nhân hoá, mặc định bật**; tắt trả về cách xác nhận chuẩn. Chưa có thuật toán được kiểm chứng để tự áp dụng đại trà; không thêm công tắc giả hoặc gọi một bộ tham số là tối ưu khi chưa có bằng chứng.
- VN dùng dữ liệu ngày đã tổng hợp; **chưa tải intraday mới**, ghi công việc intraday để hoàn thiện sau nhằm giảm usage. Nguồn khác có thể xem trên TradingView theo yêu cầu người dùng, chỉ lưu nguồn/phạm vi và kết quả tổng hợp trong repo.
- Danh sách theo dõi có EURUSD, XAUUSD, XAGUSD, ETH, BTC và mã thường giao dịch. Tài khoản đúng phucduckhanh. Basic chặn tạo danh sách thứ hai và xuất CSV; không mua gói. Bổ sung vào danh sách hiện có secPhan v2.1.1, giữ mã cũ, kèm tệp danh sách nguồn chuẩn trong repo.


**Cập nhật 12/12/2026 — ưu tiên khi khác ghi chú cũ; chi tiết và trạng thái ở [Phần 4](#tong-hop-2026-12-12)**

- secPhan độc lập: bỏ hoàn toàn Margin/Ký quỹ, đòn bẩy và các mục cài đặt/tooltip/tính toán liên quan.
- Phân tích để chọn mặc định theo 5 nhóm tham khảo 3.5.0: Vàng/bạc; Crypto; Cổ phiếu Mỹ + Chỉ số; Cổ phiếu VN; Ngoại tệ/CFD/khác. EUR/USD thuộc Forex. Chưa chốt thông số tối ưu hoặc khung tham chiếu cho từng mã.
- Dùng nguồn dữ liệu chính thống, ghi nguồn theo từng mã trên dòng trạng thái/thông tin. Nhà cung cấp cụ thể ở Phần 4 là đề xuất cần kiểm quyền truy cập và đối chiếu feed thực tế.
- Hiển thị BUY, SELL, SL, TP; trục giá bên phải hiện các mức đó và giá trị đường Supertrend xanh/đỏ dùng làm ngưỡng đổi hướng.
- Mặc định ẩn lịch sử cũ; có lựa chọn **Hiện lịch sử** để bật lại, chỉ tác động hiển thị.
- Bảng hướng gồm 5 ô vuông **1m · 5m · 15m · 45m · tham chiếu theo mã**. Tên khung theo TradingView; mỗi ô có mũi tên ↑/↓, màu theo nến tăng/giảm và nền cùng màu tô mờ; đánh dấu khung chính đang xem.
- Sau tổng hợp, người dùng nói “hoàn thiện luôn”, “build”, “tiếp tục”, “Vừa rồi bị gián đoạn, kiểm tra lại ghi chú và hoàn thiện đúng yêu cầu”: đã cho phép triển khai1.3.0. TP phải giữ dấu mốc chạm trước khi dời; chưa tự đặt tỷ lệ chốt một phần. Mặc định thoát theo khung xem, LTF thử nghiệm tắt. Mặc định nhóm là mốc tham khảo, chưa tuyên bố tối ưu.
- Có công tắc1m riêng (mặc định tắt) được người dùng chọn rõ cho cả BUY/SELL/thoát/đảo chiều; bảng hướng dẫn hai trang mặc định tắt; dòng Xu hướng có nhãn trái+năm ô phải theo thời gian, khung đang xem nền khác.
- Yêu cầu bản quyền mới nhất: bỏ logo ảnh; giữ dòng secPhan ver 1.3.0 ở dưới, màu tím trần (#d500f9), tooltip có ©2026 @phucduckhanh, Email: phucduckhanh@gmail.com, Telegram: te.me/phucduckhanh. Màu tím thay yêu cầu vàng trước đó.
- Giai đoạn chỉ ghi nhật ký kết thúc khi có yêu cầu hoàn thiện/build; xem Phần5 và biên bản kiểm tra để biết kết quả thật.

**Các thống nhất trước đây (giữ để truy vết; đối chiếu cập nhật phía trên và các ghi nhận mới hơn ở Phần 3/4)**

**Nguyên tắc hiển thị ĐÃ CHỐT (người dùng 21:52: "Những cái này đã chốt rồi, sao cứ phải nhắc lại mãi") — áp dụng đủ, tự kiểm trên chart trước khi báo**
- Giao diện theo nguyên tắc 3.5.0; logic mới, không lấy bộ lọc 3.5.0.
- Không chèn nhau, không chèn nến; nhãn xa nến, xếp so le; nến sau chạm thì dời nhãn.
- Cột khuyến nghị bên phải NHƯ 3.5.0: thứ tự giá mặc định (Mục tiêu / MUA-BÁN / SL), nhãn đặt đúng giá, mũi tên ngang thẳng (MUA/BÁN về nến vào); chỉ trùng mới góc vuông; không mũi tên chéo; nhãn SL cam luôn thấy rõ (21:56).
- Nhãn vào/đóng gần nến như 3.5.0 (mục 57): đoạn chấm đứng mảnh + mũi tên NGANG vào đúng giá.
- Nhãn vào: MUA dưới SL, BÁN trên SL; nhãn đóng ngoài đỉnh/đáy lệnh; chữ ngắn, chi tiết trong tooltip; bảng không tràn chữ.
- 5 phần mục tiêu: màu đậm → nhạt, không ghi 1/5; vạch chấm mờ mảnh ở mỗi mức; vùng khuyến nghị đổi theo từng nến.
- Menu: lựa chọn trước, thông số số ở dưới.
- Chốt lãi theo khung 1' mọi khung, nến 1' thứ 2 xác nhận; không chốt sớm khi xu hướng + khối lượng khoẻ.

**Nguyên tắc làm việc**
- Thảo luận và ghi vào nhật ký trước; chỉ làm khi người dùng nói rõ "làm" hoặc "triển khai". "Đồng ý" chưa phải lệnh làm. Cả việc tải dữ liệu hay chạy nghiên cứu cũng chờ "làm".
- Mọi trao đổi đều ghi vào nhật ký (người dùng 11/12 15:40).
- Không đưa tài khoản, mật khẩu, số dư vào kho. Không xuất bản script lên TradingView.
- Dữ liệu: ~~chỉ tải và lưu dữ liệu Việt Nam~~ (bỏ 18/12/2026) → đủ 5 loại theo thứ tự Ngoại tệ/CFD → Vàng/bạc → Crypto → Cổ phiếu Mỹ + Chỉ số → Cổ phiếu VN sau cùng.

**Tách dự án (11/12 14:00)**
- secPhan = chỉ báo TradingView độc lập, phân tích kỹ thuật thuần: không vốn, không phí sàn, không lợi nhuận tiền, kể cả khi nghiên cứu.
- Robot MT5, vốn, phí, lọc mã theo lợi nhuận, lịch lọc mã 6:04 chuyển sang robPhan. Ghi chú chuyển giao ở `robPhan-ghi-chu.md` trong thư mục project.

**secPhan 1.0.0: xây mới từ đầu (mục 77–96)**
- Phiên bản đầu tiên là 1.0.0. Bản cũ 3.5.0 chỉ để tham khảo; khi làm sẽ chuyển sang nhánh `luu-tru-v3`. Xoá Release/tag cũ cần xác nhận lúc làm.
- Hai việc: (1) một khung độc lập ra MUA/BÁN, SL, mục tiêu, có chỉ rõ căn cứ; (2) tuỳ chọn xu hướng khung cao hơn (Tắt / Hiện / Lọc), lọc tích từng khung, mặc định 45'.
- Bộ công cụ lõi (mục 82, chốt 17:11): EMA 20/50/200, MACD 12/26/9, ADX/DMI 14, Supertrend 10/3, RSI 14, Stochastic 14/3/3, CCI 20, Bollinger 20/2, ATR 14, khối lượng/MA20, đỉnh/đáy (Dow), Fibonacci, mẫu nến. Nghiên cứu thêm: Squeeze Momentum, Aroon 25; WaveTrend chỉ nghiên cứu; Ichimoku tuỳ chọn.
- Tham số mặc định là chuẩn sách. Sau kiểm thử được chỉnh riêng từng dòng mã nếu tốt hơn rõ và bền qua các giai đoạn (mục 85).
- Thước đo khách quan, không dùng lợi nhuận: tỉ lệ đúng hướng sau 5/10/20 nến, biên thuận/nghịch theo ATR, tỉ lệ nhiễu, độ trễ so với đỉnh/đáy, % nhịp giữ được, số lần chốt non.
- Không bán khi giá tăng và khối lượng tốt, kể cả đã vượt mục tiêu (mục 86); xác nhận khung trên liên tục (mục 87).
- Một mục tiêu kỳ vọng động thay cho TP1/2/3 (mục 88), vùng mục tiêu chia 5 phần mờ dần, tỉ lệ thành công = % quãng đường giá đạt (mục 94).
- SL dời theo cấu trúc giá, chỉ dời theo hướng có lợi (mục 89).
- Chốt theo khung dưới + chờ 1 nến xác nhận (mục 90); 1' là ứng viên chính (mục 96), vẫn chạy thử so với 5'/15'.
- Lệnh đã qua ghi % thay đổi giá và số bước giá, không ghi tiền (mục 92). Ô đòn bẩy theo loại mã chỉ để xem (mục 83).
- Hiển thị gọn, rê chuột mới ra đủ thông tin (mục 81).
- Cổ phiếu VN T+2: mũi tên T0 (nến vào), T1 (nến đầu ngày giao dịch kế), T2 (nến đầu phiên chiều 13:00 ngày giao dịch thứ hai, sớm nhất bán được); thoát trước T2 ghi "Thoát – chưa bán được (T+2)" (mục 96).
- EURUSD 1'/5': quan sát trên bản 3.5.0 làm mốc để so bản mới trên TradingView (mục 91, 95).
- Sau khi xây: biên dịch, so với bản Python, xem trên TradingView, đối chiếu từng điểm đã chốt (mục 80).

**Dữ liệu và lịch**
- Dữ liệu VN ở thư mục project `secphan/du-lieu-vn/` (m1 26 mã, fut VN30F1M, tick). Nến ngày nhiều năm sẽ lưu ở `du-lieu-vn/ngay/`.
- Lịch "Thu dữ liệu VN cuối phiên" 15:10 thứ Hai–thứ Sáu, dùng môi trường "secPhan (dữ liệu VN)".

**Ghi nhận 11/12 17:16:** "Tạm thời với cổ phiếu VN, mình làm secPhan sau khi chốt đủ rồi" — hiểu là: tạm thời làm việc với cổ phiếu VN; chỉ xây secPhan khi đã chốt đủ mọi điểm (mục 97).

**Mục 99 (11/12 17:29):** GIỮ tất cả bản secPhan cũ để đối chiếu (Release, tag v1.0.0–v3.5.0, file pine/ex5); bản 3.5.0 để nguyên. Bỏ ý xoá Release/tag cũ ở mục 77. Bản mới 1.0.0 cần tên tag riêng để không trùng tag v1.0.0 cũ.

**Việc tiếp theo (chờ "làm")**: nghiên cứu trên dữ liệu VN → báo cáo Claude Doc → xây 1.0.0 → kiểm tra mục 80.

## Phần 2. Bảng ghi chú (mục 1–101)

### Cách dùng

Bảng này gom mọi ý cần nghiên cứu cho secPhan v3.0.0. Mỗi ý ghi một dòng, thảo luận và kiểm thử trước; chỉ sửa code, TradingView và GitHub khi đã thống nhất và có lệnh "làm". Ý nào đã làm thì ghi phiên bản vào cột Trạng thái.

### Các mục đang mở

12 mục đang mở, mới nhất ở trên. Mục 1 là góp ý của bạn lúc 08:55 ngày 10/12.

| # | Nhóm | Ghi chú / quan sát | Đề xuất hoặc cần kiểm thử | Trạng thái |
| --- | --- | --- | --- | --- |
| 1 | Hiển thị | Giữa SL, giá vào (MUA/BÁN), TP1, TP2, TP3 cần có vạch mờ để nhìn rõ ranh giới các vùng | Kẻ đường mờ, nét đứt, mảnh ở mỗi mức giá (SL, vào, TP1–TP3), cả ở lệnh đang chạy lẫn lệnh đã qua; chọn màu và độ mờ cho dễ nhìn mà không che nến | Đã làm v3.1.0 |
| 42 | Kiểm thử | Người dùng 10/12 16:59: lướt nến cố định 45', xem nến 15' để canh điểm vào có phù hợp không | s63 (tín hiệu v3.2, BTC+ETH+vàng 2020–11/2026, cộng R sau phí, SL giữ đúng mức giá): vào ngay +722R; chờ hồi 0,25 ATR trong 3 nến 15' rồi vào thị trường nếu không hồi +717R; Supertrend 15' cùng chiều +728R (gần như trùng); chờ 15' ngược rồi quay lại +542R (vàng nhỉnh +146R so với +125R nhưng crypto kém); chờ hồi mà không hồi thì BỎ: +190 đến +480R (bỏ lỡ đúng các lệnh chạy mạnh). Kết luận: canh 15' không tăng lời; không bao giờ bỏ lệnh vì chưa có giá đẹp. Xem 15' chỉ để vào tay đỡ vội; muốn biểu đồ 15' vẫn hiện tín hiệu 45' thì đặt Khung lướt = 45 phút | Đã kiểm, không đề xuất |
| 43 | Kiểm thử | Người dùng 10/12 17:08: nghiên cứu kho bitPhan, nhận xét những gì dùng được cho secPhan | s64 (cộng R sau phí, 2020–23 / 2024–25 / 2026, không chặn sụt vốn): secPhan v3.2 BTC +145/+95/+46 = +287R, ETH +139/+121/+50 = +310R, vàng +76/+27/+22 = +125R, tổng +722R. Chế độ phá vỡ của bitPhan (EMA21/55 + QC EMA50 + ADX ≥ 18 + kênh 20 nến + SL kéo) BTC +41R, ETH +21R (âm 2020–23), vàng +65R, tổng +127R. Phí gấp đôi: secPhan +534R, phá vỡ +81R. Kết luận: giữ Supertrend, không thêm chế độ phá vỡ. Ý nên lấy: (a) kiểm thử phí gấp đôi thành bước cố định trước mỗi bản; (b) robot thêm trần giá trị vị thế (notional) bên cạnh trần ký quỹ 50%; (c) ca kiểm tra tự động chống nhìn trước dữ liệu trong kiem-thu; (d) bản strategy() để xem Strategy Tester trên dữ liệu Pepperstone (vướng giới hạn 1 script gói Basic). Không lấy: chặn vào lệnh khi sụt 10% (làm bitPhan ngừng giao dịch từ giữa 2026), lớp dự báo xác suất (kém tần suất nền), điểm đồng thuận EMA/ADX, rủi ro 0,5%/lệnh | Chờ thảo luận (a)–(d) |
| 44 | Kiểm thử + hiển thị | Người dùng 10/12 17:26: tham khảo bitPhan, nhận xét secPhan còn thiếu gì | s65: lệnh secPhan v3.2 giữ TB 0,6–0,7 ngày (crypto, \~47% lệnh qua đêm), vàng 1,8 ngày (73% qua đêm). Phí qua đêm giả định như bitPhan (crypto 18%/năm, vàng 4%/năm trên giá trị vị thế): BTC −46R, ETH −46R, vàng −15R → tổng +722R còn \~+615R; vẫn rất dương nhưng các con số trước đây chưa trừ swap. Đề xuất: (e) mọi kiểm thử từ nay trừ swap thực của Pepperstone (lấy từ MT5 demo); (f) bảng/nhãn ghi mức giá đảo chiều (đường Supertrend: đóng nến qua X là thoát/đảo) như kịch bản vô hiệu của bitPhan; (g) khi chạy demo, ghi nhật ký từng lệnh robot (giá khớp, trượt, phí, swap) để đối chiếu TV. Không cần: máy quét 8 mã (danh sách chỉ 3 mã), dừng lỗ ngày/sụt 10% | Chờ thảo luận (e)–(g) |
| 45 | Robot + TV + tài liệu | Người dùng 10/12 17:33 gửi tệp "Nhận xét mã nguồn secPhan" (v3.2.1) | Đã đối chiếu mã. ĐÚNG, nên sửa ngay (v3.2.2): (1) báo ✓ mỗi giờ và 2 cảnh báo vốn KHÔNG BAO GIỜ gửi vì biến hb/fLow/fDd chưa được tạo (GlobalVariableSetOnCondition trả false); (2) đóng lệnh lỗi vẫn coi như hết lệnh rồi có thể mở chiều ngược → kiểm tra lại vị thế thật trước khi mở; (3) Strategy Tester tự nhận giờ ra 0 → backtest dựng nến 45' sai mốc → khi chạy trong Tester dùng GMT+2/+3 theo giờ hè Mỹ; (4) nhánh thêm lệnh khi chia lại vốn chưa kiểm spread và lô tối đa; (5) robot từ chối chạy nếu tài khoản không phải hedging; (6) mt5/README.md còn mô tả robot 1.x (1%, dừng 15%, 4 TP). ĐÚNG nhưng nhẹ: tổng rủi ro có thể vượt 3% tối đa \~1 phút tới lần chia lại kế tiếp; Pine khi xem biểu đồ nhỏ hơn khung lướt bỏ qua nến đầu khi kiểm SL, QC có thể lệch ở ranh giới nến QC (chỉ ảnh hưởng thống kê trên biểu đồ 15'). Phần nghiên cứu: s16 cũ xếp lệnh trong ngày sai (ảnh hưởng các số %/năm lãi kép, không ảnh hưởng cộng R); thiếu s53/s56/s57, dữ liệu không nằm trong kho (cố ý); nguy cơ chọn tham số theo giai đoạn kiểm chứng (s64 cho thấy lời ở cả 3 giai đoạn). | Chờ "làm" v3.2.2 |
| 46 | Kiểm thử | Người dùng 10/12 17:35: lướt đúng, kịp, có lợi, tránh bỏ nhịp mạnh mà secPhan không báo | s66/s66b (nến 45' mốc UTC, có tính lệnh đảo chiều, sau phí + swap giả định, 2020–23/2024–25/2026). Nhịp mạnh = 12 giờ sau giá đi ≥ 3 ATR. secPhan hiện tại đang có lệnh đúng chiều ở BTC 24%, ETH 49%, vàng 23% số nhịp mạnh; phần lỡ chủ yếu do lọc QC (BTC 54%, vàng 58%), lỡ sau SL chỉ 2–12%. Tổng hiện tại +551R. Thêm cách vào đều GIẢM lời: vào lại sau SL khi phá đỉnh/đáy 20 nến +522R; vào muộn khi QC quay cùng chiều +523R; vào lại lệnh bị lọc khi phá 20 nến +512R; cả hai +467R; phá 20 nến bất kỳ +466R. Nhận lệnh ngược QC nếu "mạnh": BTC phá 20 nến +194R (hiện 227), nến dài >1,5 ATR +156R, nhận hết +110R; vàng +82/+60/+53R (hiện 111). Kết luận: các nhịp mạnh bị lỡ không nhận ra trước được; muốn bắt thì phải nhận thêm nhiều lệnh thua, tổng lời và sụt vốn đều xấu đi. Giữ v3.2; tín hiệu ngược QC đã có tam giác + thông báo để vào tay khi thấy có lý do ngoài kỹ thuật (tin tức). | Đã kiểm, không đề xuất |
| 47 | Cổ phiếu VN | Người dùng 10/12 17:42: viết cho cả chứng khoán VN có ảnh hưởng gì không; 17:43 ghi chú để sau phát triển | Không ảnh hưởng tín hiệu vàng/BTC/ETH (secPhan nhận loại mã trước; robot MT5 không có CP VN). Cái giá: mã dài hơn, gần giới hạn thời gian gói Basic, mỗi lần sửa phải kiểm thêm. Bằng chứng yếu: nến ngày chỉ có giá đóng (dựng lại cao/thấp), dữ liệu trong phiên \~1 năm (2026 giảm), lướt hai chiều giả định có hàng sẵn/2 tài khoản. Hướng phát triển sau: (1) lấy dữ liệu OHLC đầy đủ nhiều năm (VNDirect/Entrade, cả nến ngày) rồi kiểm lại; (2) sửa s54 chạy được (thiếu khoá 'vn' trong COSTF/FIN); (3) xét tách bản riêng cho CP VN nếu ít dùng; (4) DNSE realtime để mở khung phút. Hiện coi là thử nghiệm, chỉ tham khảo khi đặt lệnh tay trên DNSE. | Để sau phát triển |
| 48 | Danh sách mã | Người dùng 10/12 17:44: nghiên cứu thêm mã giao dịch có lợi để thêm vào danh sách | s67 (cộng R sau phí + swap giả định, 2020–23/2024–25/2026). Crypto 45' tham số v3.2 (QC 4h, phí altcoin giả định 0,12%): BTC +119/+75/+38, ETH (không lọc) +104/+53/+42; altcoin không mã nào dương đủ 3 giai đoạn ngoại trừ ADA +45/+40/+5 (+92R, yếu dần); SOL +94/+10/−24, AVAX +105/+22/−60, XLM +40/+10/−12, LINK +16R; âm: BNB, XRP, DOGE, LTC, BCH, DOT, UNI, TRX. CP Mỹ nến ngày chỉ MUA (17 mã lớn, \~3 lệnh/năm/mã): hầu hết dương, NVDA +35R, AVGO +21R, GOOGL +20R, ORCL +15R, AAPL/QCOM/TSLA +14R, META/CSCO/MSFT/ABBV/CRM +11–12R; ADBE −5R, MA 0. Lưu ý: danh sách CP chọn theo người thắng hôm nay (thiên lệch sống sót); EURUSD chỉ có 6 tháng dữ liệu, chỉ số/bạc chưa có dữ liệu. Đề xuất: giữ BTC/ETH/vàng cho lướt 45'; không thêm altcoin (ADA chỉ theo dõi); thêm nhóm CP Mỹ nến ngày chỉ MUA (NVDA, AVGO, GOOGL, ORCL, AAPL, MSFT, META) hoặc chỉ số US500/NAS100 (cần kiểm khi có dữ liệu). Thêm mã làm chia nhỏ tổng rủi ro 3%. | Chờ thảo luận |
| 49 | Danh sách mã tự động | Người dùng 10/12 17:45: sau này viết để tự chọn danh sách mã, cập nhật hằng ngày; nếu TradingView không làm được thì để robot làm | TradingView: Pine không tự sửa được danh sách theo dõi; chỉ làm được một bảng sàng lọc (tối đa \~40 mã gọi request.security) xếp hạng mã theo trạng thái Supertrend/QC và kết quả gần đây, người dùng tự thêm mã. Robot MT5: làm được đầy đủ — mỗi ngày quét toàn bộ mã trong Market Watch (crypto, CP Mỹ, chỉ số), chạy lại logic secPhan trên dữ liệu gần nhất (vd 1–2 năm), chọn mã có cộng R dương và ổn định theo giai đoạn, tự giao dịch các mã được chọn và gửi danh sách qua thông báo; cần chống chọn theo may (yêu cầu dương nhiều giai đoạn, tối thiểu số lệnh, giới hạn số mã). Tiêu chí ban đầu lấy từ s67 (mục 48). Làm sau khi robot v3.2.2 chạy ổn trên demo. Người dùng 10/12 17:48 (cho robot): mỗi ngày chọn 5 mã có cơ hội lợi nhuận cao nhất trong danh sách để giao dịch. Gợi ý cách xếp hạng: cộng R sau phí + swap của logic secPhan trên 1–2 năm gần nhất, chỉ nhận mã dương ở cả nửa năm gần nhất lẫn cả kỳ, đủ số lệnh tối thiểu; ưu tiên mã ít cùng chiều với nhau (không chọn 5 altcoin cùng chạy theo BTC); mã đang có lệnh mà rớt khỏi top 5 thì giữ tới khi lệnh đóng, không mở lệnh mới; tổng rủi ro 3% chia cho 5 mã. Gửi danh sách 5 mã qua thông báo mỗi sáng. s68 (10/12 17:55, 33 mã, 2 năm tới 11/2026, sau phí + swap giả định): đạt tiêu chí (dương 2 năm, 6 tháng, cả kỳ, ≥4 lệnh): ETH +47R, BTC +46R, vàng +34R, ADA +30R, MSFT +3R, AMGN +3R. Tương quan vị thế đều < 0,5 → chọn 5: ETH, BTC, vàng, ADA, MSFT. Không đạt vì 6 tháng gần âm: DOGE, XLM, XRP, GOOGL, AVGO, ORCL, NVDA; còn lại âm 2 năm. CP Mỹ nến ngày chỉ 4–8 lệnh/2 năm nên xếp hạng kém tin cậy. | Để sau phát triển |
| 50 | Hiển thị | Người dùng 11/12 09:19: khi xem một mã, ghi chú có nhắc khung hợp lý nhất không | Có: bảng Đầy đủ dòng "Khuyên dùng" (✓ khi đúng, cam + cách đổi khi lệch); bảng Gọn thêm "· nên mở 45'" cuối dòng Hướng khi lệch. Lỗi nhỏ: bảng Gọn với CP Mỹ/chỉ số đang xem khung phút vẫn ghi "nên mở 45'" trong khi khuyến nghị là biểu đồ Ngày → sửa bảng Gọn dùng đúng lời khuyên theo dòng mã (CP Mỹ/chỉ số: "nên mở Ngày"; biểu đồ lớn hơn khung lướt: "mở 45'"). Sửa \[hiển thị\] ở bản sau. | Chờ làm |
| 51 | Kiểm thử | Người dùng 11/12 09:23: 45' là tiêu chuẩn; khung nhỏ hơn cần hệ quy chiếu khác | s69 (cùng nguồn nến 5', 2020–11/2026, cộng R sau phí + swap). Chuẩn 45': BTC +230R sụt 33R, ETH +202R sụt 58R, vàng +111R sụt 23R = +543R. 5' (hệ số 2/3/4, SL 2/3, QC 15'/45'/3–4 giờ/45'+3–4 giờ): mọi bộ đều lỗ hoặc \~0 (BTC tốt nhất −456R, ETH −13R, vàng +20R sụt 213R). 15': tốt nhất từng mã BTC hs4 SL2 QC 4h +239R sụt 88R; ETH hs3 SL2 QC 90' +275R sụt 64R hoặc QC 45'+4h +232R sụt 30R; vàng hs4 SL2 QC 3h +118R sụt 102R — ngang chuẩn nhưng sụt vốn gấp 2–4 lần (trừ ETH) và chọn từ 30 bộ nên dễ trùng may. Một bộ chung 15' hs3 SL2 QC 45'+3–4 giờ: BTC +138, ETH +232, vàng +18 = +388R < +543R. Kết luận: giữ 45' là khung quyết định; khung nhỏ chỉ để nhìn (mục 50). ETH 15' QC 45'+4h đáng theo dõi thêm. | Đã kiểm, không đề xuất |
| 52 | Kiểm thử | Người dùng 11/12 09:36: 45' quyết định vào lệnh, 5'/15' chọn lệnh con để tối ưu; khung nhỏ chỉ để vào, thoát theo 45' | s70/s70b (sau phí + swap, 2020–11/2026). Chuẩn: BTC +230R, ETH +202R, vàng +111R. (1) Chờ nhịp chỉnh khung nhỏ quay lại cùng hướng mới vào: lời mỗi lệnh gần như không đổi nhưng bỏ nhiều lệnh, tổng giảm (BTC +89 đến +197R, ETH +22 đến +145R, vàng +71 đến +110R). (2) Chờ tối đa 1 nến 45' trông tốt (BTC +297R, ETH +238R) nhưng thực chất là vào trễ 45'; thử trễ 5' đến 135' kết quả nhảy lung tung (ETH: 30' +152R, 45' +237R, 60' +171R) nên là nhiễu. (3) Lệnh mẹ + 1–2 lệnh con khi khung nhỏ quay lại cùng hướng: tổng tăng (BTC 5' +551R sụt 61R, vàng 5' +319R sụt 55R, ETH 5' +397R sụt 136R) nhưng lời TB mỗi lệnh ngang lệnh mẹ, nên bản chất là nhồi thêm rủi ro; quy về cùng mức rủi ro thì BTC ngang, vàng hơn \~7%, ETH kém \~20%. | Đã kiểm, chờ người dùng quyết |
| 53 | Hiển thị TV | Người dùng 11/12 09:49: cần XEM trong khung 5'/15'; robot vẫn theo lệnh 45' | Đề xuất (gộp mục 50): biểu đồ 5'/15' vẫn lấy lệnh 45' làm chuẩn (cố định Khung lướt 45'). Vẽ trên khung nhỏ: đường đảo chiều 45' dạng bậc thang, nhãn MUA/BÁN/thoát 45' đúng nến nhỏ lúc nến 45' đóng, vùng lệnh 45' đang chạy (vào/SL). Thêm chấm nhỏ "vào đẹp" khi khung nhỏ chỉnh xong và quay lại cùng hướng lệnh 45' (chỉ gợi ý vào tay hoặc nhồi lệnh, không tính vào thống kê, robot không dùng). Bảng ghi "Lệnh 45': MUA từ HH:MM · thoát khi nến 45' đóng dưới X". Mặc định chấm vào đẹp bật trên khung < 45'. | Chờ "làm" |
| 54 | Hiển thị TV | Người dùng 11/12 09:52: các thông tin đang đưa ra nên có mũi tên chỉ, hiện đang chèn nến và khó nhìn | Đề xuất: nhãn vào lệnh và nhãn đóng lệnh (3 dòng, đặt sát nến) dời ra xa nến, cách 2–3 ATR phía trên/dưới vùng giá 10 nến gần nhất; kẻ mũi tên mảnh từ nhãn tới đúng điểm vào/đóng. Nhãn rút còn 1–2 dòng (vd "MUA 2.345 · SL 2.320" / "✓ +1,8R"), chi tiết để trong tooltip. Nhãn liền nhau so le để không chồng. Tín hiệu ngược QC và lệnh bị bỏ giữ dấu nhỏ sát nến. Cột nhãn bên phải (lệnh đang chạy) giữ nguyên. | Chờ "làm" |
| 54b | Hiển thị TV | Người dùng 11/12 09:53: không phải rút gọn nhãn | Sửa mục 54: GIỮ NGUYÊN nội dung nhãn, chỉ dời nhãn ra xa nến và kẻ mũi tên chỉ đúng điểm vào/đóng; nhãn liền nhau so le. | Ghi chú, làm sau (cùng mục 50, 53) |
| 55 | Hiển thị TV + robot | Người dùng 11/12 09:54: ghi rõ "Quy chiếu" (không viết tắt QC) | Thay mọi chữ "QC" bằng "quy chiếu": Pine \~15 chỗ (nhãn "△ MUA ngược QC", "SL ngược QC", dòng "Ngược QC (ảo)", bảng, tooltip, ghi chú ô nhập, thông báo "secPhan \[ngược QC, vào tay\]"), robot mq5 4 chỗ (thông báo), LOGIC.md 3, HUONG-DAN.md 4. Claude từ nay viết đủ "quy chiếu" trong trao đổi và ghi chú. | Chờ "làm" |
| 56 | Kiểm thử | Người dùng 11/12 10:17–10:25: làm độc lập hẳn 1', 5', 15' (không dựa 45'), áp cách lọc danh sách đã chốt; thêm EUR/USD; vàng bán ngược quy chiếu có lời lớn, vẫn tiếc | s73: 21 kiểu × 16 crypto + vàng + EUR/USD, sau phí + swap. 1': 2/84 bộ có lời → loại. 5': 1/357 có lời (ETH phá vùng mở phiên NY +39R, lỗ 2020–25) → loại. 15': 28/357 có lời; qua lọc (2 năm, 6 tháng, cả kỳ) và dương cả 3 giai đoạn: 6 bộ, gần như toàn ETH: Supertrend hệ số 4 + EMA200 +329R sụt 72R (6 tháng gần chỉ +1,8R), hệ số 3 + EMA200 +283R; vàng phá kênh 55 + EMA200 +109R sụt 120R. EUR/USD âm hết (dữ liệu thiếu 2022–25). s74 vàng BÁN ngược quy chiếu: 2020–26 +111R → +36R, kém mọi năm; Pepperstone 31/08–11/12: 17 lệnh +0,1R. Đề xuất: giữ 45'; khung nhỏ chỉ ETH 15' Supertrend hệ số 4 + EMA200 đáng theo dõi thêm. | Đã kiểm, chờ người dùng quyết |
| 57 | Hiển thị | Người dùng 11/12 10:53 (sau khi xem v3.4.1): mũi tên và nhãn khuyến nghị nên chỉ NGANG (như cột nhãn bên phải), tránh lấp vào nhau và vào nến; dễ nhìn hơn mũi tên thẳng đứng của v3.4.1. | v3.4.1 đã làm mục 54/54b (nhãn dời xa nến, mũi tên thẳng đứng, giữ nội dung) và 55 (viết đủ "quy chiếu"). Mục này sẽ đổi mũi tên sang ngang. | Ghi chú, làm sau khi chốt |
| 58 | Bảng | Người dùng 11/12 10:53: trên cùng bảng thông tin mỗi mã ghi rõ nên mở khung nào hợp lý nhất (45'); dòng Hướng tăng/giảm ghi rõ theo quy chiếu nào; thêm hướng cho từng khung 1', 5', 15', 45'... | Chờ kết quả s75 (quy chiếu cho từng khung nhỏ) để ghi đúng quy chiếu. | Ghi chú, làm sau khi chốt |
| 59 | Kiểm thử | Người dùng 11/12 10:46–10:48: sao vàng 15' lại quy chiếu 1,5 giờ? Thử 1' quy chiếu 5', 15', 45'; 5' quy chiếu 15', 45'... | s75 đang chạy (vàng, BTC, ETH; hệ số 2/3/4; SL 2 ATR; sau phí + swap). | Đang kiểm |
| 59b | Kiểm thử | Kết quả s75 cho mục 59 (2020–26, Supertrend hệ số 2/3/4, SL 2 ATR, sau phí + swap). | 15' hệ số 4: vàng quy chiếu 3 giờ +118R ≈ 1,5 giờ (đang dùng) +115R, 1 giờ +87R, 45' −3R. BTC quy chiếu 4 giờ +239R sụt 88R > 1 giờ (đang dùng) +160R > 45' +37R. ETH EMA200 +329R > 1,5 giờ +227R > 45' +218R > 1 giờ (đang dùng) +195R. 5': gần như mọi bộ lỗ hàng trăm tới hàng nghìn R; chỉ vàng quy chiếu 15' +20R (sụt 213R). 1': mọi bộ lỗ hàng nghìn R. Gợi ý: 15' dùng chung quy chiếu với 45' (vàng 3 giờ, BTC 4 giờ), ETH lọc EMA200; 1'/5' chỉ để xem. | Đã kiểm, chờ người dùng quyết |
| 60 | Tín hiệu | Người dùng 11/12 10:59 (xem chấm xám "MUA bị bỏ: ngược phía EMA200 khung 5'"): có thể lọc khung trên chính là vướng mắc; làm ô lựa chọn, mặc định BỎ so khung phía trên (quy chiếu / EMA200) cho mọi khung lướt. | Hiện ô "Khung quy chiếu (lướt)" đã có "Không lọc" cho 15'/45' nhưng mặc định lọc; EMA200 của 1'/5' chưa có ô tắt. Kiểm thử: bỏ lọc giảm lời (vàng 15' +115R → −166R; BTC 45' khoảng −119R), cần cân với quy tắc chọn theo tổng R cao nhất. | Ghi chú, làm sau |
| 60b | Tín hiệu | Người dùng 11/12 11:00 nói rõ mục 60: chỉ áp cho bảng / chỉ báo TradingView (ô lựa chọn, mặc định bỏ so khung phía trên). Robot GIỮ NGUYÊN lọc đã chốt vì an toàn và có lợi. | Thay cho phần đề xuất của mục 60: không đổi robot; TV thêm ô bật/tắt lọc khung trên, mặc định tắt. | Ghi chú, làm sau |
| 61 | Cài đặt | Người dùng 11/12 11:05: nhóm 1. Khung có 3 ô (Chế độ, Khung lướt, Khung quy chiếu) là thừa; lướt theo khung biểu đồ, quy chiếu tự động như đã chốt, chỉ cần một ô Lọc / Không lọc. | Claude đồng ý: gộp thành một ô "Lọc khung trên" (TV mặc định tắt theo mục 60b; bật thì dùng quy chiếu tự động theo mã, 1'/5' dùng EMA200). Khung tín hiệu = khung biểu đồ; biểu đồ Ngày trở lên = nến ngày. Cần chốt: biểu đồ 1 giờ/4 giờ ra tín hiệu ở chính khung đó hay vẫn 45'. Robot không đổi. | Ghi chú, làm sau |
| 62 | Nguyên tắc | Người dùng 11/12 11:28 chốt nguyên tắc (gom mục 58, 60, 60b, 61): ROBOT làm theo đã thống nhất: xem khung xu hướng (quy chiếu) và giao dịch ở khung tối ưu (45'). TRADINGVIEW: mặc định chỉ đánh giá mua/bán ở chính khung đang xem; bảng thông tin ghi rõ đang tham chiếu khung nào; có ô chọn lọc tín hiệu theo khung trên. | Khác với bản hiện tại (v3.4.1): TV đang mặc định CÓ lọc; biểu đồ 1 giờ/4 giờ vẫn ra tín hiệu 45'; bảng chưa ghi khung tham chiếu ở dòng Hướng; nhóm 1. Khung còn 3 ô. Robot không đổi. | Đã chốt, chờ "làm" |
| 63 | Nguyên tắc | Người dùng 11/12 11:31: TV không quan tâm phí các sàn (việc độc lập); tính phí chỉ để nghiên cứu, thống kê, nhận xét, phục vụ robot. Khi build phải nhắc: có khác biệt gì liên quan robot không, khuyến nghị sửa robot theo hay không cần. | Khi làm mục 62: bỏ cảnh báo đỏ "sau phí lỗ" khỏi bảng TV (giữ trong tài liệu kiểm thử); dòng Tổng trên bảng cân nhắc ghi R trước phí. Mỗi lần build kèm mục "Ảnh hưởng tới robot". | Đã chốt, chờ "làm" |
| 64 | Trạng thái | Rà lại 11/12 11:50: các mục đã làm nhưng cột Trạng thái còn ghi chờ. | Đã làm: 10, 26–31, 33, 39, 40, 41 (v3.2.0–3.2.1); 45 (v3.3.0); 54, 54b, 55 (v3.4.1). Thay bởi mục 62: 50, 58, 60, 60b, 61. Mục 53 đề xuất bỏ (ngược nguyên tắc mục 62), chờ người dùng quyết. 59 xem 59b. | Cập nhật trạng thái |
| 65 | Nguyên tắc | Người dùng 11/12 11:52 chốt chi tiết cho mục 62: (1) khung nào ra tín hiệu khung đó, kể cả 2–4 giờ; chỉ khi tích ô lọc mới dùng khung quy chiếu. (2) Quy chiếu tự động lưu ý ETH khác (ETH 45' không lọc; 15' lọc EMA200). (3) Bảng thêm hướng của các khung TRÊN khung đang xem (không chỉ 1'/5'/15'/45'). (4) Phí: TV có ghi chú là thống kê tính theo phí giao dịch. (5) Mục 59b: CÓ — khi bật lọc, 15' dùng vàng 3 giờ, BTC 4 giờ, ETH EMA200. (6) Mục 53: hiện đường/nhãn 45' trên biểu đồ nhỏ KHI BẬT lọc, màu khác với màu tín hiệu của khung đang xem. | Ảnh hưởng robot: không (robot giữ 45' có lọc như đã chốt). | Đã chốt, chờ "làm" |
| 66 | Nguyên tắc | Người dùng 11/12 12:12 chốt thêm cho mục 62/65: khung 2 giờ, 3 giờ, 4 giờ khi bật lọc quy chiếu nến ngày; bảng hiện hướng các khung trên theo danh sách cố định 1', 5', 15', 45', 3 giờ (crypto 4 giờ), Ngày, chỉ khung lớn hơn khung đang xem; TV mặc định tắt lọc nên muốn thấy đúng lệnh robot thì tích lọc trên biểu đồ 45' (ghi trong hướng dẫn). Tham số khi không lọc (độ nhạy Supertrend, SL theo ATR từng khung): người dùng hỏi lại, chưa chốt. Người dùng: còn thiếu nội dung lọc danh sách cổ phiếu. | Ảnh hưởng robot: không. | Đã chốt 3/4 ý, chờ làm |
| 67 | Danh sách mã | Người dùng 11/12 12:12–12:21: thiếu nội dung lọc danh sách cổ phiếu. Chia 2 phần: (1) Claude lọc mã bằng kiểm thử theo 3 mốc (toàn kỳ, 2 năm, 6 tháng, sau phí), cập nhật định kỳ hoặc khi người dùng nhắn; danh sách dùng cho TV và robot. (2) Bảng sàng lọc trong secPhan (bật/tắt), theo dõi trực tiếp các mã trong danh sách: hướng, tín hiệu gần nhất, lệnh đang chạy; nếu tích ô lọc thì bảng cũng lọc theo khung trên. Danh sách theo dõi TV chia 2 phần: mã đang có và mã secPhan chọn. | Giới hạn TV Basic: 1 script, \~40 lần lấy dữ liệu mã khác, 20 giây tính, vài nghìn nến mỗi mã → bảng khoảng 10–15 mã, không tự lọc 3 mốc. Ảnh hưởng robot: chỉ khi robot giao dịch thêm mã (hiện BTC/ETH/vàng). | Đã chốt, chờ làm |
| 68 | Trạng thái | v3.5.0 (11/12 13:45, theo "làm luôn thôi") đã làm những mục nào. | Đã làm: 50, 57 (mũi tên gấp: đoạn chấm đứng + mũi tên ngang vào đúng giá), 58, 60, 60b, 61, 62, 63, 65 (1)–(6), 66 (3/4 ý), 67 phần (2) bảng sàng lọc; thêm: mũi tên ▼ BÁN/▲ MUA mờ kèm lý do cho mọi tín hiệu không vào lệnh, mức thoát cập nhật mỗi nến + nhật ký, giờ thường/mạnh/rất mạnh kèm giờ VN, dòng Lọc BẬT xanh/TẮT đỏ, nhóm Hiển thị lên đầu cài đặt. Còn thiếu: HUONG-DAN.md chưa viết phần ô Lọc khung trên (66: muốn thấy đúng lệnh robot thì bật lọc trên biểu đồ 45'); 66 tham số khi không lọc chưa chốt (đang: dưới 30' hệ số 4 SL 2 ATR, từ 30' dùng tham số 45' của mã); 67 phần (1) lọc danh sách mã hằng ngày (lịch chạy lần đầu 12/12) và chia danh sách theo dõi 2 phần; 53 chấm "vào đẹp" chưa làm; 52, 56 chờ quyết; chưa so tín hiệu Python bản này (nhánh 45' bật lọc giữ code cũ); robot chưa chạy demo. | Cập nhật trạng thái |
| 69 | Danh sách theo dõi TV | Người dùng 11/12 13:45: tên danh sách theo dõi (bảng lọc) còn "secPhan v2.1.1", chưa cập nhật số phiên bản → bỏ số phiên bản, chỉ để "secPhan". | Đổi tên danh sách thành "secPhan" (làm cùng lúc chia 2 phần mã đang có / secPhan chọn của mục 67). Ảnh hưởng robot: không. | Ghi chú, làm một lượt |
| 70 | Kiểm thử | Người dùng 11/12 13:42–13:44: nghiên cứu bộ nến đảo chiều để khuyến nghị sớm (đợi đường Supertrend xanh/đỏ đổi màu luôn trễ); nến đi kèm khối lượng. | s76/s77 (45', 2020–11/2026, sau phí + swap, TB 3 mốc nến 0/15/30'): nhấn chìm, búa/pin, sao mai/hôm, xuyên/mây đen, gộp; lọc ở đáy/đỉnh 20 nến, khối lượng > 1/1,5/2 lần MA20, RSI, cùng quy chiếu; vào sớm ngược Supertrend, SL dưới nến hoặc 2–3 ATR, giữ tới khi Supertrend đổi chiều ngược. Chuẩn robot: +425R (vàng +100, BTC +137, ETH +188). Tốt nhất chỉ +433 đến +453R (+2–7%) và chỉ hơn chuẩn ở 1–2/3 mã: vd nhấn chìm + khối lượng > 2 lần MA20 + cùng quy chiếu: +446R (vàng +130, BTC +125, ETH +191). Vàng hưởng lợi đều (+20 đến +88R, sụt tăng nhẹ); BTC phần lớn kém, có mốc nến âm. Nến không kèm khối lượng thì kém chuẩn. Lệnh vào sớm thắng 25–35%. Đề xuất: không thay Supertrend; có thể (a) TV chỉ vẽ dấu gợi ý "nến đảo chiều + khối lượng" (không tính thống kê, robot không dùng), (b) thử riêng vàng vào sớm nhấn chìm/búa + khối lượng + cùng quy chiếu. Mã: /home/user/scratch/s76.py, s77.py. | Đã kiểm, chờ người dùng quyết |
| 71 | SL / TV độc lập | Người dùng 11/12 13:46: TV làm độc lập, bỏ phần số vốn / kỳ vọng, dùng đúng chỉ số (Supertrend) để đặt SL. | Hiện tại: SL bảo hiểm = giá vào ∓ k×ATR(14) nến tín hiệu (dưới 30' k=2; 30'–dưới ngày vàng/ngoại tệ 3, mã khác 2), cố định; thoát chính khi nến đóng qua đường Supertrend. s78 (45' như robot, 2020–11/2026, sau phí + swap, TB 3 mốc nến; vàng+BTC+ETH): chuẩn k ATR +425R (sụt 21/55/68R). SL = đường Supertrend lúc vào (cố định) +364R, sụt nhỏ hơn (19/42/55R). Đường − 0,25/0,5 ATR +351/+354R. SL kéo theo đường, chạm trong nến là thoát: +149R (−0,5 ATR +277R) → kém nhiều vì bị quét. Không SL cứng, chỉ thoát khi nến đóng qua đường: +403R. SL 2,5 ATR +452R. Đề xuất TV: SL hiển thị = đường Supertrend lúc vào (đúng chỉ số, lời giảm \~14% nhưng sụt nhỏ hơn), mức thoát dời theo đường mỗi nến như v3.5.0; bỏ các ô Vốn, Rủi ro %, Cỡ lệnh, đòn bẩy và dòng Cỡ lệnh khỏi TV (để cho robot). Robot giữ k ATR như đã chốt. Ảnh hưởng robot: không. | Ghi chú, làm một lượt |
| 72 | Robot (để sau) | Người dùng 11/12 13:48: đang tập trung khuyến nghị trên đồ thị, chưa làm robot; lưu ý các vấn đề phân tích để chỉnh robot sau. | Danh sách chờ cho robot: (1) s78: SL 2,5 ATR cho cả 3 mã +452R (sụt vàng 30, BTC 42, ETH 51R) so với hiện tại +425R (vàng 3 ATR, crypto 2 ATR); SL 1 ATR +476R nhưng sụt gấp đôi; cần kiểm thêm theo năm trước khi đổi. (2) s77: vàng vào sớm khi có nến nhấn chìm/búa + khối lượng > 1,5–2 lần MA20 + cùng quy chiếu: +20 đến +88R, crypto không lợi → cân nhắc chỉ cho vàng. (3) Phân bổ 50/30/20 cần xem lại vì BTC nhạy mốc nến (mục 35). (4) So robot với TV trên demo Pepperstone (chưa chạy). (5) Mục 52 lệnh con, 56 ETH 15' chờ quyết. | Để sau, khi người dùng bảo làm robot |
| 73 | Nguyên tắc TV | Người dùng 11/12 13:49: trên đồ thị TV chỉ dùng chỉ số mua, bán, khối lượng và các công cụ phân tích kỹ thuật độc lập để đưa ra khuyến nghị (không dùng vốn, rủi ro %, phí, kỳ vọng lợi nhuận). | Khi làm lượt tới (gộp 68–71): bỏ nhóm 5. Khối lượng (vốn, rủi ro %, lô, đòn bẩy) và dòng Cỡ lệnh; SL = đường Supertrend lúc vào; mức thoát dời theo đường mỗi nến; giữ ★ khối lượng, có thể thêm dấu gợi ý nến đảo chiều + khối lượng (mục 70). Cần chốt: dòng Tổng R / thắng % trên bảng giữ làm kiểm chứng tín hiệu hay bỏ. Ảnh hưởng robot: không. | Đã chốt, chờ "làm" |
| 74 | Nguyên tắc | Người dùng 11/12 13:49: giờ làm secPhan riêng; robot làm dự án khác. | secPhan = chỉ báo TradingView độc lập: số phiên bản, tài liệu, Release riêng (không còn quy tắc bộ TV + MT5 cùng số). Robot MT5 tách sang dự án khác, mang theo mục 72 và phần kiểm thử có phí. Khi làm lượt tới: sửa CLAUDE.md, README, LICH-SU, workflow đồng bộ TV–MT5 cho khớp. Ảnh hưởng robot: robot giữ bản 3.5.0 hiện có tới khi dự án robot bắt đầu. | Đã chốt, chờ "làm" |
| 75 | Nguyên tắc TV | Người dùng 11/12 13:51–13:53: phải xem lại toàn bộ chỉ số đang dùng; ở secPhan BỎ HẾT lợi nhuận. | secPhan không còn bất cứ thứ gì chọn theo hoặc hiển thị lợi nhuận: bỏ thống kê R (Tổng, thắng %, TB, sụt, MUA·BÁN, lệnh ngược quy chiếu ảo R), bỏ lời/lỗ R trên nhãn đóng và dòng Lệnh ('đang +xR'), bỏ nhãn TP theo R (+1R/+2R/+3R), bỏ cỡ lệnh/vốn/rủi ro/đòn bẩy, bỏ 'Tham số theo dòng mã' và chiều lệnh tự động chọn theo lợi nhuận. Thay bằng thông số kỹ thuật chuẩn chung mọi mã (đề xuất: Supertrend 10/3, ATR 14, EMA 50/200, khối lượng / MA20, đỉnh/đáy gần cho mục tiêu, SL tại đường Supertrend) — chờ người dùng xem từng chỉ số và chốt. Bảng hướng dẫn bỏ số liệu kiểm thử lợi nhuận. Phân tích lợi nhuận chuyển sang robPhan. | Đã chốt bỏ lợi nhuận; thông số chờ chốt |
| 76 | Lượt v4.0.0 (gộp 68–75) | Người dùng 11/12 14:08: "Đồng ý đề xuất" (9 điểm rà mục 68–75). | Làm một lượt, ra v4.0.0 (secPhan độc lập, đổi nền). Gồm 69 (tên danh sách "secPhan"), 71 (SL = đường Supertrend lúc vào, mức thoát dời theo đường, bỏ Vốn/Rủi ro %/lô/đòn bẩy/Cỡ lệnh), 73+75 (bỏ mọi thống kê R, "đang +xR", nhãn TP theo R, ô chốt nửa TP2, số liệu kiểm thử trong bảng hướng dẫn và chú thích), 74 (CLAUDE.md, README, LICH-SU riêng; bỏ workflow đồng bộ TV–MT5 và build MT5). Chốt: (1) Supertrend (10, 3) mọi mã mọi khung, bỏ "Tham số theo dòng mã"; (2) Chiều lệnh mặc định "Cả hai" mọi mã; (3) mục tiêu tham khảo = đỉnh/đáy xoay gần nhất 20 nến phía trước, thay TP theo R; (4) Lọc khung trên (mặc định tắt) = Supertrend(10, 3) khung gấp \~4 lần: 1'/5' → 15'/30', 15' → 1 giờ, 45' → 3 giờ, 4 giờ → Ngày; (5) giữ ★ khối lượng > MA20 và ★ gần đỉnh/đáy 50 nến, thêm dấu gợi ý nến đảo chiều + khối lượng (nhấn chìm, búa, sao mai/hôm ở đỉnh/đáy 20 nến, KL > 1,5 lần MA20), chỉ để nhìn; thêm EMA 50/200 làm đường tham khảo xu hướng (người dùng 14:10 "Có"); (6) bỏ dòng "Khuyên dùng khung 45'", khung nào tự ra tín hiệu khung đó; (7) lọc mã hằng ngày (mục 67) chuyển sang robPhan; (8) kiem-thu/, phần lợi nhuận NGHIEN-CUU.md và mt5/ chuyển sang robPhan, secPhan để dòng trỏ; (9) số phiên bản v4.0.0. Ảnh hưởng robot: không (robot ở robPhan giữ bản 3.5.0). | Thay bằng mục 77 (xây mới 1.0.0) |
| 77 | Đặc tả secPhan 1.0.0 (xây mới) | Người dùng 11/12 14:11–14:16: xây mới, là phiên bản đầu tiên của secPhan; phần cũ để tham khảo, sửa hoặc xoá làm lại được; đồng ý đề xuất b, c (14:16 "đồng ý, chưa làm"). | Thay mục 76 (không còn v4.0.0). Kho: dùng kho secPhan hiện tại; bản cũ cất sang nhánh luu-tru-v3; main bắt đầu trống (chỉ báo mới, LOGIC, HUONG-DAN, LICH-SU, README, CLAUDE.md); xoá Release + tag cũ v1.0.0–v3.5.0 (không hoàn tác, xin xác nhận lúc làm); bỏ workflow MT5; kiem-thu/, mt5/, phần lợi nhuận NGHIEN-CUU sang robPhan. Chỉ báo Pine v6, mọi mã mọi khung, không vốn/lợi nhuận/phí. Công cụ: Supertrend(10,3), EMA 50/200 (đường tham khảo), khối lượng/MA20, ATR 14, đỉnh/đáy xoay 20 nến, nến đảo chiều. Tín hiệu: MUA/BÁN khi nến đã đóng làm Supertrend đổi chiều; chiều mặc định Cả hai; ★ khối lượng > MA20, ★ gần đỉnh/đáy 50 nến. Lọc khung trên (mặc định tắt): Supertrend(10,3) khung gấp \~4 lần (1'/5' → 15'/30', 15' → 1 giờ, 45' → 3 giờ, 4 giờ → Ngày). Lệnh trên đồ thị: SL = đường Supertrend lúc vào, mức thoát dời theo đường, thoát khi nến đóng qua; mục tiêu = đỉnh/đáy xoay gần nhất phía trước. Dấu gợi ý nến đảo chiều + khối lượng (nhấn chìm, búa, sao mai/hôm ở đỉnh/đáy 20 nến, KL > 1,5 lần MA20), chỉ để nhìn. Bảng Gọn: Hướng (khung đang xem + khung trên), Lệnh (MUA/BÁN · SL · mục tiêu · mức thoát), giá so EMA 50/200, khối lượng, giờ phiên. Cảnh báo: MUA/BÁN, thoát, nến đảo chiều + khối lượng. Giữ: mũi tên mờ tín hiệu bị lọc (chỉ khi bật lọc), vẽ 20 lệnh đã qua dạng gọn (vùng mờ + nhãn, không số R), một dòng giờ giao dịch. Bỏ: bảng sàng lọc nhiều mã (xem lại ở 1.1), bảng hướng dẫn (chuyển sang HUONG-DAN.md + chú thích ô cài đặt). CP VN dùng chung mặc định, bước giá tự nhận, bỏ trần/sàn, ghi chú "BÁN = bán hàng đang có". Tên danh sách theo dõi TV: "secPhan". | Đã chốt, chờ "làm" |
| 78 | Hướng xây 1.0.0: 2 việc + nghiên cứu | Người dùng 11/12 14:17–14:21: rà soát, nghiên cứu độc lập các chỉ số chuẩn, đánh giá khách quan trên giá và khối lượng, chọn phương án tốt nhất. Tách 2 việc: (1) một khung độc lập theo chỉ số kỹ thuật đưa ra khuyến nghị mua/bán, SL, TP; (2) tuỳ chọn áp xu hướng khung cao hơn. Thêm CCI, RSI, Stochastic; áp dụng bộ nến để xác định xu hướng; khuyến nghị đồng thời chỉ ra các thông tin đó để tham khảo. | Việc 1 (làm trước): chỉ dùng giá + khối lượng khung đang xem. Ứng viên: xu hướng (Supertrend 10/3, EMA cắt nhau, MACD 12/26/9, ADX/DMI 14, SAR, Donchian 20, Ichimoku), dao động (RSI 14, Stochastic 14/3/3, CCI 20: tự ra tín hiệu, xác nhận đà, cảnh báo mua/bán đuổi, phân kỳ), khối lượng (KL/MA20, OBV, VWAP), nến (Heikin Ashi, cấu trúc đỉnh/đáy, mẫu nến đảo chiều/tiếp diễn có khối lượng). Thước đo khách quan không lợi nhuận: độ đúng hướng sau 5/10/20 nến, biên thuận/ngược theo ATR, tỷ lệ nhiễu (tín hiệu ngược trong 5 nến), độ trễ so với đỉnh/đáy, số tín hiệu/100 nến; chia giai đoạn, chỉ chọn cái tốt đều mọi thị trường/khung. Dữ liệu: CP VN 26 mã + VN30F1M (sẵn), BTC/ETH/vàng nếu mở mạng. Kết quả chọn: công cụ xu hướng chính, bộ xác nhận (sao), SL/TP (SL = đường xu hướng lúc vào, TP1/TP2 = đỉnh/đáy xoay phía trước), dấu gợi ý. Hiển thị căn cứ: nhãn MUA/BÁN ngắn trên đồ thị + rê chuột xem bảng căn cứ từng công cụ (đồng thuận/ngược/trung tính, giá trị); bảng Gọn có dòng Căn cứ (vd 7/10 đồng thuận) và các dòng RSI/Stoch/CCI, ADX, KL, nến. Việc 2: ô Xu hướng khung cao hơn (Tắt mặc định / Chỉ hiện / Lọc → mũi tên mờ), khung Tự động gấp \~4 lần hoặc chọn tay, đo bằng chính bộ của việc 1 trên nến khung cao hơn đã đóng. | Đang bàn, chờ "làm" |
| 79 | Nguyên tắc công cụ chuẩn | Người dùng 11/12 14:21: sử dụng các công cụ tốt nhất và chuẩn nhất trong phân tích kỹ thuật chứng khoán. | Chỉ dùng công cụ kinh điển với THAM SỐ CHUẨN của tác giả/giáo trình, không tối ưu tham số theo dữ liệu (tránh khớp quá): EMA 20/50/200 (SMA 50/200 cho giao cắt vàng/tử thần), MACD 12/26/9, RSI 14 (30/70, 50), Stochastic 14/3/3 (20/80), CCI 20 (±100), ADX/DMI 14 (20/25), Bollinger 20/2, ATR 14, Ichimoku 9/26/52, Parabolic SAR 0,02/0,2, Supertrend 10/3, OBV, VWAP, khối lượng/MA20; lý thuyết Dow (đỉnh/đáy, cấu trúc), mẫu nến Nison, hỗ trợ/kháng cự từ đỉnh/đáy xoay, Fibonacci thoái lui 38,2/50/61,8 tham khảo cho TP. Nghiên cứu chỉ chọn CÔNG CỤ và VAI (xu hướng chính / xác nhận / gợi ý), không chỉnh số. | Đang bàn, chờ "làm" |
| 80 | Kiểm tra sau khi xây | Người dùng 11/12 14:24: xây dựng xong nhớ kiểm tra lại rồi chỉnh phù hợp; lưu vào ghi chú để kiểm tra các nội dung đã chốt. | Trước khi báo xong mỗi bản: (1) Biên dịch: chạy trên TradingView không lỗi, không quá giới hạn gói Basic. (2) Đối chiếu: tín hiệu, SL, TP, căn cứ của chỉ báo trùng với bản tính lại bằng Python trên cùng dữ liệu. (3) Xem trực tiếp: vàng, BTC, một CP VN; khung 15', 1 giờ, ngày; cả trên điện thoại; nhãn không chồng/che nến, bảng dễ đọc. (4) Soát từng điểm đã chốt ở mục 77, 78, 79 (đánh dấu đạt/chưa đạt), chưa đạt thì chỉnh. Chỉnh = sửa lỗi, hiển thị, vai trò công cụ; tham số giữ chuẩn (mục 79), cần đổi số thì hỏi trước. Báo kết quả kiểm tra kèm bản build. | Đã chốt, áp dụng mỗi lần build |
| 81 | Nguyên tắc hiển thị | Người dùng 11/12 14:25: hiển thị thông tin gọn, đưa chuột vào sẽ đủ các thông tin. | Trên đồ thị và bảng chỉ hiện chữ ngắn; mọi chi tiết nằm trong chú thích rê chuột (tooltip của nhãn và của từng ô bảng). Nhãn MUA/BÁN: 1–2 dòng (MUA ★★ · giá), rê chuột: giờ, SL, TP1, TP2, mức thoát, bảng căn cứ từng công cụ (giá trị + đồng thuận/ngược/trung tính), mẫu nến, đồng thuận x/y. Nhãn thoát: "Thoát" + giá, rê chuột: giờ, lý do. Bảng Gọn mỗi ô 1 từ hoặc 1 số (vd Hướng ▲ · Căn cứ 7/10 · Đà ▲ · KL 1,8x · Nến ▲), rê chuột mỗi ô ra chi tiết (giá trị từng chỉ báo, ngưỡng, cách đọc). Dấu gợi ý (nến đảo chiều, phân kỳ, mũi tên mờ) chỉ là ký hiệu nhỏ, rê chuột ra tên mẫu và căn cứ. Ô cài đặt có chú thích thay cho bảng hướng dẫn. | Đã chốt, chờ "làm" |
| 82 | Công cụ được dùng nhiều nhất | Người dùng 11/12 14:26: nghiên cứu thêm công cụ nào nhiều người đánh giá và sử dụng để lựa chọn. | Nguồn: Ciana (Bloomberg, dữ liệu người dùng 2005–2010, sách New Frontiers in Technical Analysis, qua bigtrends.com): sau SMA, xếp hạng RSI > MACD > Bollinger > Stochastic > DMI/ADX > Ichimoku > khối lượng theo giờ. TradingView 2021: RSI là chỉ báo có sẵn được dùng nhiều nhất. Danh sách phổ biến trên TradingView (tradenation.com, không nêu cách đo): MA, EMA, Stochastic, RSI, Aroon, Ichimoku, Bollinger, MACD, ATR, Fibonacci; cộng đồng: Squeeze Momentum, WaveTrend, Supertrend. Học thuật (Park & Irwin 2004, 92 nghiên cứu 1988–2004: 58 dương, 24 âm, 10 lẫn; cảnh báo data snooping): được kiểm nhiều nhất là MA cắt nhau, phá kênh, RSI. Đề xuất bộ lõi 1.0.0: EMA 20/50/200, MACD 12/26/9, RSI 14, Stochastic 14/3/3, Bollinger 20/2, ADX/DMI 14, ATR 14, khối lượng/MA20, Supertrend 10/3 (đường SL), Fibonacci + đỉnh/đáy xoay (TP), mẫu nến Nison, cấu trúc Dow. Để sau/tuỳ chọn (ít phổ biến hơn hoặc nặng hiển thị): Ichimoku, CCI, SAR, Donchian, OBV, VWAP, Heikin Ashi, Aroon. | Đề xuất, chờ người dùng chốt |
| 83 | Chốt lời kỹ thuật + margin để xem | Người dùng 11/12 14:32: nghiên cứu cách chốt lời an toàn, hiệu quả; cảnh báo theo từng nến; có mua vào thì cập nhật bán ra theo tỷ lệ phù hợp; thêm tỷ lệ margin theo loại mã (VN 1:1, vàng/crypto 1:100), chỉnh được. 14:33 chọn thẻ: "Kỹ thuật thuần, margin chỉ để xem". | Nghiên cứu so 4 cách thoát: (1) nến đóng qua Supertrend; (2) Chandelier Exit 22/3 ATR; (3) chốt từng phần ⅓ TP1 (đỉnh/đáy xoay hoặc Fibonacci 1,0), ⅓ TP2 (Fibonacci 1,618), phần còn lại dời SL theo đường, chạm TP1 dời SL về giá vào; (4) chốt khi cạn đà (RSI phân kỳ, nến đảo chiều + khối lượng, Bollinger ngoài quay vào). Thước đo chỉ theo giá: % nhịp giữ được, mức trả lại từ đỉnh, số lần bị quét rồi giá chạy tiếp; nhiều mã/khung/giai đoạn. Mỗi nến đóng cập nhật trạng thái lệnh: Giữ / Cân nhắc chốt ⅓ / Dời SL về giá vào / Thoát hết, rê chuột xem lý do. Ô Đòn bẩy tự nhận theo loại mã (CP VN 1:1, vàng/crypto/ngoại tệ 1:100, CP Mỹ 1:5), chỉnh tay được; chỉ hiện ký quỹ % giá trị lệnh và cảnh báo khi SL xa so với mức ký quỹ. Không nhập vốn, không phí, không lãi/lỗ tiền. | Đã chốt hướng, chờ "làm" |
| 84 | Chỉ báo Trade Nation | Người dùng 11/12 15:10–15:11: tradenation.com/articles/tradingview-indicators — nghiên cứu các chỉ báo này để ra hướng xử lý tốt nhất. | Danh sách 14: MA, EMA, Stochastic, RSI, Aroon, Ichimoku, Bollinger, MACD, ATR, Fibonacci (có sẵn); Squeeze Momentum, MACD đa khung, WaveTrend, Supertrend (cộng đồng). Đã có trong bộ lõi (mục 82): MA/EMA, Stochastic, RSI, Bollinger, MACD, ATR, Fibonacci, Supertrend. Bổ sung đề xuất: Squeeze Momentum (Bollinger 20/2 nằm trong Keltner 20/1,5 = nén biến động, nhả nén theo hướng đà → báo sớm nhịp mạnh; vai: xác nhận + dấu gợi ý). Aroon 25 (thời gian từ đỉnh/đáy gần nhất → độ tươi của xu hướng; vai: xác nhận xu hướng). WaveTrend (dao động kiểu CCI làm mượt; trùng vai RSI/Stochastic/CCI → chỉ đưa vào nghiên cứu, không thêm nếu không hơn rõ). MACD đa khung → gộp vào việc 2 (khung cao hơn). Ichimoku để tuỳ chọn. Cả 4 cái mới đưa vào nghiên cứu khách quan mục 78. | Đã ghi, chờ "làm" |
| 85 | Thông số theo dòng mã | Người dùng 11/12 15:14: xây xong thử nghiệm trên dữ liệu, điều chỉnh thông số phù hợp; mặc định theo chuẩn thực tế; áp dụng cho từng dòng mã và thị trường. | Sửa mục 79: mặc định = tham số chuẩn giáo trình. Sau khi xây, kiểm trên dữ liệu từng dòng mã (CP VN, CP Mỹ/chỉ số, vàng/kim loại, crypto, ngoại tệ, phái sinh VN30F) bằng thước đo kỹ thuật (đúng hướng, nhiễu, độ trễ, % nhịp giữ được); chỉ đổi số cho một dòng mã khi tốt hơn rõ và bền qua các giai đoạn. Bộ thông số theo dòng mã tự nhận theo mã đang xem, ô cài đặt cho chỉnh tay, có lựa chọn về chuẩn. | Đã ghi, chờ "làm" |
| 86 | Không bán sớm khi xu hướng khỏe | Người dùng 11/12 15:17: khi cổ phiếu tăng và khối lượng phù hợp, chưa cho lệnh bán kể cả khi vượt TP3. | TP chỉ là mốc tham khảo, không phải lệnh bán. Khi giá còn trên đường dời SL, khối lượng phù hợp (nến tăng KL > MA20, nến giảm KL thấp), đà còn (RSI/ADX chưa yếu) thì trạng thái = "Giữ – xu hướng khỏe" dù đã qua mọi mục tiêu; chỉ thoát theo SL dời (mục 89) hoặc xác nhận đảo chiều (mục 90). | Đã ghi, chờ "làm" |
| 87 | Xác nhận khung trên liên tục | Người dùng 11/12 15:19: khi đang vào trend, so tiếp qua khung giờ cao hơn để xác định, cứ liên tục vậy rồi ra xu hướng, lặp lại tránh chốt non. | Thang khung: 1' → 5' → 15' → 45'/1 giờ → 4 giờ → Ngày → Tuần. Mỗi nến đóng, kiểm hướng lần lượt các khung cao hơn tới khung đầu tiên ngược hướng; số khung cùng hướng = độ bền xu hướng (vd "cùng hướng tới 4 giờ"). Còn khung trên cùng hướng thì ưu tiên giữ, khung nhỏ đảo chiều chỉ là nhịp chỉnh. Hiện trong bảng và căn cứ khi rê chuột. Gộp với việc 2 (mục 78). | Đã ghi, chờ "làm" |
| 88 | Mục tiêu kỳ vọng động | Người dùng 11/12 15:23: TP1/2/3 tự căn chỉnh; chưa hiểu sao TP chia nhiều ngưỡng; đủ bộ chỉ số thì đưa ra ngưỡng kỳ vọng; liên tục kiểm tra khung dưới và khung trên để rõ xu hướng và ra khuyến nghị. | Nhiều TP là cách cũ để chốt từng phần ở các mốc cố định theo R, không bắt buộc. Đề xuất thay bằng MỘT "mục tiêu kỳ vọng" tính lại mỗi nến từ bộ chỉ số: kháng cự/hỗ trợ gần nhất (đỉnh/đáy xoay khung đang xem + khung trên), Fibonacci mở rộng 1,272/1,618 của nhịp, dải Bollinger khung trên, biên ATR; lấy vùng gần nhất có ≥2 công cụ trùng (hợp lưu). Giá vượt thì tự dời lên mục tiêu kế tiếp. Rê chuột xem các mức thành phần. | Đề xuất, chờ chốt |
| 89 | SL dời theo lời | Người dùng 11/12 15:32: khi giá lời, nghiên cứu điều chỉnh SL phù hợp, không tính như trước theo giá mua, TP1, TP2… Đó mới là chuyên nghiệp, sẽ tối đa hoá lợi nhuận. | SL dời theo cấu trúc và biến động, không theo giá vào/TP. Ứng viên đem so (khách quan, theo giá): đường Supertrend, Chandelier 22/3 ATR, đáy xoay gần nhất (MUA)/đỉnh xoay (BÁN), Parabolic SAR, EMA20. Siết dần khi xu hướng già (ADX giảm, giá xa EMA), nới khi khung trên còn cùng hướng (mục 87). Chỉ dời theo hướng có lợi, không lùi. | Đã ghi, chờ "làm" |
| 90 | Chốt theo khung dưới + chờ 1 nến | Người dùng 11/12 15:39: khi lợi nhuận đang tăng, cho lệnh chốt theo khung dưới, qua 1 nến nữa xác nhận. Quan sát EURUSD 1': nến cho điểm chốt, chưa chốt, đợi nến 2 xem có chốt sớm quá không. RẤT QUAN TRỌNG. | Khi khung dưới (vd 1'/5' cho lệnh 15'/45') ra tín hiệu đảo chiều: trạng thái "Cảnh báo chốt" (chưa chốt). Nến kế tiếp của khung dưới đóng xác nhận (tiếp tục ngược, phá đáy/đỉnh nến cảnh báo) → "Chốt"; không xác nhận (quay lại hướng cũ) → huỷ cảnh báo, "Giữ". Nghiên cứu so: chốt ngay / chờ 1 nến / chờ 2 nến, đo % nhịp giữ được và số lần chốt non. | Đã ghi, ưu tiên cao, chờ "làm" |
| 91 | Kiểm chứng EURUSD 1'/5' | Người dùng 11/12 15:42: ghi chú và kiểm chứng lại, EURUSD khung 1' 5' đã báo chuẩn. | Cần dữ liệu EURUSD 1' (vd Binance EURUSDT hoặc Dukascopy); môi trường project hiện chặn các nguồn này. Khi có "làm" và mở mạng: chấm tín hiệu + cách chốt mục 90 trên EURUSD 1'/5', so với vàng, BTC, CP VN. | Chờ dữ liệu + "làm" |
| 92 | Thông tin lệnh đã qua | Người dùng 11/12 15:44: bổ sung thông tin các lệnh đã qua: tỷ lệ lợi nhuận hoặc chênh bước giá. | Rê chuột nhãn lệnh đã qua: giá vào, giá ra, giờ, chênh giá = % thay đổi giá và số bước giá (tick) từ vào tới ra, % nhịp tối đa đạt được trong lệnh, lý do thoát. Không tính tiền, phí, vốn. | Đã ghi, chờ "làm" |
| 93 | Lọc theo khung: chọn từng khung | Người dùng 11/12 16:11: trong mục lọc theo khung, khi bật lên có ô tích từng khung để lựa chọn, tích sẵn khung 45' (có thể tự bỏ bằng tay). | Ô "Lọc khung trên" bật thì hiện các ô tích: 5', 15', 45', 1 giờ, 4 giờ, Ngày, Tuần; mặc định tích 45'. Chỉ dùng các khung được tích và lớn hơn khung đang xem; tín hiệu cần tất cả khung được tích cùng hướng (ngược thì mũi tên mờ). Thay quy tắc "tự động gấp \~4 lần" ở mục 77/78. | Đã ghi, chờ "làm" |
| 94 | Vùng mục tiêu chia 5 phần | Người dùng 11/12 16:51: mục tiêu kỳ vọng, ở đó ta chia thành 5 phần với màu mờ nhạt dần, có vạch mờ giữa các phần, mục đích để mình nhìn tỉ lệ thành công. | Chốt mục 88 (một mục tiêu kỳ vọng thay TP1/2/3). Vùng từ giá vào tới mục tiêu kỳ vọng chia 5 phần bằng nhau (20/40/60/80/100%), màu đậm gần giá vào nhạt dần về mục tiêu, vạch chấm mờ ở ranh giới mỗi phần. Mục tiêu dời (giá vượt) thì 5 phần vẽ lại theo mục tiêu mới. Rê chuột vùng: giá mỗi vạch, giá hiện tại đã đi được bao nhiêu % quãng đường. Lệnh đã qua: vùng mờ giữ nguyên, ghi phần cao nhất giá đạt được (vd đạt 3/5 = 60%) để nhìn tỉ lệ thành công. Bảng Gọn: dòng Mục tiêu ghi giá + % đã đạt. Hiểu "tỉ lệ thành công" = % quãng đường tới mục tiêu giá đã đạt (không phải tiền). | Đã ghi, chờ "làm" |
| 95 | Trả lời 91, 90, dữ liệu | Người dùng 11/12 16:52–17:01: chỉ lấy và lưu dữ liệu Việt Nam. EURUSD 1'/5' là quan sát trên bản cũ 3.5.0, lưu lại để so sánh bản mới. Khung dưới để chốt: nên chạy thử (như ví dụ EURUSD đã nói). Môi trường mạng: đã chọn. | Dữ liệu nghiên cứu: chỉ VN (26 CP nến 1' + VN30F1M; có thể thêm nến ngày VN nhiều năm). Mục 91 đổi thành mốc so sánh: bản 3.5.0 báo đúng điểm chốt trên EURUSD 1'/5' (quan sát của người dùng); khi xây xong, mở EURUSD 1'/5' trên TradingView, so bản mới với 3.5.0 cùng đoạn nến (điểm vào, điểm chốt, có chốt non không). Mục 90: khung dưới không đặt cứng; chạy thử trên dữ liệu VN các cặp (45'→5'/15', 15'→1'/5', 1 giờ→5'/15', Ngày→15'/1 giờ) × (chốt ngay / chờ 1 nến / chờ 2 nến), chọn cặp giữ được nhiều nhịp nhất mà ít chốt non nhất; có ô đổi tay. | Đã ghi, chờ "làm" |
| 96 | Chốt 4 điểm + T0/T1/T2 | Người dùng 11/12 17:11: khung dưới — thấy 1' xác nhận đảo xu hướng sớm, an toàn hơn đợi khung lớn xác nhận. Đồng ý bộ lõi mục 82 (+ Squeeze Momentum, Aroon nghiên cứu). T+2: nến nào thì mũi tên T0, T1, T2 tương ứng. Đồng ý tải nến ngày VN nhiều năm. Đồng ý báo cáo nghiên cứu bằng Claude Doc. | Mục 90: 1' là ứng viên chính cho xác nhận chốt sớm (ưu tiên thử 1' cho mọi khung lệnh), vẫn so với 5'/15'. Mục 82 đã chốt. T+2 cho CP VN (không áp cho phái sinh VN30F): mũi tên nhỏ dưới nến, tính theo ngày giao dịch (bỏ ngày nghỉ): T0 = nến vào lệnh; T1 = nến đầu tiên của ngày giao dịch kế tiếp; T2 = nến đầu tiên phiên chiều (13:00) của ngày giao dịch thứ hai = sớm nhất bán được (cổ phiếu về và bán được từ chiều T+2). Biểu đồ ngày: mũi tên dưới nến ngày T0, T1, T2. Tín hiệu thoát trước T2: "Thoát – chưa bán được (T+2)", giữ cảnh báo tới nến T2. Kiểm lại quy định thanh toán khi làm (có thể đổi, vd T+0). | Đã chốt, chờ "làm" |
| 101 | Build secPhan 1.0.0 | Người dùng 11/12 17:48 (trả lời từng ý so với 3.5.0): thoát khung dưới "chạm 1 lần, nến thứ 2 mới ra tín hiệu vì sợ ảo"; T0/T1/T2 "bổ sung cả hai chiều"; hệ số Supertrend theo loại mã "có thử và phân tích so sánh"; "Nghiên cứu và triển khai build luôn". | ĐÃ LÀM. Hệ số (nghien-cuu/he_so.py, chỉ dữ liệu VN): nến ngày 3/3,5/4 lời mỗi lệnh tăng nhưng ít lệnh hơn, tổng không hơn; 45' 3 và 3,5 gần nhau nhưng 3,5 không bền qua 3 giai đoạn; 1 giờ 3 tốt nhất; 15' mọi hệ số đều âm → giữ 3 cho mọi mã (chưa so được vàng/crypto vì chỉ lưu dữ liệu VN). "Chạm 1 lần, nến thứ 2" đúng là quy tắc chờ 1 nến đã thử (luôn tốt hơn thoát ngay). Viết tradingview/secPhan.pine v1.0.0 theo LOGIC.md mới; biên dịch trên TradingView "Compiled", Add to chart không lỗi, xem trên FPT 1D và XAUUSD 45'. CHƯA lưu được: gói Basic chỉ lưu 1 script và đang là "bitPhan Phân tích v0.3.0" (không ghi đè). Chưa so số Python–TradingView (mục 80). Bản 3.5.0 lưu ở tradingview/luu-tru/, docs/luu-tru/, nhánh luu-tru-v3; workflow build MT5 chuyển chạy tay để không đè Release v1.0.0 cũ; Release mới dùng tag secPhan-1.0.0 (chưa tạo được vì GitHub Actions bị chặn do lỗi thanh toán/giới hạn chi tiêu). | Đã làm, chờ người dùng xem |
| 41 | Robot | Người dùng 10/12 14:28: robot mặc định nên là lướt trong phiên 45'. Hiện mặc định "Tự động theo khung biểu đồ": biểu đồ MT5 để H1 thì robot lướt 1 giờ, M15/M30 lướt 15'/30', D1 chuyển nến ngày. (Ghi chung: v3.2.0 đã làm các mục 10, 26–31, 33, 39, 40; bỏ ô giờ vào lệnh, thêm dòng Giờ giao dịch) | Robot (có thể cả TradingView): mặc định Chế độ = Lướt trong phiên, Khung lướt = 45 phút, khung biểu đồ nào cũng được; vẫn chọn tay được nến ngày cho CP Mỹ/chỉ số. Ra v3.2.1 | Đã ghi, làm cùng đợt sau |
| 40 | Robot | Người dùng 10/12 13:51 (thread hướng dẫn cài đặt): robot gửi tin "vẫn đang chạy" lên điện thoại mỗi giờ, để biết máy Windows và MT5 còn bật | Mỗi giờ tròn, một biểu đồ (chung cho cả tài khoản, không gửi trùng) gửi một dòng: "secPhan ✓ 14:00 · vốn 1.020$ · 2 lệnh mở (BTC MUA +0,8R, vàng BÁN −0,2R)". Ô bật/tắt, chọn chu kỳ (mặc định 60 phút). Không thấy tin quá 1 giờ nghĩa là máy hoặc MT5 đã tắt/mất mạng | Đã ghi, làm cùng đợt |
| 39 | Hiển thị · Thông báo | Người dùng 10/12 13:49: tiếc các điểm bị bỏ vì ngược quy chiếu; muốn có mũi tên và thông báo kịp thời để tự vào tay bằng tài khoản khác | TradingView: tín hiệu bị bỏ (ngược quy chiếu) vẽ mũi tên rỗng màu tím nhạt △ MUA / ▽ BÁN kèm nhãn nhỏ "ngược QC" ghi giá vào, SL; theo dõi như một lệnh ảo tới khi Supertrend đổi chiều hoặc chạm SL, nhãn đóng mờ ghi R; gửi thông báo riêng "secPhan \[ngược QC, vào tay\]: MUA/BÁN mã giá · SL" (đặt cảnh báo Any alert() function call). Bảng Đầy đủ thêm dòng thống kê lệnh ngược QC (số lệnh, tổng R) để tự theo dõi. Tùy chọn bật/tắt, mặc định bật. Robot: chỉ gửi thông báo tín hiệu ngược QC lên điện thoại, không đặt lệnh. Lưu ý kiểm thử s55: lệnh ngược QC 2020–26 BTC −119R, vàng −60R (ETH đã vào hết theo v3.2) | Đã ghi, làm cùng đợt |
| 38 | Kiểm thử | Người dùng 10/12 13:48: lệnh có thể vào liên tục cho đủ số vốn hiện có (nhồi lệnh) | s61 (rổ v3.2, nhồi thêm 1 đơn vị mỗi khi giá đi thêm 1R, dời SL chung): cộng R lệnh đã đóng thì đẹp (1 lệnh +464R sụt 76R; nhồi 1 lần +867R sụt 102R; nhồi 2 lần +1.170R). Nhưng s61b tính tài khoản thật theo ngày (lãi kép, lời lỗ đang mở, ký quỹ crypto 1:10): 1 lệnh 1%/lệnh +84%/năm sụt 41% năm tệ +31%; nhồi 1 lần +108%/năm sụt 70% năm tệ −38%; nhồi 2 lần +114% sụt 82% năm tệ −61%; ở 2%/lệnh nhồi gần cháy (sụt 95–100%). Lý do: lệnh nhồi trả lại phần lời đang mở rất lớn và thiếu ký quỹ phải bỏ lệnh. Dùng hết vốn ký quỹ (s45, s51) cũng cháy. Không đề xuất nhồi lệnh | Đã kiểm, không đề xuất |
| 37 | Kiểm thử | Người dùng 10/12 13:44: nghiên cứu sự an toàn khi chốt lời từng phần theo TP, so sánh | s60 (rổ v3.2 BTC + ETH + vàng 45', 2020–11/2026, cộng R sau phí, TB 3 mốc nến): giữ cả lệnh +464R sụt 76R năm tệ +2R; SL về giá vào ở TP1 +427R sụt 68R năm tệ −5R; 1/2 ở TP1 +107–118R sụt 78–81R năm tệ −37R; 1/2 ở TP2 +170R; 1/2 ở TP3 +221R; 1/3 TP1 + 1/3 TP2 +42R sụt 88R; chia 3 phần −68R sụt 125R; chốt hết TP2 −32R; chốt hết TP3 +60R sụt 125R. Chốt từng phần tăng tỷ lệ thắng (32% → 48%) và rút ngắn chuỗi thua (24 → 13) nhưng KHÔNG giảm sụt vốn, năm tệ nhất âm sâu hơn, tổng lời giảm mạnh. Giữ cả lệnh (TP chỉ tham khảo) | Đã kiểm, không đề xuất |
| 36 | Kiểm thử | Người dùng 10/12 13:41: so các bản đã làm để chọn chắc chắn tốt nhất | s59 (BTC+ETH+vàng 2020–11/2026, cộng R sau phí, trung bình các mốc nến lệch, trong ngoặc là mốc xấu nhất): v2.0 1h EMA50 +239R (+176R); v2.4 1h (vàng EMA100, crypto hs2) +314R (+270R), sụt nhỏ nhất; v2.4 crypto 4h +260R (+230R); 1h + QC 4h +290R (+208R); v3.1 45' QC +418R (+336R); v3.2 đề xuất (ETH bỏ QC) +464R (+373R) nhưng sụt lớn hơn (BTC 42R, ETH 67R, vàng 20R so với v2.4 1h 27/18/28R). v1.x đã loại từ trước (15' −0,05R/lệnh sau phí). Kết luận theo quy tắc lợi nhuận cao nhất: v3.2 tốt nhất, kể cả ở mốc nến xấu nhất | Chờ thống nhất |
| 35 | Nguồn dữ liệu | BTC 45' trên TradingView: Pepperstone 169 lệnh +6,2R (sau phí −3,9R), Bitstamp 206 lệnh +58,6R (sau phí +43,1R), cùng giai đoạn 01/2026–12/2026. Giá hai nguồn gần như trùng (lệch trung vị 0,015%), nhưng mốc nến 45' của Pepperstone bị dịch 8 lần trong năm (chỉ 7.598/10.968 nến trùng giờ) | s58 (2020–11/2026, cộng R sau phí, lệch mốc nến 45' 0 / 15 / 30 phút): BTC +251R / +111R / +147R (2026: +40 / −9 / +7R) → kết quả BTC phụ thuộc nhiều vào mốc nến, lợi thế thật ước khoảng +110–150R; ETH +159 / +147 / +131R và vàng +109 / +102 / +94R ổn định. Hệ quả: (a) chênh lệch Pepperstone là do mốc nến, không phải lỗi; (b) kỳ vọng BTC nên giảm khoảng một nửa; (c) phân bổ 50/30/20 dựa trên BTC +251R cần xem lại (ETH có thể ngang hoặc hơn BTC); (d) cần nghiên cứu cách làm BTC ít nhạy mốc nến hơn (vd khung 1 giờ, hoặc gộp tín hiệu nhiều mốc) | Đang kiểm |
| 34 | Nguồn dữ liệu | Người dùng 10/12 13:29: danh sách theo dõi chỉ tập trung các mã đang nói tới; lấy dữ liệu sàn nào? | Dùng nguồn PEPPERSTONE (sàn robot sẽ đặt lệnh) để tín hiệu TradingView trùng robot: PEPPERSTONE:BTCUSD, PEPPERSTONE:ETHUSD, PEPPERSTONE:XAUUSD (đã kiểm có sẵn trên TradingView, không cần nối tài khoản). Danh sách theo dõi (gói Basic chỉ 1 danh sách) đổi tên "secPhan" chỉ 3 mã này, bỏ OANDA/Bitstamp và các CP Mỹ/VN; biểu đồ để khung 45'. Chờ chốt có giữ CP VN/Mỹ không | Chờ thống nhất |
| 33 | Lọc | Người dùng 10/12 13:27: thống nhất lọc hay bỏ theo phương án lợi nhuận cao nhất (cộng R từng lệnh). Áp cho mục 32 và s55 | Theo quy tắc đó: BTC và vàng 45' GIỮ lọc quy chiếu (lệnh bị bỏ −119R / −60R); ETH 45' BỎ lọc quy chiếu, vào mọi tín hiệu 45' (s56: +208R sụt 58R, lãi kép 25%/năm sụt 43% so với lọc +159R, 20%/32%; rổ +569R, 86%/năm sụt 40% so với +519R, 77%/36%); CP Mỹ + chỉ số: Tự động = CHỈ MUA, không lọc tuần/tháng (+437R); CP VN: hai chiều, không lọc tuần/tháng (+2.200R, cao nhất theo R); không thêm lọc tuần/tháng cho mã nào. TradingView nhận ETH theo tên mã (ETHUSD, ETHUSDT…), ô "Lọc quy chiếu" vẫn chỉnh tay được. Robot làm giống | Đã thống nhất, làm cùng đợt |
| 32 | Kiểm thử | Người dùng 10/12 13:22: CP VN và CP Mỹ có xem quy chiếu tuần, tháng không? Nghiên cứu thêm | s54 (nến ngày 2012–11/2026, 1%/lệnh, tối đa 12 mã, Supertrend ngày, SL 2 ATR). CP VN 29 mã: không lọc chỉ MUA +2.077R, 27,3%/năm sụt 32%; không lọc hai chiều +2.200R, 19,6%/năm sụt 26%; lọc tuần ST, tháng ST, tuần+tháng, tuần EMA20, tháng EMA10 đều giảm lời (14–23%/năm), sụt không thấp hơn rõ. CP Mỹ 17 mã: hai chiều không lọc LỖ −110R (−10%/năm, sụt 84%) — đây là mặc định hiện tại của v3.1; chỉ MUA không lọc +437R, 24%/năm sụt 41% (tốt nhất); chỉ MUA lọc tháng ST +19,5% sụt 41%; hai chiều lọc tháng ST +268R, 15%/năm. Đề xuất: không thêm lọc tuần/tháng; CP Mỹ + chỉ số Tự động = CHỈ MUA (BÁN = thoát lệnh mua); CP VN giữ hai chiều như đã chốt (chỉ MUA lời hơn). Lưu ý: dữ liệu VN chỉ có giá đóng cửa; 17 mã Mỹ là mã lớn đã tăng mạnh nên lệnh BÁN bất lợi | Chờ thống nhất |
| 31 | Vốn | Người dùng 10/12 13:20 đồng ý sau khi so tổng rủi ro 1–5% (s53): giữ 3% (mục 28) và báo theo hai mốc (bổ sung mục 29) | s53 (rổ BTC/ETH/vàng chia động 50/30/20, lãi kép, không giới hạn lỗ ngày, 2020–11/2026): 1% +39%/năm sụt 20%; 1,5% +59% / 29%; 2% +78% / 37%; 3% +111% / 52% (năm tệ nhất +30%); 4% +131% / 65%; 5% +137% / 75%. Robot báo khi vốn dưới 50% vốn gốc HOẶC tụt 50% từ đỉnh cao nhất (cả hai ngưỡng chỉnh được), vẫn chạy tiếp. Khung chính: 45', quy chiếu BTC/ETH 4 giờ, vàng 3 giờ | Đã thống nhất, làm cùng đợt |
| 30 | Hiển thị | Người dùng 10/12 13:16: trên điện thoại, bảng thông tin chỉ cần ngắn gọn, đủ nhìn | Thêm ô "Kiểu bảng": Gọn / Đầy đủ, MẶC ĐỊNH GỌN (người dùng đồng ý 13:17; trên điện thoại vẫn đổi được trong cài đặt chỉ báo như trước). Bảng gọn 4 dòng: tiêu đề (mã · khung lướt), Hướng (quy chiếu ▲/▼ + khung lướt ▲/▼), Lệnh (MUA/BÁN giá vào · SL · TP1, hoặc "Chờ"), Tổng (R sau phí · thắng %). Bỏ hướng dẫn, ngày tham khảo, vol, tham số ở chế độ gọn. Thông báo robot (mục 29) cũng một dòng ngắn | Đã thống nhất, làm cùng đợt |
| 29 | Vốn | Người dùng 10/12 13:12–13:13: lướt trong phiên thì tính lỗ theo ngày cũng không khác; KHÔNG giới hạn lỗ ngày, lỗ 50% tổng vốn thì báo | Bỏ giới hạn lỗ ngày ở TradingView và robot. Robot: khi vốn hiện có (equity) thấp hơn 50% vốn gốc thì gửi thông báo lên điện thoại (MT5 push) và ghi nhật ký, vẫn chạy tiếp; ô ngưỡng chỉnh được (mặc định 50%), mỗi lần vượt ngưỡng báo một lần. TradingView không biết số dư thật nên không báo được (chỉ hiện sụt R trong bảng). Kiểm thử s50 (tổng 3%): sụt sâu nhất 52%, tức trong 2020–26 ngưỡng này bị chạm khoảng một lần | Đã ghi, làm cùng đợt |
| 28 | Vốn | Người dùng 10/12 13:11: rủi ro sửa thành 3% (sau khi so 1% / 3% / 7%: 7% cháy tài khoản, BTC 3% lãi kép 45.897$ sụt 67%) | TradingView: ô "Rủi ro mỗi lệnh" mặc định 1% → 3%, sửa chú thích (bỏ "không nên quá 1,5%", ghi rõ sụt tới 50–70%). Robot: tổng ngân sách rủi ro 3% chia động 50/30/20 cho các mã đang có lệnh (1 mã = 3%; đủ 3 mã: BTC 1,5%, ETH 0,9%, vàng 0,6%), s50 +111%/năm sụt 52%. Cần chốt thêm: lỗ ngày 3% sẽ dừng robot chỉ sau 1 lệnh SL, đề xuất nâng lên 6–9% | Đã ghi, làm cùng đợt |
| 27 | Robot | Robot MT5 v3 theo logic TradingView v3.1 cho rổ BTC / ETH / vàng (người dùng 10/12: các trao đổi vốn là để làm robot) | Nháp: mỗi mã một biểu đồ, lướt 45' (MT5 không có sẵn 45': robot tự ghép 3 nến 15'), quy chiếu BTC/ETH 4 giờ, vàng 3 giờ; vào mọi tín hiệu, không giới hạn số lệnh/ngày, mỗi mã 1 lệnh, đảo chiều vào ngay; rủi ro mỗi lệnh theo mã BTC 1,5% / ETH 0,9% / vàng 0,6% vốn hiện có; SL bảo hiểm đặt sẵn trên sàn, thoát khi Supertrend 45' đổi chiều; cho dùng tới hết ký quỹ; lỗ ngày 3% (0 = tắt); lô nhỏ nhất vượt mức thì bỏ hoặc vào lô nhỏ nhất (chọn được). Sau khi viết: so tín hiệu robot với TradingView trên dữ liệu Pepperstone. Ý người dùng (10/12): phân bổ ĐỘNG — tổng ngân sách rủi ro luôn chia hết cho các mã ĐANG CÓ LỆNH theo 50/30/20 (1 mã mở = 100%, 2 mã chia lại theo tỉ lệ, 3 mã đúng 50/30/20); robot chỉnh khối lượng lệnh đang chạy khi số lệnh mở đổi. s50 (tổng 3%): cố định +80%/năm sụt 45%, động +111%/năm sụt 52% (chưa tính phí chỉnh khối lượng); tổng 2%: +56% / +78% | Chờ thống nhất |
| 26 | Vốn | Người dùng chốt phân bổ rổ lướt 45': 50% BTC, 30% ETH, 20% vàng (thống kê cộng từng lệnh, không lãi kép) | Rủi ro mỗi lệnh (bình quân 1%): BTC 1,5%, ETH 0,9%, vàng 0,6%. s49 (2020–11/2026, vốn 1.000$): +5.796$ (chia đều +5.195$), sụt lớn nhất 555$, năm tệ nhất +415$. Chỉ áp dụng cho robot MT5 (người dùng 10/12); TradingView giữ nguyên, chỉ cần tín hiệu vào/thoát trùng robot | Đã thống nhất 10/12, làm cùng đợt |
| 25 | Rổ mã | Tìm thêm mã trong rổ lướt 45' để tối đa lợi nhuận; muốn có cả lệnh ngắn, ăn non | s40 (1%/lệnh 2020–26, tối đa 12 lệnh mở): ETH riêng (QC 4 giờ, hệ số 2, SL 2 ATR như BTC) +20%/năm sụt 32%; vàng + BTC +54% sụt 30%; vàng + BTC + ETH +77%/năm sụt 36%, không năm nào âm. Chốt non (hết ở TP1, s34) − 9%/năm nên không dùng. s41 (Binance 15', tham số như BTC): từng mã ETH +20%, ADA +15%, SOL +14%, AVAX +12%, LINK +6%, XRP +1%, BNB −0,4%, DOGE −3%/năm. Rổ: vàng+BTC+ETH +77% sụt 36%; +ADA +97% sụt 45%; +SOL+ADA +114% sụt 50%; vàng + 9 crypto +63% sụt 90% (crypto cùng chiều nên thua dồn). Chỉ số Mỹ, ngoại tệ: Dukascopy chặn tải (quá nhiều yêu cầu), chưa kiểm. s42 (tối đa 5 lệnh cùng lúc): vàng+BTC+ETH+SOL+ADA rủi ro 1% +124%/năm sụt 48%; 1,5% +168% sụt 63%; 2% +145% sụt 76%. Vàng+BTC+ETH 1% +79% sụt 36%. Thêm AVAX hoặc bỏ vàng đều kém hơn. s43: vàng 1,5% + 4 crypto 1% → +138%/năm sụt 47%. s45 dùng hết ký quỹ (đòn bẩy Pepperstone vàng 1:200, crypto 1:10): rủi ro 1% +123%/năm sụt 48%; 1,5% +169% sụt 63%; 2% +179% sụt 74%; 3% sụt 93%; từ 5% mất gần hết vốn, 7,5% trở lên cháy. s46 (hết ký quỹ + chia rủi ro theo mã): vàng 3%, BTC/ETH/SOL/ADA 1% → +178%/năm sụt 52%; vàng 3%, BTC 1,5%, ETH/SOL/ADA 1,1% → +204% sụt 58%; mạnh hơn nữa +230–280% nhưng sụt 70–85%. Vốn 1.000$ chưa đủ lô vàng nhỏ nhất (0,01 lot ≈ 8% vốn) | Đang kiểm |
| 24 | Kiểm thử | Chấp nhận lỗ (SL rộng, thoát chậm) để giữ được nhịp lớn, so với hiện tại | s39 (vàng + BTC 45', 1%/lệnh 2020–26): hiện tại +54%/năm sụt 30%; SL gấp 1,5 +32%; SL gấp 2 +25%; thoát Supertrend hệ số +1 +37% sụt 38%; hệ số +2 +40% sụt 38%; thoát khi 45' và QC cùng ngược +42% sụt 46%; chỉ thoát khi QC đổi chiều +43% sụt 46%. Giữ lâu thì mỗi lệnh lời hơn (tới +0,36R) nhưng ít lệnh, sụt sâu hơn và tổng lời thấp hơn. Giữ nguyên | Đã kiểm, không đề xuất |
| 23 | Hiển thị | Khung vol riêng bên dưới (v3.1.0) không gộp được vào khung nến; người dùng: bỏ vol | Bỏ khung phụ vol + MA vol, trả chỉ báo về vẽ thẳng trên biểu đồ giá (overlay). Giữ dòng Vol trong bảng, chữ "Vol x lần MA20" trên nhãn và tùy chọn lọc vol (mặc định tắt) vì không chiếm chỗ. Muốn xem cột vol thì thêm Volume có sẵn của TradingView | Đã làm v3.1.1 |
| 22 | Kiểm thử | BTC 45' tuần 04–09/12 toàn SL: quy chiếu 4 giờ chậm nên BÁN giữa nhịp hồi, bỏ lỡ nhịp tăng | s36: vào muộn khi quy chiếu đổi chiều mà 45' đã cùng chiều: +50%/năm (hiện tại +54%); bỏ quy chiếu +13%, sụt 49%. s37 (1%/lệnh 2020–26): BTC quy chiếu 90' +7%, 2 giờ +13%, 3 giờ +25%, 4 giờ +33% (hiện tại), 6 giờ +18%; vàng 90' +8%, 2 giờ +5%, 3 giờ +16% (hiện tại), 4 giờ +13%. Quy chiếu nhanh hơn kém hơn; giữ nguyên | Đã kiểm, không đề xuất |
| 21 | Khung | BTCUSD: nến ngày báo đúng, biểu đồ 45' không có báo. Nguyên nhân: ô "Khung lướt" đang chọn 15' nên biểu đồ 45' (lớn hơn khung lướt) không vẽ lệnh, chỉ ghi "Mở khung 15' hoặc nhỏ hơn" | Thêm lựa chọn khung lướt "Theo biểu đồ" làm mặc định: biểu đồ đang ở 15'/30'/45'/1 giờ thì lướt đúng khung đó; khung khác thì dùng 45'. Như vậy đổi khung trên biểu đồ là tín hiệu đổi theo, không phải vào cài đặt. Sửa luôn dòng "Khuyên dùng": hiện đang ghi "Xem khung 45' ✓" trong khi lướt 15' và không có lệnh, tức là sai; dòng này phải so với khung lướt thực tế, lệch thì tô cam và ghi rõ cần đổi gì (vd "Khung lướt đang 15', nên chọn 45'") | Đã làm v3.1.0 |
| 20 | Hiển thị | Phần khuyến nghị (lệnh đang chạy) cần có mũi tên chỉ vào các mức giá như bản trước, và cách nến cuối 18 nến như bản trước | Cột nhãn khuyến nghị đặt lệch phải 18 nến so với nến hiện tại; mỗi mức (giá vào, SL, TP1–3) có nhãn kèm mũi tên ngang chỉ đúng mức giá, như các bản v2.x / v1.0.0 | Đã làm v3.1.0 |
| 19 | Chiều lệnh | Cổ phiếu VN nến ngày đang ghi "Chỉ MUA"; người dùng muốn mặc định cả MUA và BÁN | Chiều lệnh Tự động = hai chiều cho mọi dòng mã, kể cả CP VN nến ngày; mọi dòng mã chỉ ghi MUA / BÁN, bỏ chữ "(hàng có sẵn)" ở nhãn, bảng, bảng hướng dẫn; mặc định luôn hiện đủ thông số (giá vào, SL, TP1–3) cho cả tín hiệu MUA và BÁN; sửa cả bảng hướng dẫn, LOGIC.md. Tham khảo kiểm thử s29 (2012–26, 1%/lệnh): chỉ MUA +26,7%/năm, hai chiều +19%/năm, năm tệ nhất −21% | Đã làm v3.1.0 |
| 18 | Hiển thị | Bảng hướng dẫn mặc định đặt Dưới phải, cỡ chữ giống bảng thông tin (hiện nhỏ hơn một cấp) | Bảng thông tin cũng ở Dưới phải: hai bảng cùng góc sẽ đè nhau, nên khi bật hướng dẫn thì nối các dòng hướng dẫn ngay dưới bảng thông tin (một khối chung), vẫn chọn được vị trí khác | Đã làm v3.1.0 |
| 17 | Hiển thị · Kiểm thử | Bổ sung vol (khối lượng) và chỉ số MA vol | Hiển thị: bảng thêm dòng "Vol" = khối lượng nến khung lướt gần nhất so với MA20 vol (vd 1,4 lần, cao/thấp), nhãn MUA/BÁN ghi vol so với MA. Vẽ cột vol + đường MA vol: secPhan thêm một khung phụ riêng phía dưới biểu đồ (Pine v6 vẫn vẽ nhãn, Supertrend, bảng lên biểu đồ giá), không tốn thêm suất chỉ báo của gói Basic; tô màu cột vol theo nến tăng/giảm, đường MA20 vol, đánh dấu cột vol của nến tín hiệu. Lọc vol (s35, 45', vàng + BTC 2020–26, 1%/lệnh): không lọc +54%/năm sụt 30%; vol > MA20 +45% sụt 28%; vol > 1,5 MA20 +22%; vol < MA20 chỉ +6%. Lọc vol làm lệnh tốt hơn chút nhưng tổng lời giảm, nên chỉ để tùy chọn, mặc định tắt ("Chỉ vào lệnh MẠNH ★★" đã có ★ vol) | Đã làm v3.1.0 |
| 16 | Hiển thị | Nhãn chỉ báo (MUA/BÁN, đóng lệnh, TP đã chạm) đang che nến và chồng lên nhau, nhất là khi đảo chiều cùng nến | Nhãn vào lệnh đặt dưới SL (MUA) / trên SL (BÁN); nhãn đóng lệnh đặt ngoài đỉnh/đáy cao nhất của cả lệnh; bỏ nhãn TP chạm từng nến (đã có ở cột khuyến nghị bên phải và nhãn đóng); khi đảo chiều cùng nến thì đưa nhãn đóng sang phía bên kia nến | Đã làm v3.1.0 |
| 15 | Tham số | Chế độ khung lướt 15' của v3.0.0 đang dùng tham số của 45' (vàng hệ số 3, SL 3; BTC hệ số 2, SL 2; lọc 1 giờ + 4 giờ): kiểm thử lỗ (vàng + BTC −24%/năm). Trên biểu đồ vàng 15' cũng thấy −13R | Đổi tham số riêng cho 15' theo kiểm thử s24–s25 (hệ số 4, SL 2, quy chiếu vàng 90', BTC 1 giờ: +24%/năm, sụt 73%), hoặc bỏ hẳn lựa chọn 15' | Đã làm v3.1.0 |
| 14 | Kiểm thử | Chia TP để chốt an toàn, chốt từng phần (TP1/TP2/TP3, dời SL về giá vào) | Đã kiểm (s34, vàng + BTC 2020–26, tài khoản 1%/lệnh, 45'): giữ cả lệnh +54%/năm sụt 30%; 1/2 ở TP1 +11–17%; 1/3 TP1 + 1/3 TP2 +6%; chia 3 phần đóng hết ở TP3 −3%; chốt hết ở TP1 −9%. Tỷ lệ thắng tăng từ 31% lên 48% nhưng lời giảm mạnh, vì lời đến từ vài lệnh chạy rất xa. Khung 15' mọi cách đều lỗ | Đã kiểm, không đề xuất |
| 13 | Kiểm thử | Lướt tín hiệu 15' chỉ khi lệnh 45' đang chạy cùng chiều; biến thể chỉ vào trong vùng khuyến nghị 45' (giá tốt hơn giá vào, hoặc chưa quá TP1) | Đã kiểm (s32, vàng + BTC 2020–26, tài khoản 1%/lệnh): chỉ 45' +54%/năm, sụt 30%. Thêm lệnh 15' tối đa +69%/năm nhưng sụt 54–62%. Chỉ 15' trong vùng khuyến nghị: −3% đến +27%/năm. Không hiệu quả hơn. | Đã kiểm, không đề xuất |
| 2 | Kiểm thử | Ngoại tệ lướt 45' quy chiếu 3 giờ đang dùng tham số của vàng, chưa kiểm thử | Tìm dữ liệu EURUSD, GBPUSD, USDJPY nến 15' công khai rồi kiểm thử như vàng | Chờ dữ liệu |
| 3 | Kiểm thử | Cổ phiếu Mỹ và chỉ số khi lướt 45' chưa kiểm thử (mới kiểm nến ngày) | Tìm dữ liệu trong phiên (NAS100, US500, vài mã lớn), so lướt 45' với nến ngày | Chờ dữ liệu |
| 4 | Kiểm thử | Cổ phiếu VN lướt mới có 1 năm dữ liệu (2026, thị trường giảm) | Tải thêm dữ liệu trong phiên khi API cho phép, kiểm lại khi có năm tăng | Theo dõi |
| 5 | Nghiên cứu | Phái sinh VN30F1M: đánh được hai chiều trong phiên, kết quả 2026 còn phân tán | Kiểm thử thêm phí thật DNSE, các khung 15'/30'/45', quy chiếu 1–3 giờ | Chờ thống nhất |
| 6 | Kiểm thử | Ô giờ vào lệnh đang tắt; chưa biết giờ nào tốt nhất cho vàng, BTC khung 45' | Chia kết quả kiểm thử theo giờ VN để gợi ý khung giờ mặc định cho từng dòng mã | Chờ thống nhất |
| 7 | Vốn | Vốn 1.000 USD: lô vàng nhỏ nhất 0,01 lot rủi ro \~8% vốn, bảng báo bỏ lệnh | Cân nhắc chỉ đánh BTC tới khi vốn lớn hơn, hoặc nới mức "bỏ lệnh"; tính vốn tối thiểu cho từng dòng mã | Chờ thống nhất |
| 8 | Hiển thị | Ô Vốn dùng chung một đơn vị tiền; với cổ phiếu VN (VND) dòng Cỡ lệnh báo sai | Thêm ô vốn VND riêng, hoặc tự quy đổi theo tỷ giá | Chờ thống nhất |
| 9 | Nghiên cứu | Cổ phiếu VN: lọc khối lượng (nến tín hiệu > trung bình 20 nến) | Kiểm thử trên dữ liệu ngày và trong phiên đã có | Chờ kiểm thử |
| 10 | Robot | Robot MT5 vẫn là v2.4.0, khác logic v3.0.0; GitHub báo lệch số | Làm robot v3.0.0 khi bạn yêu cầu, rồi gộp main và tạo Release | Chờ lệnh của bạn |
| 11 | Sàn | Chưa so tín hiệu trên dữ liệu Pepperstone; biểu đồ vẫn dùng OANDA:XAUUSD | Khi có tài khoản demo: đổi nguồn PEPPERSTONE:XAUUSD, so robot với TradingView | Chờ tài khoản |
| 12 | TradingView | Gói Basic khoá khung phút cổ phiếu VN và dữ liệu trễ 15 phút | Kích hoạt dữ liệu realtime DNSE hoặc nâng gói | Bạn tự làm |

### Quan sát mới khi dùng thử

Ghi thêm vào bảng dưới đây (hoặc nhắn trong chat), mình sẽ chuyển lên bảng trên.

| Ngày | Mã · khung | Quan sát |
| --- | --- | --- |
|  |  |  |

<a id="tong-hop-2026-12-12"></a>

## Phần 4. Tổng hợp rà soát và yêu cầu mới ngày 12/12/2026

### 4.1. Phạm vi và trạng thái

Người dùng yêu cầu “Nghiên cứu hoàn thiện secPhan”, chọn “Rà soát toàn diện, đề xuất ưu tiên trước”, rồi làm rõ: “Rà soát để xây dựng tối ưu, phù hợp với thực tế nhất”. Sau các trao đổi, người dùng yêu cầu: “Trong repo có nhật ký, tổng hợp vào đó”.

Bản đã rà soát: secPhan 1.2.1 trên main, commit `aba41c2df9a243d47f22770b3dd955b5ea355cd2` (đã đối chiếu lại GitHub trước khi tổng hợp). Đợt này là nghiên cứu và ghi nhật ký; chưa sửa Pine, chưa áp dụng cấu hình mặc định mới, chưa đổi script TradingView, chưa phát hành bản mới. Yêu cầu ghi nhật ký cho phép cập nhật tài liệu này; không được hiểu thành lệnh triển khai mọi đề xuất bên dưới.

### 4.2. Những yêu cầu người dùng đã thống nhất

**Tính độc lập của secPhan**

- Chỉ báo phân tích kỹ thuật độc lập. Bỏ toàn bộ Margin/Ký quỹ, đòn bẩy, tooltip và tính toán chỉ phục vụ các thông tin đó; không chỉ ẩn mặc định. Không vốn, phí sàn hoặc lợi nhuận tiền.
- Tập trung vào giá, tín hiệu BUY/SELL, SL, TP, hướng xu hướng và nguồn dữ liệu.

**Phân nhóm để chọn mặc định**

Người dùng: “Các phân tích tách theo nhóm để cấu hình mặc định, không phải tất cả mã đều giống nhau”; “Chia các nhóm tham khảo 3.5.0”. Giữ 5 nhóm tham khảo theo `cls` của 3.5.0:

| Thứ tự hiển thị | Nhóm | `cls` cũ |
|---|---|---:|
| 1 | Vàng/bạc | 0 |
| 2 | Crypto | 1 |
| 3 | Cổ phiếu Mỹ + Chỉ số | 2 |
| 4 | Cổ phiếu Việt Nam | 3 |
| 5 | Ngoại tệ/CFD/khác | 4 |

EUR/USD thuộc Ngoại tệ (Forex) trong nhóm 5; XAU/USD thuộc Vàng/bạc. CFD phải phân biệt thêm tài sản gốc và loại sản phẩm. Bản 3.5.0 là mốc tham khảo, không tự chuyển toàn bộ tham số/logic cũ sang lõi 1.2.1. Khung tham chiếu và ngoại lệ từng mã còn phải nghiên cứu; chưa chốt một cấu hình chung cho mọi mã.

**Nguồn dữ liệu**

- Người dùng yêu cầu lựa chọn nguồn chính thống và ghi nguồn trên dòng trạng thái/thông tin đối với từng mã.
- Dòng thông tin dự kiến: `EURUSD · Forex · OANDA · 45m`; nguồn lấy từ mã/feed thực tế, không suy đoán chỉ từ đuôi USD. Những chi tiết feed không xác minh được phải ghi rõ.
- Nếu dữ liệu nghiên cứu khác nguồn chart, báo cáo phải ghi nguồn và đối chiếu sai khác. Không ghép các loại sản phẩm hoặc nguồn khác nhau thành một chuỗi rồi coi như tương đương.

**Chữ và giá hiển thị**

- MUA → **BUY**; BÁN → **SELL**; Giá mục tiêu/Mục tiêu → **TP**; giữ **SL**. Dùng thống nhất cho nhãn, bảng, dấu giá và cảnh báo khi triển khai.
- Trục giá bên phải phải hiện giá vào BUY/SELL, SL, TP và giá trị đường Supertrend xanh/đỏ dùng làm căn cứ đổi hướng. Đặt đúng mức giá, đúng độ chính xác bước giá và màu tương ứng.
- Phân biệt giá trị đang hình thành với mức đã xác nhận. Việc “chạm” và “đóng nến qua đường” cần thể hiện đúng hai trạng thái, không đánh đồng cảnh báo chạm với xác nhận đảo chiều.

**Lịch sử**

- Mặc định ẩn lịch sử tín hiệu/lệnh cũ. Có lựa chọn **Hiện lịch sử**, mặc định Tắt, để hiện lại nhãn, đường dẫn và vùng của các tín hiệu/lệnh đã qua.
- Ẩn/hiện chỉ tác động hiển thị, không thay đổi lõi tính toán hoặc trạng thái tín hiệu hiện tại.

**Bảng hướng đa khung**

- Chốt 5 ô: **1m · 5m · 15m · 45m · khung tham chiếu theo từng mã**. Danh sách này thay ý trước đó về tự chọn 2 khung thấp hơn và 2 khung cao hơn.
- Mỗi khung là một ô vuông, ghi tên khung và mũi tên **↑ tăng / ↓ giảm**. Tăng dùng xanh theo màu nến tăng, giảm dùng màu nến giảm; nền ô lấp màu cùng hướng với độ mờ để chữ/mũi tên rõ.
- Tên theo cách hiển thị TradingView: 1m, 5m, 15m, 45m; ô tham chiếu ghi khung thực tế, ví dụ 1h/3h/4h/1D, không ghi mã nội bộ 60/180/240. Đây là ví dụ định dạng, không phải đã chốt một khung tham chiếu cụ thể.
- Đánh dấu khung chính đang xem. Hướng trong ô là hướng của khung, không chỉ là màu của cây nến mới nhất. Hiển thị đa khung không tự động bật lọc tín hiệu.
- Chưa chốt mã màu/độ mờ, khung tham chiếu từng mã hoặc cách xử lý trường hợp tham chiếu trùng một trong bốn khung cố định.

### 4.3. Phương án TP để hạn chế bỏ lỡ cơ hội — đề xuất, chưa triển khai

Người dùng yêu cầu góp ý cách thuận nhất, tránh giá hơi vượt mục tiêu rồi bỏ lỡ cơ hội. Đề xuất:

1. Dùng mục tiêu đã có hiệu lực trước diễn biến giá mới để xét chạm.
2. Tách **tiếp cận vùng TP → đã chạm TP → giữ/cân nhắc chốt → TP kế tiếp**. Độ rộng vùng tiếp cận phải thử theo nhóm, bước giá và nguồn giá; chưa chốt một ATR chung.
3. BUY: high chạm mức có hiệu lực; SELL: low chạm mức có hiệu lực. Không yêu cầu close đúng TP. Không tính râu nến diễn ra trước lúc vào hoặc sau lúc thoát.
4. Ghi cờ đã chạm và thời điểm trước khi cập nhật TP; TP mới không xoá dấu mốc cũ. Ví dụ TP 100, high 100,05, close 99,8 vẫn ghi đã chạm 100. Nếu chỉ tới gần thì ghi tiếp cận, không ghi giả đã đạt.
5. Chạm khi xu hướng còn khoẻ: xem xét giữ và dời ngưỡng bảo vệ; khi suy yếu: cân nhắc chốt một phần hoặc thoát theo quy tắc đã xác nhận. Chưa chốt tỷ trọng chốt, số nến xác nhận hoặc công thức dời bảo vệ mới.
6. So các phương án bằng phần nhịp giữ được, mức trả lại, chốt non và nhịp mạnh bị bỏ, theo từng nhóm; không chỉ tối đa hoá tỷ lệ giá thoát thuận.

### 4.4. Nguồn dữ liệu được đề xuất sau xác minh tài liệu

Yêu cầu nguồn chính thống đã chốt; các nhà cung cấp cụ thể dưới đây là **đề xuất nghiên cứu**, chưa đăng ký, mua gói hoặc tải bộ dữ liệu ngoại thị trường mới trong đợt này.

| Nhóm | Nguồn đề xuất | Điều kiện đối chiếu |
|---|---|---|
| Vàng/bạc | [OANDA REST v20](https://developer.oanda.com/rest-live-v20/pricing-ep/) với sản phẩm được tài khoản hỗ trợ; [CME DataMine](https://www.cmegroup.com/datamine.html) nếu nghiên cứu futures | Không thay XAUUSD bằng futures; bid/ask/mid và cách chuyển tháng phải rõ. Đối chiếu nguồn broker thực tế trước áp dụng. |
| Crypto | [Binance Public Data chính thức](https://github.com/binance/binance-public-data) | Đúng spot/USD-M/COIN-M; xác minh CHECKSUM, phiên bản và đơn vị thời gian. Khác sàn/CFD phải kiểm riêng. |
| Cổ phiếu Mỹ + Chỉ số | [NYSE Daily TAQ](https://beta.nyse.com/data-products/catalog/daily-taq), [Nasdaq GIDS](https://www.nasdaq.com/products/global-indexes/data/gids) và chủ sở hữu của chỉ số tương ứng | Kiểm quyền truy cập và cách tạo nến; không thay dữ liệu chỉ số cho sản phẩm thực tế giao dịch. |
| Việt Nam | [DNSE OpenAPI OHLC](https://developers.dnse.com.vn/docs/dnse/get-ohlc-history/), [WebSocket](https://developers.dnse.com.vn/docs/guide/market-data/connect/); sàn/VSDC cho lịch, phiên và thanh toán | Dùng API được công bố, đúng STOCK/DERIVATIVE/INDEX. DNSE là nguồn broker, không mô tả là tải trực tiếp từ sở. |
| Ngoại tệ/CFD/khác | OANDA API hoặc nguồn chính thức của broker đang dùng | Dùng EUR/USD thật, không EURUSDT thay thế. Giá OANDA không phải giá duy nhất của toàn thị trường Forex. |

Volume cần diễn giải theo nguồn: [OANDA](https://developer.oanda.com/rest-live-v20/instrument-df/) định nghĩa volume là số giá được tạo trong khoảng nến, khác khối lượng khớp lệnh cổ phiếu/crypto. Vì vậy điều kiện “khối lượng khoẻ” phải kiểm riêng theo nhóm/feed. [TradingView](https://www.tradingview.com/support/solutions/43000473924-is-us-stock-market-data-free-by-default/) cũng nêu feed Mỹ mặc định Cboe có thể khác nguồn sàn chính; tiền tố ticker chưa đủ xác minh toàn bộ giá/volume.

### 4.5. Các phát hiện kỹ thuật cần xử lý theo ưu tiên

Các số dòng bên dưới tham chiếu Pine 1.2.1 ở commit nêu tại 4.1; không tự hiểu là đã sửa hoặc đã xảy ra trên một alert thật.

| Ưu tiên | Phát hiện và bằng chứng | Hướng hoàn thiện đề xuất |
|---|---|---|
| P0 | Dòng 324–396 chưa có `barstate.isconfirmed`; vào alert theo đóng nến nhưng thoát `once_per_bar`. Hai `alertcondition` dòng 588–589 dùng flip thô, bỏ qua chiều lệnh và lọc khung trên. | Dùng cùng sự kiện cho bảng/nhãn/lịch sử/alert, chống trùng; phân biệt cảnh báo chạm với xác nhận đóng nến. Kiểm lại realtime và tải lại. |
| P0 | Dòng 436 chặn TP dời thuận nhưng dòng 438 gán lại trực tiếp. Phản ví dụ: TP 110, best 111, close 101, ATR 1, cụm 102/102,2 → TP 102,1. `part` dùng TP động nên có thể từ 4/5 thành 2/5 khi TP kéo xa. | Ghi dấu mốc trước khi đổi TP; tách tiến độ mục tiêu hiện tại và mốc cao nhất đã đạt; giữ quy tắc dời có lợi. |
| P1 | Vào ở close nhưng `best` lấy high/low cả nến vào; khi thoát, `f_close()` chạy trước cập nhật cực trị nến thoát. Giờ dùng `time` của mở nến. | Sửa thứ tự thời gian, giá và giờ xác nhận; không ghi nhận biến động ngoài khoảng thực sự theo dõi. |
| P1 | Nhận kim loại mới yêu cầu `isCfd`; ca đầu vào XAUUSD mang metadata forex sẽ bị đưa sang hồ sơ Forex. Chưa khẳng định metadata của feed cụ thể. Chỉ số chưa có nhánh rõ. | Nhận nhóm theo tài sản gốc + sản phẩm; cho sửa tay và hiện nhóm hiệu lực. |
| P1 | Nến LTF đầu còn lời nhưng nến xác nhận có thể đã lỗ (entry 100, nến đầu 101, nến sau 99). Lịch sử quá 5000 nến LTF trở lại thoát khung xem. | Quy định rõ thoát do suy yếu hay chỉ chốt lãi, báo độ phủ dữ liệu; không mô tả toàn bộ lịch sử đều dùng LTF. |
| P1 | `f_agree()` vẫn ảnh hưởng “khoẻ” khi khung trên để Tắt; tham số `f_dir()` khung trên/dưới cố định 10/3 khác tham số khung xem có thể chỉnh. | Làm rõ Tắt/Hiện/Lọc và cấu hình hiệu lực, tách hiển thị hướng khỏi bộ lọc. |
| P1 | Hai pivot cùng họ công cụ gần nhau được tính là “hai công cụ hội tụ” (106 và 106,2 → 106,1). | Gắn họ nguồn cho từng ứng viên; nếu ghi hai công cụ thì phải có ít nhất hai họ khác nhau; phân biệt TP dự phòng. |
| P1 | Ma trận ngoại thị trường có EURUSDT thay EUR/USD, vàng 152 ngày, AAPL 38 ngày; `dung=float(g>0)` là giá thoát thuận so giá vào, không phải xác suất dự báo sau 5/10/20 nến. | Đổi tên thước đo chính xác, bổ sung dữ liệu đúng sản phẩm và kiểm định theo thời gian/mã chưa dùng chọn cấu hình. |
| P1 | Kiểm kê 26 file m1 VN: mỗi mã 131 ngày quan sát, khoảng đầu–cuối 31/12/2025–11/12/2026, khoảng cách tối đa 90 ngày lịch. Không thấy timestamp trùng/OHLC sai quan hệ, nhưng không đủ kết luận đầy đủ. Bộ thu tick có `or True` vô hiệu lọc ngày. | Kiểm nguồn, phiên, độ phủ và dữ liệu điều chỉnh; sửa bộ thu, không coi nhãn 2026 là dữ liệu liên tục cả năm. |
| P1 | `waitT2` bị xoá khi đảo chiều cùng nến; trạng thái phụ thuộc `showT2`; đếm ngày có nến và khung tuần/tháng không tương đương lịch thanh toán. | Tách trạng thái kỹ thuật/hiển thị/hàng chờ về. Kiểm quy chế và quyền bán thực tế, không khẳng định giờ bán từ ước lượng ngày có nến. |
| P2 | Nhãn giãn theo biên độ 300 nến, chỉ theo dõi 6 nhãn mới nhất; bảng/bản quyền có thể cùng góc. README/hướng dẫn còn lẫn 1.0.0,3.5.0 và robot. Workflow robot chạy tay có upload `--clobber` tag cũ. | Kiểm nhiều kích thước/zoom; đồng bộ tài liệu đang hiệu lực, giữ nguyên lưu trữ; ngăn thao tác nhầm release cũ. |

Về T+2: [VSDC](https://vsdc.vn/vi/sd/XAz40d2Q-9j569TvBgLQaQ) nêu chu kỳ T+2; [bài phỏng vấn 24/06/2026](https://vsdc.vn/vi/ad/197254) mô tả sáng T+2. Không suy từ một bài phỏng vấn thành giờ được bán mới; cần kiểm quy chế đang áp dụng và thời điểm CTCK cấp quyền bán. Mốc 13h trong mô tả cũ cần được xác minh lại.

### 4.6. Đã kiểm tra gì và giới hạn kết luận

- Đọc Pine 589 dòng, logic, nhật ký, phân nhóm 3.5.0, nghiên cứu, bộ thu và workflow.
- Bộ chẩn đoán tại máy tái hiện 14 ca kiểm tĩnh/phản ví dụ tối giản, không phải 14 lỗi độc lập hoặc 14 kiểm thử Pine gốc.
- So công thức Supertrend Python với [công thức công bố của TradingView](https://www.tradingview.com/support/solutions/43000634738-supertrend/) trên FPT/HPG/VCB ở 15m/45m: không thấy khác hướng/flip sau bỏ 200 nến khởi động trong 6 chuỗi mẫu. Có phản ví dụ nến biên độ cực lớn tạo khác biệt khi xét dải hiện tại/dải trước; khởi tạo ATR cũng khác. Đây là lý do cần kiểm Python so Pine gốc, không phải bằng chứng sai hàng loạt trên mẫu thực.
- Đã kiểm độ phủ 26 file m1 VN, timestamp và quan hệ OHLC. Không tải mới rổ ngoại thị trường, chưa kiểm quyền truy cập/mua gói dữ liệu mới, chưa biên dịch hoặc đo alert realtime trong đợt này; chưa có cấu hình tối ưu mới cho 5 nhóm.
- Hướng kiểm chứng tiếp: nguồn đúng → sự kiện/giá/thời gian đúng → so một số ít cấu hình từng nhóm → giữ lại giai đoạn/mã chưa dùng chọn → đối chiếu Pine/replay/realtime → chốt mặc định và ngoại lệ có bằng chứng.

### 4.7. Logo bản quyền — yêu cầu khảo sát mới

Người dùng hỏi TradingView có chèn icon làm logo bản quyền không và cung cấp ảnh `icon.png` làm mẫu. Chưa chọn kích thước, vị trí, cách dựng hoặc cho phép làm nặng phần hiển thị.

Pine hỗ trợ [Unicode trong chữ/nhãn/bảng](https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes/). Không có cách trực tiếp đặt tệp PNG vào ô chữ như HTML; có cách dựng dữ liệu ảnh thành các ô màu, ví dụ thư viện cộng đồng [imlib](https://www.tradingview.com/script/7MP89RMJ-imlib/). Với ảnh chân dung nhiều chi tiết, cần thử độ rõ ở kích thước nhỏ, độ méo và tải thực thi trước khi đề xuất dùng trên secPhan. Chưa chuyển ảnh, nhúng thư viện, sửa script hoặc triển khai logo trong đợt ghi nhật ký này.


## Phần 5. Triển khai secPhan1.3.0 sau rà soát — 12/12/2026

### Ủy quyền và yêu cầu mới

Sau Phần4 người dùng cung cấp icon.png và yêu cầu “hoàn thiện luôn”, “build”, tiếp tục sau gián đoạn, kiểm tra lại ghi chú. Vì vậy triển khai mã, tài liệu, kiểm tra và build trong phạm vi đã yêu cầu, không còn chỉ đề xuất. Không xuất bản script công khai trên TradingView và không ghi đè bitPhan.

Người dùng xem logo pixel chưa nét: yêu cầu chữ secPhan ver1.3.0 dưới chart, tooltip bản quyền/email/Telegram; ban đầu vàng, xác nhận giữ chữ như cũ khi bỏ ảnh, sau cùng đổi sang “màu tím trần cho ý nghĩa”. Đã bỏ toàn bộ1024 ô pixel và script sinh logo khỏi mã hiện hành; ảnh gốc trong assets giữ làm tư liệu. Chuỗi liên hệ giữ đúng: phucduckhanh@gmail.com; te.me/phucduckhanh.

### Nội dung mã và tài liệu

- Năm nhóm có chọn tay; phân loại tài sản gốc trước sản phẩm, XAUUSD vào vàng, EURUSD vào Forex, SOL cổ phiếu không bị nhận crypto, chỉ số VN không sang nhóm Mỹ. Cổ phiếu cơ sở theo sản phẩm mặc định BUY/THOÁT. Tham chiếu crypto4h, vàng/Forex3h, cổ phiếu/chỉ số1D khi khung xem≤1h; không nhận đây là kết quả tối ưu.
- Bảng5 ô1m/5m/15m/45m/tham chiếu, hướng nến đóng, mũi tên/màu/nền mờ, ● khung chính/R tham chiếu. Gộp toàn bộ5 cột cho phần thông tin để nhãn dài không làm ô đầu phình ra. Pine không đọc kích thước vùng nến; có tỉ lệ rộng/cao để chỉnh ô vuông theo cửa sổ.
- Nguồn prefix:ticker theo chart, BUY/SELL, SL/TP/ST tại trục phải; Hiện lịch sử mặc định tắt; bỏ mọi đầu vào/tính ký quỹ. Công cụ độc lập, không tự đổi feed/đặt lệnh.
- Chạm TP được ghi trước dời mục tiêu; TP gốc cố định, phần cao nhất đạt giữ lại; TP chỉ đi thuận. Không nhận cực trị nến vào trước giờ vào. Hai mức cùng họ công cụ không thành hai xác nhận hội tụ. Tiếp cận chỉ là cảnh báo, chưa chạm. Không ép chốt một tỷ lệ khi chưa chốt công thức.
- LTF tắt mặc định; chỉ nến con đóng, cả nến chờ lẫn nến xác nhận phải còn lời; dừng cực trị sau thoát. Điều kiện giữ dùng nến cha trước. Nhãn/lịch sử/alert chung sự kiện; varip chỉ chống alert lặp. Hàng chờ T+2 ước tính độc lập với hướng và nút hiển thị; chưa xác nhận quyền bán theo lịch CTCK.
- RMA nghiên cứu sửa seed SMA; Supertrend theo dải hiện tại như công thức TradingView. Sửa `or True` từng làm lọc ngày tick VN vô hiệu, chuyển sang ngày VN có timezone và từ chối timestamp không rõ timezone. Không chạy tải dữ liệu mới. Kết quả nghiên cứu cũ giữ nguyên nhưng gắn cảnh báo chưa kiểm lại, chưa đủ chốt tối ưu5 nhóm.
- README/LOGIC/HUONG-DAN/TIEP-NOI/nguồn/lịch sử đồng bộ1.3.0; giữ bản cũ trong luu-tru. Build kiểm phiên bản, chạy17 bài kiểm biểu thức/điều kiện và công thức nghiên cứu, đóng gói Pine/docs/manifestSHA256. CI chạy cùng lệnh. Phát hành yêu cầu biên bản Pine khớp hash; cấm ghi đè release/tag đã có. WorkflowMT5 cũ chỉ hiện thông báo chuyển sang robPhan; không sửa mt5/.

### Kiểm chứng và việc chưa có bằng chứng

17 bài Python đã chạy đạt sau sửa lỗi chính bản kiểm (tên tham số hàm đánh giá trùng biến hướng; phép tính tay dải cuối98 chứ không99). Chúng là kiểm biểu thức thuần/điều kiện nguồn, kiểm RMA/ST và ngày VN, **không** là Pine runtime hoặc bằng chứng có lợi thế giao dịch.

Bản nguồn tính năng trước đã biên dịch trong Pine Editor sau sửa định danh dành riêng `text`; có quan sát chỉ báo trên BTCUSDT15m. Mã thay đổi tiếp sau đó nên cần biên dịch lại đúng hash cuối. Trạng thái biên dịch gốc và các chart thật đã xem ghi tại `kiem-thu/chi-bao/native-1.3.0.json`; không lấy kiểm Python thay cho kết quả Pine.

Còn cần nghiên cứu ngoài phạm vi một lần build: nguồn đúng sản phẩm và đủ phiên cho5 nhóm, kiểm tra ngoài mẫu, so từng sự kiện Pine/Python và alert realtime. Dữ liệu VN hiện có26 mã m1/131 ngày mỗi mã, có khoảng trống dài. Chưa tự chọn mặc định theo các kết quả robot cũ hoặc nói đã tối ưu thực tế.


### Bổ sung trong lượt triển khai: chất lượng, nguồn1m, hướng dẫn và dòng Xu hướng

1. Người dùng yêu cầu kiểm tra kỹ chất lượng/khả năng tối đa lợi nhuận và hỏi chỉ số khớp, có theo nhóm/thị trường/cổ phiếu không. Đã giải thích5 nhóm hiện khác nhận diện/nguồn/phiên/chiều/tham chiếu/volume/T+2; công thức10/3 và bộ chỉ báo cơ sở dùng chung, chưa có mặc định được kiểm chứng theo ngành hoặc từng cổ phiếu. Chỉnh input là cho bản chỉ báo trên chart, giữ khi đổi mã, không tự nhớ từngticker.
2. Hỏi chốt lãi còn theo1m không: đã đối chiếu nhật ký11/12, mặc định theo khung xem vẫn giữ. Sau đó người dùng yêu cầu lựa chọn dùng1m “thay đổi tín hiệu”; câu hỏi phân biệt chỉ thoát hay cả vào/thoát được trả lời rõ **“Quyết định cả BUY/SELL mới, thoát và đảo chiều”**. Đã thêm công tắc riêng mặc định tắt; khi bật, nguồn1m đóng quyết định toàn bộ vào/thoát/đảo, ATR/TP/EMA/RSI/WaveTrend/động lượng/volume cũng1m. Không trộn OHLC nến cha vào quyết định, không dùng đồng thời chế độ LTF chỉ thoát sớm. Bộ tính thuần1m trả từng sự kiện qua mảng nến con; thiếu dữ liệu không âm thầm dùng nến cha. Alert dùng tậpID thay vì chỉ ID cuối để tránh nhiều sự kiện trong cùng nến lớn bị phát lại.
3. Người dùng yêu cầu thêm bảng hướng dẫn mặc định tắt: đã thêm tuỳ chọn, hai trang Tổng quan / Nhóm mã và tham số. Nêu tóm tắtsecPhan, vai trò chỉ báo, chế độ nguồn, nguồn thị trường, điểm cần lưu ý, giới hạn và phần chưa tối ưu theo từng cổ phiếu.
4. Người dùng yêu cầu sửa bảng thông tin: bên trái ghi Xu hướng như cũ, bên phải chia các khung theo thời gian/mũi tên xanh-đỏ, khung đang xem nền khác. Đã chuyển bảng6 cột: nhãn trái +5 ô; phần giá trị các dòng khác gộp5 cột phải. Nền xanh dương riêng cho khung đang xem, mũi tên giữ màu tăng/giảm; thứ tự mặc định1m/5m/15m/45m/tham chiếu, chọn tay khung ngắn thì xếp theo thời lượng.
5. Đã chạy khảo sát ST10 với hệ số2/3/4 trên dữ liệu26 cổ phiếu VN hiện có, các khung1m/5m/15m/45m, chia70/30 ngày theo từng mã, reset qua lỗ hổng>4ngày, warmup200 nến. Hệ số3 ở phần giữ lại: đúng hướng sau10 nến lần lượt19,4%/32,4%/43,3%/43,3%, sốBUY3465/548/173/62. Các mốc thời gian khác nhau, có giá đứng yên, không trực tiếp là lợi nhuận/khớp lệnh hoặc mô phỏng Pine đầy đủ. Không có tham số thắng đều, chưa xác nhận lợi thế5 nhóm; không chọn mặc định riêng từng mã từ mẫu này. Chi tiết `docs/CHAT-LUONG-1.3.0.md`.
6. Bộ kiểm Python hiện22 bài đạt (thêm chiều BUY/THOÁT của cổ phiếu/quỹ cơ sở độc lập với nhóm). Biên dịch Pine cuối chưa được xác nhận: TradingView trong vùng trình duyệt487×688 đang ẩn Pine Editor; Quick search và Source code báo không dùng được. Thử chế độ chart/viewport không mở được Editor; không dùng cách gọi nội bộ hoặc ghi đè script khác để vượt hạn chế. Cần mở vùng TradingView đủ rộng hoặc mở sẵn Pine Editor trước khi xác nhận hash cuối. Giữ mã trên nhánh triển khai, chưa gắn biên bản passed hoặc phát hành chính thức nếu chưa biên dịch gốc.


### Kiểm Pine gốc sau khi mở được vùng desktop

Vùng TradingView đã mở rộng, Pine Editor dùng được. Đã dán đúng mã commit6900e24 vào Untitled indicator riêng và biên dịch/Add to chart; không ghi đè bitPhan, không Publish. Quan sát BTCUSDT15m bản mới chạy; bỏ bản thử cũ có logo pixel khỏi chart. Tooltip bản quyền hiện đúng email và Telegram. Bật hướng dẫn và nguồn1m: bộ1m chạy được trên chart15m; đối chiếu ngay chart1m thấy cùng BUY47692.46, SL47672.71, TP47796.11 và đạt5/5 gốc trong thời điểm17:34 (giá quan sát thử, không phải xác nhận lệnh thực tế).

Quan sát phát hiện hai điểm hiển thị cần sửa: bảng hướng dẫn ở góc trên bị title/legend đè; dòng hướng khung nhỏ có thể hiện — ở đầu nến cha mới khi chưa có nến con đóng. Đã đưa hướng dẫn vào giữa cạnh đối diện bảng chính, lưu hướng/timestamp LTF gần nhất qua nến cha, bỏ dấu● khỏi chữ ô vì đã có nền riêng. Nguồn1m giữ timestamp đóng gần nhất thay vì báo thiếu ngay những giây đầu nến cha.

Yêu cầu mới nhất: hướng dẫn mặc định tắt và đặt cuối các lựa chọn hiện/ẩn; đã chuyển sau Dòng bản quyền. Mã lại thay đổi nên phải biên dịch đúng hash mới trước phát hành. Bộ kiểm tăng23 bài.


Trong đối chiếu tiếp: BTCUSDT nguồn1m trên chart1m/5m cùng SELL47665.11, SL47733.44, TP47606.04; nhưng ô4h cùng mốc đóng15:00 có khác hướng khi chuyển khung chart. Đang kiểm nguyên nhân/chuẩn hoá lịch sử khởi tạo HTF (đặt rõ1000 nến cho cả bảng và bộ lọc trong nguồn1m); chưa tự coi lỗi đã hết trước quan sát lại. Đây là phát hiện trong kiểm Pine, không được dùng kết quả23 bàiPython thay thế.


Người dùng bổ sung: “Hướng dẫn cỡ chữ giống Thông tin, có lựa chọn kích thước và cỡ chữ cùng với bảng thông tin”. Đã dùng chung `Cỡ chữ các bảng` (Nhỏ/Vừa/Lớn) và `Độ rộng các bảng (%)` (20–60%, mặc định30%) cho cả hai bảng. Hướng dẫn không còn cỡ nhỏ cố định. Năm ô hướng chia đều phần bên phải, chiều cao theo tỉ lệ vùng nến để giữ hình vuông. Bộ kiểm24 bài.


Quan sát kích thước cố định30% ở vùng nến hẹp làm cắt chữ hướng dẫn và thông tin. Đổi mặc định độ rộng chung thành0=Tự động vừa chữ; có lựa chọn% để người dùng chỉnh khi cần. Cỡ chữ vẫn dùng chung. Hướng dẫn mặc định tắt; cửa sổ rất hẹp khi bật cả hai bảng nên giảm cỡ chữ/mở rộng vùng xem. Không ép kích thước phần trăm làm mặc định.


### Hoàn thiện giá ở trục phải và màu

Người dùng yêu cầu giá khuyến nghị bên cột giá có lựa chọn, mặc định không; hỏi tên đường xác định tăng/giảm và hiện số bên phải, đồng thời muốn các màu khác biệt. Đã giải thích đường là Supertrend và tách hai công tắc: giáBUY/SELL/SL/TP mặc định tắt; giáSupertrend mặc định bật. BUY xanh dương#2962ff, SELL hồng đậm#c2185b, SL cam#f57c00, TP tím chàm#673ab7; THOÁT xám xanh#607d8b. Supertrend/mũi tên hướng giữ màu nến tăng/giảm đã chọn. Bản quyền vẫn tím trần#d500f9 ở dưới. Dùng cùng màu chức năng trên nhãn/vùng/bảng/giá để tránh mâu thuẫn. Bộ kiểm25 bài.

Đối chiếu mãd9f2068: nguồn1m trên chart1m/5m/15m/45m cùng SELL47665.11 vàTP47606.04; SL cập nhật theo các nến1m mới (47733.44→47725.41→47709.69). Các ô4h sau khi chỉ định1000 nến lịch sử đều tăng, cùng giờ đóng15:00. Ô5m giữ hướng ở17:45:03 khi nến15m mới chưa có nến5m mới đóng. Hai trang hướng dẫn đã nhìn trên chart, cỡNhỏ/Vừa dùng chung cho hai bảng. Đây là các quan sát cụ thể, chưa là chứng minh mọi sự kiện/alert realtime đều khớp.


### Kiểm năm nhóm và sửa nhãn giá cũ

Trên chart đã quan sát OANDA:EURUSD15m nhận Ngoại tệ/ref3h, OANDA:XAUUSD15m nhận Vàng/bạc/ref3h, AAPL15m nhận Mỹ+Chỉ số/ref1D và đang chờ khi hướng giảm (cổ phiếu cơ sởBUY/THOÁT), HOSE:FPT1D nhận Cổ phiếuVN/ref1W và T+2 dự kiến. ChọnNASDAQ:AAPL nhưng TradingView cung cấpBATS/CboeOne ở tài khoản này; dòng Nguồn ghi đúngBATS:AAPL. GóiBasic không cho FPT khung trong ngày, tự về1D và hiện đề nghị nâng cấp; không nâng cấp hoặc bỏ qua giới hạn.

Phát hiện nhãn trụcST chia hai plot tăng/giảm còn giữ giá cuối của hướng cũ (ví dụ FPT tăng62834 và giảm49879 cùng hiện). Đổi thành một plotST đổi màu, chỉ xuất giá nến cuối; BUY/SELL cũng dùng chung một plot đổi màu, SL/TP riêng. FPTbướcgiá50 khiến format.mintick ghiST49900 trong bảng trong khi trục49879; sửa định dạngST theo pricescale/số lẻ của trục, giữ mức kỹ thuật thật, không thay ngưỡng tính toán/logic. Giá vào/TP vẫn làm tròn mintick theo quy tắc đã có. Bộ kiểm26 bài; cần biên dịch lại đúng mã mới.


### Hoàn tất kiểm giao diện và chuẩn bị phát hành

Đã biên dịch bản810e2f0, quan sát FPT còn đúng một nhãnST49879 màu đỏ, khớpST49879 trong bảng; không còn nhãn tăng62834 cũ. BTC15m bật nguồn1m và giákhuyếnnghị: BUY47688.96 lúc17:52, SL/ST47638.65, TP47734.89; các mức/màu đúng bảng và trục. Sau nến1m mới SL/TP cập nhật thuận; TP gốc đạt được giữ. Bật Hiện lịch sử: đã hiện10 bản ghi và nhãn/vùng, không có lỗi chạy trong quan sát; chưa kiểm toàn bộ alert realtime. Bản quyền/tooltip đúng email/Telegram.

Chuẩn hoá thêm giới hạn nhãn lịch sử theo2 nhãn vào/thoát mỗi lệnh và4 đoạn chỉ giá, khớp số lệnh lưu và giảm đối tượng dư; không đổi sự kiện/tính toán. Mã thay đổi này cần biên dịch cuối lại. Biên bản sẽ chỉ ghi những gì đã thật sự xem; các kiểm tra ngoài mẫu5 nhóm/tối ưu từng mã/alert dài hạn vẫn chưa được chứng minh. Sau kiểm xong trả lịch sử/hướng dẫn/nguồn1m/giákhuyếnnghị về tắt, giáSupertrend bật như mặc định.


Lượt chốt mặc định trên BTC15m: lịch sử/hướng dẫn/nguồn1m/giákhuyếnnghị tắt; giáSupertrend bật, cỡVừa/độrộngTựđộng. Thấy dòng bản quyền bottom_center đèT+2 khi vùng chart hẹp; đưa thành hàng cuối gộp toàn bảng thông tin, vẫn tím trần/tooltip liên hệ, tránh chồng chữ. Không đổi logic. Cần biên dịch lại hash cuối rồi mới ghi biên bảnđạt.


### Biên bản cuối — 12/12/2026 18:00 (giờ Việt Nam)

Đã biên dịch đúng mã14ed1e7 trong Pine Editor riêng lúc17:59:47, chờ bản chạy hoàn chỉnh rồi quan sát đến18:00:49. BTCUSDT15m hiện bảng đủ, hàng bản quyền tím trần riêng dướiT+2 và tooltip đúng liên hệ. Trục chỉ cóST hiện tại khi giákhuyếnnghị tắt. Kiểm cài đặt: lịch sử/hướng dẫn/nguồn1m/giáBUY-SELL-SL-TP đều tắt; giáSupertrend bật; cỡVừa và độrộng0 tựđộng. Không xuất bảnTradingView, không ghi đèbitPhan hoặc lưu đè scriptcloud khác. Chart giữ indicator thử độc lập chưa Savecloud.

Biên bản `kiem-thu/chi-bao/native-1.3.0.json` ghi hash chính xác, thời gian, kiểm trên mã cuối và các quan sát ở mã cha, cùng giới hạn chưa kiểm (alertrealtime, so mọi sự kiện, nguồn chính thống đủ5 nhóm và tối ưu ngoài mẫu). Trạng tháiđạt nghĩa là biên dịch/kiểm giao diện đã quan sát, không phải chứng nhận tối đa lợi nhuận. Bộ26 bàiPython và CI kiểm mã nguồn đã đạt. Tiếp theo đóng gói manifest và phát hànhsecPhan-1.3.0, giữ nguyên mọi release/tag cũ.

## Phần 6. Tiếp nối 13/12/2026

- Bản1.3.0 đã merge PR1 vào main b8fb3b1 và phát hành tag secPhan-1.3.0. Tải lại gói phát hành, đối chiếu SHA256 ngoài gói, manifest bên trong, mã Pine và biên bản native đều khớp. Giữ release cũ bất biến.
- Sau gián đoạn, chart phucduckhanh thực tế vẫn lưu1.2.1 nên còn1g/thiếu năm khung. Làm bản mới riêng, không ghi đè bitPhan. Người dùng xác nhận tài khoản đúng và cho phép chủ động triển khai/build.
- Đã triển khai nhãn5 nến cùng cột, EMA nét2/màu đậm/trục giá có nút tắt riêng, bản quyền mặc định trên phải. Bảng thêm giờ và lịch phiên theo feed/sản phẩm, không đoán24/7 từ nhóm tài sản. Ba mươi bài Python đạt trước kiểm Pine gốc.
- Thao tác thêm các mã đại diện vào danh sách hiện có secPhan v2.1.1, giữ mã cũ. Basic chặn danh sách thứ hai và xuất CSV bằng cửa sổ nâng cấp; không mua hoặc vượt giới hạn. Lưu tệp22 mã nguồn chuẩn để nhập/đối chiếu. Watchlist không chứng minh mã có lợi thế đầu tư.
- Nghiên cứu tiếp: mục tiêu tối đa phần biến động giữ được, giảm vào muộn/bỏ nhịp; phải đo cả đảo sai/biên bất lợi. Kết hợp nến nhỏ và chỉ báo khác cần thống kê riêng theo sản phẩm/nhóm/mã/khung, không chỉ chọn các đảo chiều sau này thành công. Nếu triển khai cách mới thì Cá nhân hoá mặc định bật; tắt về cách chuẩn. Chưa thêm công tắc không có thuật toán thực.
- VN dùng dữ liệu ngày đã tổng hợp; không tải intraday mới, ghi việc này cho giai đoạn sau để giảm usage. Được xem dữ liệu TV cho mã ngoại; hiện CSV bị chặn nên chưa có tập OHLC xuất từTV để chứng nhận đa khung ngoài mẫu. Không dùng giá nhìn trên màn hình thay cho lịch sử đầy đủ.
- Khảo sát26 tệp ngày:355 bản ghi OHLC không hợp lệ; giữ dữ liệu gốc và lấy đoạn hợp lệ sau lỗi cuối, warmup lại200 nến. VPL chỉ398 nến bị loại do ngưỡng600, còn25 mã. RSI/WaveTrend hồi từ vùng thấp đáng nghiên cứu tiếp nhưng số mẫu từng mã nhỏ, chưa chuyển thành bộ tham số tối ưu; kết quả/nguồn/phạm vi đã lưu riêng.
- Pine nguồn7bbcde7 đã biên dịch và chạy trên XAUUSD45m/5m, năm ô có hướng khung thấp, EMA nét2 có trục giá. Tắt giá EMA vẫn giữ đường. Copyright trên phải và tooltip liên hệ quan sát được ở5m. Phát hiện bảng dưới phải che nhãn BUY/SL khi nhãn cách5 nến; đổi mặc định bảng dưới trái, có lựa chọn vị trí. Sửa prefix alert cho khớp1.3.1; cần kiểm lại hash cuối trước phát hành.
- Nguồn812b1f2 kiểm thêm XAU1h: chữ1h đúng, đủ hướng khung thấp; BinanceBTC15m: giờUTC/24-7; EURUSD15m bật nguồn1m: BUY/SELL/thoát1m, lịch nghỉ6 phút theoNewYork. Trục EMA có hai giá khi bật. Hoàn thiện bố cục: bỏ dòng lịch sử khi tắt/T+2 không áp dụng, chừa đáy tránh logoTV, nhãn TP dùng✓ và tooltip, giãn nhãn theo biên giá gần nhất. Không dùng chart.visible_time để tránh kéo/zoom chart làm tính lại toàn bộ chỉ báo.
- Nguồn38738a2 biên dịch13/12 lúc01:35:08: EURUSD15m mặc định chạy, bảng dưới trái/nhãn5 nến/EMA trục rõ; FPT đượcTV tự chuyển1D vìBasic, ST49879 khớp trục, giờVN và phiên09:00–11:30/13:00–14:45 đúng danh mục. Rút gọn giờET/VN/UTC trên bảng, IANA đầy đủ giữ tooltip để bảng cóT+2 vẫn không đèlegend; biên dịch hash sau thay đổi cuối mới dùng cho release.
- Biên bản cuối5775c8c/SHA7d42106b: Pine gốc chạy trước01:38:13, quan sát FPT1D/BTC15m/XAU45m tới01:40:09 ngày13/12/2026. Bảng trái, bản quyền trên phải, giáEMA bật, nhãn5 nến, hướng thấp và lịch phiên đúng các kiểm tra đã ghi. Lưu layout, thấy All changes saved; tải lại vẫnsecPhan1.3.1. Không Publish/ghi đèbitPhan. Watchlist xác minh đủ26 mã (22 nguồn chuẩn+4 feed cũ), đổi tên thànhsecPhan. Chi tiết và phần chưa kiểm ở native-1.3.1.json; không coi đạt giao diện là tối đa lợi nhuận.
- Đã mergePR2 vào main cfe3ef1 và phát hànhsecPhan-1.3.1 lúc01:42:57 ngày13/12/2026. CI kiểm49011627293/phát hành49011627373 thành công. Tải lại4 tài sản, SHA ngoài gói và20 tệp trong manifest đều khớp; sourceSHA7d42106b, native khớp, build sạch. Gói trong outputs/secPhan-1.3.1-*; giữ mọi release cũ bất biến.

### Bố cục và ý tưởng EMA co lại — chiều13/12/2026

- Người dùng yêu cầu mặc định nến cuối ở giữa để không chèn bảng. Chart hiện tại người dùng chọn ETHUSDT45m, bảng bên phải và watchlist đang mở; giữ các lựa chọn đó. Đổi Chart Settings→Canvas→Right margin100→200bars: nến cuối xấp xỉ50% vùng vẽ ở viewport1280×720 hiện tại. Lưu layout/tải lại lúc16:00:02 vẫn giữ. Đây là cài đặt bố cụcTV, không giả thêm công tắcPine có thể điều khiển trục thời gian; khi zoom/đổi kích thước cần canh lại vì TV tính theo số nến.
- Nhận định người dùng: hai MA gần nhau cho thấy xu hướng dần chuyển, kết hợp đường break có chắc không? Đã giải thích thu hẹp là suy yếu/chuyển pha có thể xảy ra, cũng có thể hồi/đi ngang; MA vàST cùng dựa vào giá nên không phải hai bằng chứng độc lập và không đảm bảo lời. Tham khảo tài liệu Moving Averages/Supertrend chính thức TradingView.
- Người dùng yêu cầu từ ý tưởng này phân tích khả năng bắt nhạy và tối đa hiệu quả hơn. Tiếp tục khảo sát có điều kiện: ST chuẩn; ST+EMA thu hẹp; ST+EMA thu hẹp/độ dốc; tín hiệu hồi sớm RSI/WaveTrend có/không bối cảnhEMA. Không tự biến EMA cắt nhau thành cửa bắt buộc gây vào trễ. Đo điểm vào ở mở nến kế, biên thuận/nghịch, tần suất/đảo sai và biến động giá giữ được với cùng quy tắc thoát thử nghiệm. Dữ liệu ngàyVN hiện có, không tải intraday; bộ giữ lại đã xem nên vòng này là tái đối chiếu, chưa phải bằng chứng ngoài mẫu mới. Chưa đổi lõi1.3.1/Cá nhân hoá trước kết quả.
- Người dùng muốn nến/tín hiệu/MA/khuyến nghị nằm trên bảng khi gặp nhau. Tài liệuPine xác định table có lớp cao hơn plots/labels trong cùng script, không thể giả hứa đảo lớp. Đã hỏi lựa chọn thực tế và người dùng chọn **Làm nền bảng trong hơn để vẫn nhìn thấy đường và nhãn**. Thêm điều chỉnh độ trong nền bảng, mặc định90% (rất nhạt), giữ chữ/tooltip và cài đặt đã dùng; không gọi đó là đảo z-index.
- Bảng thông tin: rê từng mục thấy ý nghĩa/công thức; cột phải có kết quả, so tiêu chí và kịch bản theo công thức, không gán xác suất/chắc chắn chưa kiểm chứng. Bảng giải thích cần chi tiết, quy định cách đọc/vào/thoát/giới hạn cụ thể hơn. Cả hai bảng có cỡ khung và chữ chọn được; giữ mặc định dùng chung như thống nhất trước, thêm chế độ chỉnh riêng cho hướng dẫn.
- Thêm lựa chọn vùng hỗ trợ/kháng cự, mặc định tắt, chọn Ngắn/Trung/Dài hạn. Chỉ vẽ vùng màu rất nhạt từ pivot đã xác nhận; ghi khung tính rõ ràng. Đây là hiển thị tham khảo, không tự thay điều kiện BUY/SELL/SL/TP. Các bổ sung bảng/công thức/vùng là chức năng mới nên chuẩn bị1.4.0, giữ1.3.1 bất biến.
- Người dùng nhắc lại ưu tiên: tập trung dữ liệuTV sẵn có, thứ tự các nhóm đã thống nhất; VN ghi chú nghiên cứu sau cùng. Đã nhận sai thứ tự khi khảo sátVN trước. Dừng vòngVN, chuyển mã/kết quả/thử nghiệm mới chưa commit sang thư mục làm việc vn-ema-deferred-2026-12-13, không dùng chọn mặc định hoặc đưa vào nghiên cứu chủ động1.4.0. Bản1.3.1 đã phát hành và dữ liệu cũ giữ nguyên. Nghiên cứu tiếp trực tiếpTV: ưu tiên các mã theo dõi EURUSD/XAUUSD/XAGUSD/ETH/BTC và đại diện nhóm Mỹ; VN để cuối, không tải intraday.

### Danh mục cổ phiếu và hồ sơ sàn — 13/12/2026

- Yêu cầu mới: danh mục giao dịch ổn định, khối lượng ổn, tìm hiệu quả lợi nhuận cao nhất có thể theo từng ngành/nhóm/cổ phiếu; trước mắt phù hợpExness, sau nàyPepperstone hoặc sàn khác theo tài khoản. Tiếp tục triển khai trong phạm vi đã cho phépbuild; không cần xin lại xác nhận.
- Đối chiếu danh sáchStocks chính thứcExness ngày13/12; không mặc định mọi cổ phiếu Mỹ đều cóCFD ởExness (ví dụ không tự thêmCVX/COP chỉ vì cùng ngànhXOM). Phân ngành nhà môi giới giữ riêng với nhóm nghiên cứu; nhóm nghiên cứu có thể tách bán dẫn/phần mềm/ngân hàng/thanh toán để không dùng chung tham số sai.
- Lập danh mục ứng viên và tệp nhậpTV có nguồn tham chiếu. Trạng thái đủ điều kiện theo tài khoản, thanh khoản và xếp hạng hiệu quả phải tách riêng; chưa xác nhận thì đểtrống/chờđo, không bịaAVGvolume/PF/lợi nhuận. Basic có thể dùngCboe thayNASDAQ/NYSE ởintraday; phải ghi đúngfeed đượcTV cấp.
- secPhan vẫn là chỉ báo kỹ thuật độc lập, không thêmvốn/margin/đòn bẩy hay lợi nhuận tiền vào bảng. Hồ sơ sàn phục vụ tương thích sản phẩm/phiên; chi phí chỉ là giả định nghiên cứu ngoài giao diện chính, chưa biết phí thực không gọi kết quảsauphí. CFD hai chiều và cổ phiếu cơ sởBUY/THOÁT cần cấu hình rõ, không suy raCFD chỉ từ tênmã.
- Người dùng sửa: “Không phải vậy, tập trung tv”. Đã nhận đi lệch sang sàn; dừng hướng cấu hình sàn/tài khoản. Danh mục chính chuyển thành nghiên cứuTV theo ngành/nhóm, nghiên cứu hiệu quả chỉ báo trên đúng nguồn/khung TV. Exness chỉ ghi chú tính khả dụng, không đổi lõi hoặc ưu tiên nghiên cứu sangbroker. Tiếp tục kiểm Pine gốc và phép thử theo mã trênTV.
- Làm rõ tiếp: “mình sẽ dùng để tương đồng với exness sau”; “Nếu dùng sang exness thì tìm mã trong tv mà nguồn sàn tương đồng giá thôi”. Chốt: secPhan luôn chạyTV; chọn feedTV giá phù hợp khi dùng cùngExness, không kết nối hoặc chuyển công cụ sangExness. Việc nghiên cứu hiện tại vẫnTV; đối chiếu feed tương đồng để sau, theo từng mã, không lấy nguồnUSDT/spot thayUSD/CFD rồi gọi giống nhau.

### Thống kê TV và mặc định khảo sát — 13/12/2026

- Đã biên dịch phép thửST9 bộ trênTV và lưu51 nguồn/mã/khung ×9 bộ ×3 đoạn=1377 dòng. Gồm31 cổ phiếu1D,5 mã ưu tiên ×4 khung1m/5m/15m/45m; nguồncổphiếu thựcBATS/Cboe One, chart có nhãnIndicative data. File gốc đã commit1abaac9/30fa784; bộ vào sớm9 ý tưởng ×20 ngữ cảnh đã commit3f40786. Không lấyOHLC ngoàiTV. Các file số liệu/nguồn/cửa sổ giữ trongdocs/kiem-chung-1.4.0 để tái phân tích.
- Chọn chỉ theo đoạn xácnhận:18/51 bộ thắng âm ởđoạn sau,23/51 kémST10/3 vềtổngATR đoạn sau;0/51 đạt30 lệnh mỗi đoạn và dương ởcả hai. Vì vậy không gọi bộ thắng một đoạn là tối ưu. Bảng53/3 chỉ làkhảo sát quá khứ, không chứng nhận lợi nhuận tài khoản.
- Theo yêu cầu có lựa chọn mặc định tốt trong phạm viđãđo: thêm mức **khảo sát có kiểm độ bền** (khác mức kiểm chứng mạnh30/đoạn): tối thiểu50 lệnh phát triển,15 lệnh mỗi đoạn gần và tổng≥30 ởhai đoạn; cả3 kỳ vọng dương, PF pháttriển≥1,05/gần≥1,1; tổngATR gần khôngkémcơsở, DD lệnhđóng khôngvượt105%cơsở; tăng tốiđa1 đảo lỗ≤3nến và≤10điểm% mỗi đoạn gần,≤5điểm% ởpháttriển. Sàng bằngcả hai đoạnđãxem nên khôngcònngoàimẫuchưađụng; chọncao nhất ởxácnhận trongcácbộqua sàng. Tấtcảcôngthức/đối chiếu phảiđược lưu máyđọcđược.
- Qua sàngkhảo sát: OANDA:XAUUSD45m→ST14/2; OANDA:XAGUSD45m→ST7/3; BINANCE:ETHUSDT45m→ST14/2; BATS:COST1D→ST14/2. Cácnguồn/khungkhác chưa tựđổi. Hồ sơ chỉáp khi đúngphiênregular,chiềunhưphépthử,khônglọcthamchiếu/thoátLTF riêng. Cần theo dõi giai đoạnmới và bổsungkiểm cuốnchiếu trước nângtrạngthái.
- TV đãngắtphiêndữliệu khi tài khoảnđangdùngChrome. KhôngbấmConnect để giànhphiêndữliệu của ngườidùng. Đãdọnindicatornghiêncứu vàhiệnlạisecPhan1.3.1. Tiếp tục buildmã/kiểm phần editor nếuTVcho phép; ghiđúngphầnnativechưađạt,khônglậpreceiptgiả.


## Bổ sung14/12/2026: chuyển hướng tham chiếu xuống dòng riêng

Người dùng yêu cầu chuyển ô4hR khỏi hàng Xu hướng xuống Tham chiếu, chia ô khung và chế độ Chỉ xem/Lọc, tô màu theo hướng. Triển khai bố cục cho mọi khung tham chiếu, không đổi công thức hoặc điều kiện vào/thoát. Nhánh codex/reference-row-layout; chưa phát hành, cần kiểm Pine native trước khi chốt bản mới. Các nghiên cứu chiến lược đang ghi kế hoạch vẫn chưa làm.

Người dùng hỏi có thể thêm khung khác vào hàng Xu hướng: có thể thiết kế các ô khung tuỳ chọn, gồm1h/2h/3h/4h; cần giữ Tham chiếu riêng, phân biệt thêm ô xem với đổi nguồn tín hiệu hoặc bật lọc. Chưa triển khai thêm khung ở bản nháp hiện tại. Bố cục chuyển Tham chiếu đang ở nhánh làm việc, chưa kiểm Pine native/phát hành.


**Chốt mới nhất14/12/2026:** người dùng nói “Chưa làm, bổ sung ghi chú làm sau” cho việc chuyển ô tham chiếu và thêm các khung vào hàng Xu hướng. Đã hoàn lại toàn bộ sửa thử Pine/bài kiểm; chỉ giữ ghi chú ở mục10 kế hoạch và TIEP-NOI. Các mô tả nhánh thử ở trên là lịch sử, không có thay đổi bố cục được giữ hoặc phát hành. Chưa chốt số ô/khung mặc định, chưa triển khai.


**[ĐÃ LÀM 1.7.0–1.8.0 — ghi 17/12]** **Bổ sung14/12/2026 — chỉ ghi chú, chưa làm:** người dùng yêu cầu chọn và bật/tắt từng khung trong hàng Xu hướng, mặc định1m/5m/15m/45m, khung tham chiếu ở dòng riêng phía dưới. Đã bổ sung mục10 kế hoạch và TIEP-NOI; thay phần trước chưa chốt danh sách mặc định. Không sửa Pine/input/bảng hoặc phát hành mới.


**[ĐÃ LÀM 1.7.0–1.8.0 — ghi 17/12]** **Bổ sung14/12/2026 — chưa làm:** người dùng yêu cầu bản sau xếp các khung đã chọn từ nhỏ đến lớn, khung đang xem có nền khác; mũi tên tăng xanh/giảm đỏ, áp dụng cả ô Tham chiếu. Đã ghi mục10 kế hoạch và TIEP-NOI; giữ danh sách mặc định và lựa chọn bật/tắt đã chốt. Chỉ thay tài liệu, không sửa Pine hoặc phát hành.

<a id="phu-luc-cho-chot-cu"></a>

## Phụ lục. Danh sách chờ chốt cũ 09–12/12/2026 (trước là DANH-SACH-CHO-CHOT.md, chỉ để tra lại)

> Trạng thái mới12/12/2026: người dùng đã yêu cầu hoàn thiện/build1.3.0. Các mục cũ bên dưới giữ để truy vết; ưu tiên `NHAT-KY.md` Phần1 và5, `LOGIC.md` hiện hành. Chưa chốt tối ưu theo nhóm hoặc tỷ lệ chốt một phần tự động.

Ghi góp ý của người dùng; làm khi người dùng bảo "làm". Việc đã làm ghi vào LICH-SU.md và xoá khỏi đây.

| # | Nội dung | Trạng thái |
|---|---|---|
| 1 | Cổ phiếu VN: thử lọc khối lượng (nến xác nhận > trung bình 20 nến), chỉ thêm nếu kiểm thử tốt | Chờ chốt, cần kiểm thử |
| 2 | Kiểm thử secPhan v1.1.0 trên BTC, chỉ số Mỹ, cổ phiếu (mới thử vàng) | Chờ làm |
| 3 | So tín hiệu robot MT5 với TradingView trên cùng dữ liệu Pepperstone (MT5 Strategy Tester) | Chờ có tài khoản Pepperstone |
| 5 | v2.0.0: chia lệnh. Hiện chỉ có tuỳ chọn chốt 1/2 ở 1R (mặc định tắt). Phương án: (a) bảng hiện song song kết quả "giữ cả lệnh" và "chốt nửa ở 1R"; (b) 4 phần như bản cũ (kiểm thử kém hơn); (c) nhồi thêm lệnh: đã kiểm thử s15–s16 (09/12 tối), trên cả tài khoản chỉ ngang với tăng % rủi ro nên KHÔNG đề xuất | Chờ chốt (09/12) |

| 14 | Quản lý vốn cho tài khoản ký quỹ (s16–s18): rủi ro 1% vốn hiện có mỗi lệnh, tối đa 12 lệnh mở, không quá 1,5%; vốn 1.000 USD tạm chưa đánh vàng 1h (lô 1 oz rủi ro ~5%) tới khi vốn ~3.500–5.000 USD. Báo cáo: https://claude.ai/artifact/UbLYxksP9S5PVrZ8Y4ZJ21 | Chờ chốt (09/12) |
| 15 | Bảng TradingView thêm dòng "Cỡ lệnh": nhập vốn + % rủi ro, tính lot theo SL, cảnh báo khi lô nhỏ nhất > 2 lần mức rủi ro | Chờ chốt (09/12) |
| 16 | Robot MT5 v2.3.0 kèm quản lý vốn ở #14 (đếm lệnh mở trên mọi mã, dừng lỗ ngày 3%) | Chờ chốt (09/12) |
| 17 | BTC 1 giờ "bỏ lỡ quá nhiều" (10/12): kiểm thử s19, các lệnh bị lọc ngày bỏ qua lỗ trung bình (−0,4R/năm 2018–23, −11,8R/năm 2024–26). Chỉ "MUA ngược khi Supertrend 4 giờ đã TĂNG" hơi lời (+1,3/+4,3R/năm, ~22 lệnh/năm), quá ít bằng chứng; chưa đề xuất | Chờ chốt (10/12) |
| 18 | Chế độ lướt (10/12, người dùng muốn mặc định 15 phút, xu hướng ngày chỉ tham khảo). Kiểm thử s20–s21 (vàng 2020–11/2026, BTC 06/2018–12/2026, có phí): 15 phút không lọc lỗ nặng; 15 phút lọc Supertrend 1h+4h có lời nhưng sụt vốn rất lớn (vàng +7,8/+23,2R/năm, sụt 74R; BTC +32/+47R/năm, sụt 74R); 45 phút lọc Supertrend 4h (BTC hệ số 2, SL 2) +31/+39R/năm sụt 29–30R, tốt hơn BTC 1 giờ hiện tại; vàng 45 phút lọc 1h +10/+15R/năm sụt 15/11R. Đóng hết cuối phiên làm mất gần hết lời ở mọi cấu hình. Đề xuất: thêm 3 chế độ (Lướt 15', Lướt 45', Xu hướng 1 giờ), khuyên mặc định 45' | Chờ người dùng chọn (10/12) |
| 19 | Khung lướt hợp lý (s24–s25, 10/12): 15' lợi thế mỏng (chỉ 25–50% bộ tham số có lời, tài khoản sụt 73%); 30' và 45' bền nhất (100% bộ tham số có lời khi quy chiếu 3 giờ); quy chiếu 3 giờ dùng chung được cho 30', 45', 1 giờ. Tài khoản 1%/lệnh vàng+BTC 2020–26: 45' quy chiếu 3h +44%/năm sụt 37%; 45' (vàng QC 1h, BTC QC 4h) +48% sụt 31%; 30' +40% sụt 30%; 1 giờ QC 3h/4h +34% sụt 23%; 15' +24% sụt 73%. Người dùng chốt 10/12 07:47: chọn khung 15'/30'/45'/1 giờ, MẶC ĐỊNH 45', quy chiếu 3 giờ (chỉnh được), xu hướng ngày chỉ tham khảo, có ô giờ vào lệnh (mặc định tắt) | Đã chốt, chờ lệnh "làm" |
| 20 | v3.0.0 thêm (người dùng 10/12 07:52–07:53): mặc định 2 chiều cho MỌI dòng mã (cổ phiếu ghi "BÁN (hàng có sẵn)", bảng ghi kết quả kiểm thử: CP Mỹ cả hai chiều +0,2/+0,7R/năm/mã so với chỉ MUA +2,2R); bảng thông tin LUÔN ghi rõ 5 dòng mã (Vàng/bạc 45' QC 3h; Crypto 45' QC 4h; CP Mỹ + chỉ số Ngày; CP VN Ngày; Ngoại tệ 45' QC 3h chưa kiểm thử) kèm khung, quy chiếu, tham số, đánh dấu dòng của mã đang xem | Đã chốt, chờ lệnh "làm" |
| 21 | v3.0.0 thêm (10/12 07:55): BẢNG HƯỚNG DẪN riêng, mặc định TẮT, vị trí Trên phải (đổi được). Nội dung: 5 dòng mã (khung lướt, quy chiếu, Supertrend/SL, chiều lệnh, kết quả kiểm thử: lời/năm, sụt vốn, tỷ lệ thắng), giờ giao dịch nên dùng, cách đọc tín hiệu (★★/★/·, xu hướng ngày chỉ tham khảo, thoát khi Supertrend đổi chiều), quản lý vốn (1%/lệnh, tối đa 12 lệnh, không quá 1,5%, lỗ ngày 3%), cảnh báo (15' rủi ro cao, BÁN cổ phiếu lỗ trong kiểm thử, ngoại tệ chưa kiểm thử). Dòng của mã đang xem tô đậm. Bảng thông tin chính chỉ ghi dòng mã đang xem | Đã chốt, chờ lệnh "làm" |
| 22 | v3.0.0 thêm (10/12 07:58): dòng "Khuyên dùng" trong bảng thông tin ghi rõ khung nên xem/giao dịch cho mã đang mở theo dòng mã (vd vàng "Xem khung 45' · quy chiếu 3h", cổ phiếu "Xem nến ngày"), báo ✓ khi biểu đồ đang đúng khung, báo cam khi xem khung khác; rê chuột hiện kết quả kiểm thử | Đã chốt, chờ lệnh "làm" |
| 23 | Dùng nến 15' canh giá vào cho tín hiệu 45' (s27, 10/12): chờ hồi 0,25–1 ATR làm lời giảm ở mọi cách (tài khoản vàng+BTC 1%: vào ngay +50%/năm sụt 30%; chờ hồi +8 đến +42%/năm, sụt 42–47%) vì lệnh tốt nhất thường chạy luôn không hồi. Không đề xuất | Đã kiểm, không làm |
| 24 | Cổ phiếu VN (s28–s29, 10/12, dữ liệu giá đóng cửa điều chỉnh 2010–12/2026, 30 mã vốn hoá lớn, phí 0,3% khứ hồi, khung ngày): tốt nhất Supertrend(10, 3) SL 2 ATR, không lọc tuần. Tài khoản tiền mặt 1%/lệnh, tối đa 12 mã: chỉ MUA +26,7%/năm sụt 32% (2020–26: +29,9%, sụt 22%, năm tệ nhất −7,5%); cả hai chiều (BÁN hàng có sẵn) +19%/năm, năm tệ nhất −21 đến −24%. Đề xuất: CP VN mặc định chỉ MUA, tín hiệu BÁN chỉ để thoát hàng đang giữ; cho chọn bật "BÁN hàng có sẵn" kèm cảnh báo kết quả. Hạn chế: chỉ có giá đóng cửa, chọn mã theo vốn hoá hiện tại, chưa tính T+2. Lướt trong phiên CP VN: chưa có T+0 nên giữ nến ngày; khi có T+0 hoặc dữ liệu trong phiên sẽ kiểm thử 45' như vàng; muốn lướt hai chiều trong phiên thì xem phái sinh VN30F (chưa kiểm thử) | Người dùng đồng ý 10/12 08:08, chờ lệnh "làm" |
| 25 | CP VN lướt trong phiên theo giả thuyết người dùng (10/12 08:12): có hàng sẵn thì BÁN trước MUA lại, hoặc 2 tài khoản, tức là đánh hai chiều trong phiên. Kiểm thử s30 (nến 1 phút VNDirect 31/12/2025–09/12/2026, 26 mã, phí khứ hồi 0,3%, R cộng dồn/mã): 1 giờ QC 3h Supertrend(10,3) SL 2 +1,7R/mã (58% mã lời); 45' QC 3h +1,1R (58%); 30' QC 3h +0,6R; 15' −2 đến −7R; nến ngày −1,0R. 2026 là năm giảm (FPT −50%, SSI −39%) nên chỉ MUA lỗ ở mọi khung, lời đến từ chiều BÁN (+2,4–2,7R/mã). Phí 0,15% thì 30'/45' cải thiện. Phái sinh VN30F1M (s31): chưa kết luận được (chỉ 1 mã, kết quả phân tán). Đề xuất: chế độ "Lướt trong phiên (có hàng sẵn / 2 tài khoản)" cho CP VN, MẶC ĐỊNH BẬT (người dùng chốt 10/12 08:40), khung 45' QC 3h, Supertrend(10,3), SL 2 ATR, hai chiều, KHÔNG ghi chú kiểm thử trong bảng (người dùng 08:40: "không cần kiểm thử gì cả"). Gói Basic khoá khung phút CP VN trên TradingView | Đã chốt, chờ lệnh "làm" |
| 26 | Đánh số: các mục 18–25 đổi bản chất (từ theo xu hướng ngày/1 giờ sang lướt trong phiên 45' quy chiếu 3h, hai chiều mọi dòng mã) nên ra **v3.0.0** thay cho v2.5.0 (quy tắc: đổi nền lớn tăng A). Bản v2.4.0 giữ nguyên trên GitHub Release để quay lại khi cần | Đề xuất 10/12 08:41, chờ chốt |

### 11/12/2026 — chờ "làm" một lượt (chi tiết: bảng ghi chú mục 68–74, docs/NGHIEN-CUU.md)
- 69: đổi tên danh sách theo dõi TV thành "secPhan" (bỏ số phiên bản), chia 2 phần mã đang có / secPhan chọn.
- 71, 73: TV độc lập: bỏ nhóm Khối lượng (vốn, rủi ro %, lô, đòn bẩy) và dòng Cỡ lệnh; SL = đường Supertrend lúc vào; mức thoát theo đường mỗi nến. Chốt: dòng Tổng R / thắng % giữ hay bỏ.
- 70: (tùy chọn) dấu gợi ý nến đảo chiều + khối lượng.
- 68: viết phần ô "Lọc khung trên" trong HUONG-DAN.md; chốt tham số khi không lọc.
- 74: secPhan làm riêng (số phiên bản riêng, sửa CLAUDE.md, README, LICH-SU, workflow đồng bộ); robot sang kho robPhan.

### 18/12/2026 — forPhan, thử nghiệm vào theo phá biên

- Thêm FP Break Lab riêng, cho phép vào khi trống vị thế và nến đóng phá biên cùng xu hướng, động lượng và bộ lọc khung. Dùng SL/TP và luồng thoát hiện có.
- Tùy chọn mặc định tắt, tách namespace alert. Không thay bản chính hay secPhan. Chưa đủ dữ liệu ngoài mẫu để chọn mặc định.
- Kiểm tra bản sinh và 161 kiểm thử Python đạt. TradingView đã biên dịch và thêm vào chart BINANCE:ETHUSDT 45m với tùy chọn phá biên tắt. Biên bản tại `forPhan/kiem-thu/native-breakout-lab.json`. Đã bật và mở lại hộp thoại xác nhận công tắc giữ giá trị, chart vẫn hiển thị. Chưa đối chiếu sự kiện khi bật hoặc hiệu quả ngoài mẫu.

### 18/12/2026 — forPhan, đối chiếu Breakout Lab

- Thêm mô phỏng nhân quả trên OHLCV Binance 1m đã xác minh, gộp 45m/15m. So sánh cơ sở và phá biên theo ba chế độ, phí giả định 5/10/20 bps, chia 60/20/20.
- Đoạn cuối với 10 bps, thoát theo chart cho kết quả giống cơ sở ở BTC/ETH/SOL. Với thoát 15m, ETH tăng expectancy 0,266R → 0,363R; SOL tăng 0,026R → 0,182R nhưng drawdown tăng 4,341R → 5,085R. BTC không đổi.
- Kết quả là proxy lịch sử, chưa xác nhận từng sự kiện Pine hoặc holdout mới. Giữ phá biên ở Lab, chưa đưa vào mặc định. Báo cáo và cách chạy tại `forPhan/tradingview/thu-nghiem/README-breakout.md`.
- 164 kiểm thử Python đạt.

### 18/12/2026 — forPhan, mở rộng đối chiếu native

- Đối chiếu Pine secPhan và forPhan trên 24 cặp mã/khung thuộc 12 mã đã thống nhất. Crypto, ngoại tệ, kim loại và chỉ số dùng 45m/1h; AAPL và NVDA dùng 4h/1D. Mỗi cặp có 1.199 nến khớp nguồn, thời gian và OHLC.
- 7 cặp có biên nhận thông số mặc định tự kiểm tra; 17 cặp dùng thiết lập mặc định khi thu nhưng chưa có biên nhận tự động. Các số liệu chỉ là nghiên cứu lịch sử, có giả định phí khứ hồi 10 bps.
- [Tổng hợp](nghien-cuu-chung/doi-chieu/forphan-paired-expanded-20261218.json) và [ma trận](nghien-cuu-chung/MA-TRAN.md) ghi phạm vi, expectancy, drawdown, precision và recall. Báo cáo từng cặp còn có PF, MFE, MAE, độ trễ và nhịp bỏ sót khi tính được.
- Đăng ký [kế hoạch kiểm tra tương lai](forPhan/kiem-thu/native-expanded-plan-20261218.json) cho 24 cặp sau thời điểm đăng ký. Chưa chọn mặc định hoặc mở cổng phát hành. Các khung còn lại chưa có đối chiếu Pine hiện hành.
- Giữ nguyên Pine chính và secPhan. Nhật ký thô của nguồn giá chỉ lưu cục bộ theo mã băm, không đưa lên kho.

### 18/12/2026 — forPhan, xác minh biên nhận thông số

- TradingView từng báo vượt thời gian tính trên EURUSD 45m với probe đầy đủ. Thêm probe nghiên cứu ghi 600 nến và kiểm tra đầu vào ở nến lịch sử cuối, giữ nguyên lịch sử tính tín hiệu và Pine chính.
- Đã xác minh thêm 17 cặp bằng biên nhận hai bản. [Báo cáo](nghien-cuu-chung/doi-chieu/forphan-settings-overlap-20261218.json) đối chiếu chính xác OHLC và sự kiện trên 598–599 nến trùng mỗi cặp. Tổng cộng 7 cặp có biên nhận toàn bộ mẫu và 17 cặp có biên nhận phần trùng.
- Mốc cũ đã có thêm dữ liệu được xem. [Kế hoạch hiện hành](forPhan/kiem-thu/native-current-plan-20261218.json) thay thế kế hoạch trước cho đánh giá tương lai, với mốc mới sau toàn bộ dữ liệu đã xem. Chưa đủ dữ liệu ngoài mẫu để chọn mặc định hoặc phát hành.

### 18/12/2026 — forPhan, hoàn thành ma trận đối chiếu lịch sử

- Thu thêm 72 cặp native cho 12 mã ở các khung 1m, 5m, 15m, 4h, 1D, 1W và hai cổ phiếu ở 45m/1h. [Ma trận](nghien-cuu-chung/MA-TRAN.md) hiện có 96/96 cặp với biên nhận thông số.
- 39/72 cặp mới khớp toàn bộ cửa sổ thu; 33 cặp bỏ vài nến ở hai đầu do thời điểm tải khác nhau. Đoạn chung liên tục phải khớp OHLC, thời gian và nguồn. Không ghép qua khoảng trống bên trong.
- [Tổng hợp 96 cặp](nghien-cuu-chung/doi-chieu/forphan-paired-all-20261218.json) dùng thiết lập cố định trên dữ liệu lịch sử. Các cửa sổ có nhãn OOS trong báo cáo là phân đoạn hồi cứu, chưa phải kiểm chứng ngoài mẫu độc lập.
- [Kế hoạch hiện hành](forPhan/kiem-thu/native-all-plan-20261218.json) đặt mốc sau toàn bộ dữ liệu đã xem và thay thế kế hoạch trước. Chưa chọn mặc định hay mở cổng phát hành. Pine chính giữ nguyên.

### 18/12/2026 — forPhan, kiểm kê ba chế độ

- Hai báo cáo BTCUSDT 45m về ba chế độ dùng mã băm Pine cũ. [Kiểm kê](nghien-cuu-chung/doi-chieu/forphan-native-mode-status-20261218.json) ghi 0/96 cặp có bộ ba biên nhận theo Pine hiện hành.
- Thêm bộ sinh probe ba chế độ có kiểm tra thông số và bộ chấm cửa sổ tuần tự. Kiểm thử bằng dữ liệu giả lập chỉ xác minh bộ đọc và quy tắc chấm. Probe mới chưa được biên dịch native trên TradingView.
- Giữ nguyên Pine chính và mặc định. Kế hoạch kiểm chứng 96 cặp vẫn áp dụng cho dữ liệu mới sau mốc đã khóa.

### 18/12/2026 — forPhan, cổng kiểm tra hàng loạt

- Thêm bộ chấm sau mốc khóa cho 96 cặp, đối chiếu ba probe chế độ với cùng OHLC và luồng lệnh xác nhận. Báo cáo và biên bản duyệt phải khớp mã băm kế hoạch và công cụ.
- Cổng comparison và walk-forward yêu cầu thêm báo cáo hàng loạt được rà soát. Chạy thử với log BTCUSDT 1m lịch sử xác nhận 0 nến sau mốc và cổng vẫn đóng.
- Chưa có bộ ba probe mới được biên dịch trên TradingView hoặc dữ liệu ngoài mẫu đã duyệt. Không đổi Pine chính, mặc định hay phát hành.

### 18/12/2026 — forPhan, nhận log tự động

- Thêm công cụ kiểm kê log TradingView, xác minh nguồn và biên nhận rồi lập manifest cho bộ chấm hàng loạt khi đủ năm log khớp nhau.
- Quét 226 log cục bộ. Có 192 log hợp lệ nhưng không có nến sau mốc khóa và 34 log không qua xác minh. Chưa có tổ hợp nào đủ điều kiện đưa vào bộ chấm.
- Đã mở yêu cầu biểu đồ BTCUSDT 45m trong Codex, giao diện trả trạng thái chờ. Chưa xác nhận biên dịch native hoặc thu được log mới. Pine chính và mặc định giữ nguyên.

### 18/12/2026 — forPhan, rà thang giá

- Đối chiếu khai báo hiện hành với [tài liệu Pine](https://www.tradingview.com/pine-script-docs/language/declaration-statements/#overlay-scale-and-behind_chart). Nguồn dùng `overlay=true` và không khai báo thang riêng. Thêm kiểm thử các plot xuất mã và thời gian phải luôn ẩn khỏi thang giá.
- [TradingView hướng dẫn](https://www.tradingview.com/support/solutions/43000775579-indicator-moves-separately-or-is-not-attached-to-the-price/) ghim chỉ báo vào cùng thang của mã giá qua Pin to Scale. Trạng thái ghim trên bố cục chưa được xác minh trực tiếp. Đã bổ sung cách kiểm tra trong README và giữ nguyên Pine để bảo toàn mã băm bằng chứng.

### 18/12/2026 — forPhan, kiểm rủi ro lệnh trong báo cáo

- Bộ xét duyệt hàng loạt chặn báo cáo có điểm rủi ro lệnh không hợp lệ và điểm số thiếu hoặc không hữu hạn. Lệnh qua ranh giới cửa sổ vẫn có thể không được tính vào cửa sổ đó.
- Thêm kiểm thử hồi quy. Chưa có dữ liệu native ngoài mẫu mới để xác nhận hiệu quả; giữ nguyên Pine.

### 18/12/2026 — forPhan, walk-forward hồi cứu 96 tổ hợp

- [Báo cáo chung](nghien-cuu-chung/doi-chieu/forphan-native-retrospective-wf-20261218.json) chạy trên log Pine lưu cục bộ, so sánh luồng xác nhận cố định. 79 tổ hợp có biên nhận toàn đoạn, 17 chỉ có biên nhận ở đoạn chồng lấp.
- 95/96 tổ hợp có ít nhất ba cửa sổ theo thứ tự thời gian. Có 84 tổ hợp đủ kết quả để so expectancy hai bên, trong đó 5 có forPhan cao hơn. Quy tắc chọn trên huấn luyện và xác thực giữ secPhan ở cả 382 cửa sổ.
- Trong 382 cửa sổ, 362 thiếu số lệnh huấn luyện, 16 thiếu số lệnh xác thực và 4 không vượt expectancy của secPhan.
- Không tổ hợp nào có ít nhất 30 lệnh mỗi bên trong các cửa sổ kiểm tra gộp. Các mẫu đã được xem trước, chi phí 10 điểm cơ bản mỗi vòng là giả định. Kết quả không xác nhận ba chế độ hoặc đủ điều kiện phát hành. Giữ nguyên Pine và mặc định.

### 18/12/2026 — forPhan, thử lọc trên 96 tổ hợp

- [Báo cáo chung](nghien-cuu-chung/doi-chieu/forphan-native-filter-matrix-20261218.json) thử ADX/DMI 14, hiệu quả đường giá 10 nến và kết hợp trên các luồng vào đã ghi. Mỗi lệnh được giữ sử dụng lối thoát gốc, chưa biên dịch Pine cho các bộ lọc này.
- Qua 382 cửa sổ, không bộ lọc nào được chọn. ADX thiếu lệnh huấn luyện ở 381 cửa sổ, hiệu quả đường giá ở 378 và kết hợp ở 382. Không biến thể nào đạt đồng thời ngưỡng lịch sử về số lệnh và rủi ro.
- Giữ nguyên Pine và mặc định. Kết quả hồi cứu sử dụng chi phí giả định và dữ liệu đã xem, chưa đủ bằng chứng ngoài mẫu.

### 18/12/2026 — forPhan, thu OHLC spot Binance

- Đã thu và kiểm mã băm [21 ảnh chụp OHLC](nghien-cuu-chung/doi-chieu/forphan-binance-snapshot-20261218.json) cho BTCUSDT, ETHUSDT, SOLUSDT từ API công khai Binance lúc 22:14 UTC. Mỗi mã có 1m, 5m, 15m, 1h, 4h, 1D, 1W. Lưu phản hồi gốc nén và URL nguồn.
- Sau mốc khóa, mỗi mã có 312 nến 1m, 61 nến 5m, 19 nến 15m và 4 nến 1h đã đóng trong ảnh chụp. Các khung lớn hơn chưa có nến mới. Nến đang chạy được loại khỏi thống kê.
- Binance không có khung 45m trong API này. Chưa có tín hiệu Pine mới hoặc đối chiếu phiên TradingView. Các mã ngoài Binance vẫn cần đúng nguồn riêng. Không mở phát hành.

### 18/12/2026 — forPhan, đối chiếu OHLC Binance và TradingView

- [Báo cáo đối chiếu](nghien-cuu-chung/doi-chieu/forphan-binance-tv-overlap-20261218.json) kiểm 12.072 nến lịch sử trùng thời gian trên 21 tổ hợp Binance. Có 12.063 nến khớp OHLC và giờ đóng theo sai số ghi trong báo cáo.
- 9 nến lệch đều ở khung tuần năm 2017, gồm BTC một nến và ETH tám nến. Báo cáo lưu từng giá trị hai nguồn. Chưa xác định nguyên nhân; không dùng các nến lệch làm bằng chứng khớp giá.
- Đối chiếu chỉ áp dụng đoạn lịch sử trùng. Chưa kiểm tín hiệu Pine mới, 45m hoặc các nguồn khác.

### 18/12/2026 — forPhan, kiểm tra mô hình Supertrend trên OHLC

- [Báo cáo](nghien-cuu-chung/doi-chieu/forphan-binance-st-proxy-20261218.json) đối chiếu mô hình ST 10/3 với điểm vào Pine lịch sử trên 21 tổ hợp Binance. Sau khởi động 200 nến và loại ảnh hưởng các nến lệch giá, 265/265 điểm vào trùng thời gian và chiều trên 11.073 nến.
- Sau mốc khóa, 312 nến 1m mỗi mã cho mô hình 13 điểm vào BTC, 12 ETH, 6 SOL. Đây là tín hiệu mô hình, chưa có log Pine mới xác nhận. Với nhãn nhịp mạnh 10 nến, số khớp lần lượt là 1/12, 1/15 và 2/14 nhịp.
- Mô hình chưa tái hiện thoát khung nhỏ, cảnh báo hoặc thực thi. Giữ nguyên Pine và mặc định.

### 18/12/2026 — forPhan, ba chế độ BTCUSDT 45m hồi cứu

- Tìm được ba log TradingView lịch sử ghi mã băm Pine hiện hành. [Báo cáo sơ bộ](nghien-cuu-chung/doi-chieu/forphan-btc45-modes-unattested-20261218.json) ghi mã băm log, so sánh luồng lệnh xác nhận và chấm cửa sổ tuần tự.
- Sau khởi động, Bắt nhịp mạnh có 51 tín hiệu, khớp 10/47 nhịp mạnh; Cân bằng 46, khớp 8/47; Bảo toàn 44, khớp 7/47. Ba luồng lệnh xác nhận giống nhau trong log.
- Log thiếu biên nhận thiết lập nên chưa xác minh được toàn bộ đầu vào. Dữ liệu kết thúc trước mốc khóa, chưa kiểm được alert hoặc ngoài mẫu mới. Giữ nguyên mặc định và Pine.

### 18/12/2026 — so sánh sự kiện secPhan và forPhan

- [BTCUSDT 45m](nghien-cuu-chung/doi-chieu/forphan-secphan-btc45-paired-events-20261218.json) có 31/31 điểm vào cùng nến, cùng chiều; 30/30 lệnh đóng ghép được có giá và giờ giống nhau sau khởi động.
- [Ma trận 96 tổ hợp](nghien-cuu-chung/doi-chieu/forphan-secphan-native-events-matrix-20261218.json) có 1.006/1.006 điểm vào cùng nến và chiều. 57/96 tổ hợp trùng toàn bộ sự kiện đã ghi. Trong 926 lệnh đóng ghép được, 810 trùng giá và giờ, 116 khác. Giá thoát forPhan tốt hơn ở 40 và kém hơn ở 76 lệnh.
- Expectancy lịch sử cao hơn ở forPhan trên 21 tổ hợp, secPhan trên 16, bằng nhau trên 59. Chi phí giả định 10 điểm cơ bản mỗi vòng. Hai bên mỗi bên có 4 lệnh đóng chưa ghép được. 17 tổ hợp chỉ xác minh thiết lập trên đoạn chồng lấp.
- Đối chiếu dùng sự kiện chart đã lưu. Trường giờ sự kiện trên nến đảo chiều có thể là giờ thoát. Chưa xác nhận gửi alert, khớp lệnh thực tế hoặc dữ liệu ngoài mẫu mới. Không thay Pine.

### 18/12/2026 — forPhan, chuẩn bị gói 1.0.1

- Đóng gói ứng viên 1.0.1 cục bộ, kiểm mã băm từng tệp trong ZIP. Sửa công cụ để gói chứa đúng biên bản native 1.0.1.
- Bổ sung `--require-release` để chặn đóng gói phát hành khi thiếu comparison và walk-forward đã duyệt. Kiểm thử xác nhận lệnh trả lỗi và không tạo gói phát hành khi cổng đóng. Chưa tạo tag hoặc GitHub Release.

### 18/12/2026 — forPhan, thử TP theo nến nhỏ

- [Kết quả](forPhan/nghien-cuu/ket-qua/dynamic-tp-20261218.json) dùng OHLC 1m Binance Spot BTCUSDT, ETHUSDT, SOLUSDT tháng 7–9/2026, kiểm SHA-256 theo manifest. Ghép nến 45m và 5m từ cùng dữ liệu.
- Mô hình nghiên cứu chỉ mua, vào ở giá mở 1m sau đảo Supertrend 45m 10/2.5, SL cố định 2,4 ATR10 tại lúc tín hiệu. Giới hạn mỗi cơ hội 12 giờ để giữ cùng tập điểm vào giữa các phương án. Đây là mô hình xấp xỉ, không tái hiện toàn bộ Pine.
- So sánh chốt toàn bộ 2R, chia cố định tại 1/2/3R, chia theo sức mạnh EMA 5m, và chia động có thoát phần còn lại khi đóng 5m dưới đáy ba nến trước. Thử chờ thêm 0/1/2 nến 5m dưới mức phá vỡ; khớp ở mở cửa 1m kế tiếp. SL luôn hoạt động. Mức 1/2/3R vẫn cố định trong thử nghiệm này.
- Chia ba cửa sổ kiểm tra nối tiếp, dùng đoạn trước để chọn theo xác thực. Với phí giả định 5 điểm cơ bản mỗi phía, tổng R ngoài mẫu của chốt 2R và thoát động không chờ lần lượt là BTC −1,316 / +0,760 (25 lệnh), ETH −3,133 / −0,876 (23), SOL −0,930 / −2,757 (24). Các cửa sổ lịch sử đã được xem trong dự án, cần dữ liệu tương lai chưa xem để xác nhận.
- [Thử chi phí 10 điểm cơ bản mỗi phía](forPhan/nghien-cuu/ket-qua/dynamic-tp-cost10-20261218.json) cho thoát động không chờ có tổng R lần lượt −3,058 / −3,273 / −4,537. Không có cơ sở chọn mặc định mới.
- Mô phỏng giả định chạm SL trước TP khi cùng nến 1m, khớp TP tại mức đặt và SL khi gap tại giá mở bất lợi. Chưa mô phỏng sổ lệnh, spread riêng, trượt giá thực, bán khống hoặc trailing. Drawdown trong báo cáo tính theo lệnh đã đóng.
- Hướng tiếp theo là đối chiếu thêm mốc 3R và cùng tỷ lệ chốt với/không thoát đảo chiều để tách tác động, thử trên dữ liệu mới và nguồn khác. Giữ nguyên Pine và mặc định.

### 18/12/2026 — forPhan, xác nhận thích ứng và giá TP động

- [Báo cáo](forPhan/nghien-cuu/ket-qua/adaptive-exits-20261218.json) thử tám phương án trên cùng cơ hội mua Spot BTCUSDT, ETHUSDT, SOLUSDT. Dùng lại OHLC 1m tháng 7–9/2026, điểm vào và SL của mô hình nghiên cứu trước.
- Xác nhận thích ứng thoát phần còn lại ngay khi nến 5m đóng dưới đáy ba nến trước ít nhất 0,25 ATR5 và có thân giảm. Với phá vỡ yếu, chờ thêm một nến 5m đóng dưới mức ban đầu. Chỉ xét sau TP1.
- Giá TP động được cập nhật sau mỗi nến 5m đã đóng, từ đỉnh 12 nến và 0,5 ATR5. Giới hạn mục tiêu cuối trong 2,6–3,4R, hai mục tiêu đầu tại 1/3 và 2/3 khoảng đó. Chỉ cập nhật mức chưa chạm.
- Tổng R trên ba cửa sổ kiểm tra nối tiếp, phí giả định 5 điểm cơ bản mỗi phía

| Mã | TP cố định 2R | Chờ thích ứng | Giá TP động + chờ thích ứng |
|---|---:|---:|---:|
| BTCUSDT (25 lệnh) | −1,316 | +0,258 | +0,135 |
| ETHUSDT (23 lệnh) | −3,133 | −0,966 | −1,438 |
| SOLUSDT (24 lệnh) | −0,930 | −2,653 | −1,112 |

- [Kiểm tra phí 10 điểm cơ bản mỗi phía](forPhan/nghien-cuu/ket-qua/adaptive-exits-cost10-20261218.json) cho phương án giá TP động lần lượt −3,684 / −3,835 / −2,893R.
- Đã đối chiếu các chính sách cũ với mô phỏng trước trên 110 cơ hội, không lệch quá 1e−9 R. Dữ liệu đã được dùng trong nghiên cứu trước nên các cửa sổ này chỉ có giá trị thăm dò. Chưa có khớp lệnh thực, phí thực, bán khống hoặc đối chiếu đầy đủ Pine.
- Chưa chọn mặc định. Ưu tiên thu dữ liệu mới chưa xem, xác minh phí và mô phỏng đúng tín hiệu secPhan–forPhan. Giữ nguyên Pine và robPhan.

### 18/12/2026 — forPhan, kiểm tra ứng viên trên tháng 10–11 và điểm vào tháng 12

- [Quy trình đã chốt](forPhan/nghien-cuu/holdout-202610-11-protocol.json) và [kết quả](forPhan/nghien-cuu/ket-qua/holdout-202610-11-results.json) dùng OHLC Binance Spot 1m tháng 10–11/2026, đã đối chiếu SHA-256 với nguồn công khai. Phí giả định 5 và 10 điểm cơ bản mỗi phía.
- Với 5 điểm cơ bản, ứng viên BTC/ETH thoát đảo chiều ngay có tổng −8,544R (29 lệnh) / −8,256R (30 lệnh). SOL dùng giá TP động đạt −10,152R (33 lệnh). Không ứng viên nào qua tiêu chí nghiên cứu.
- [Thử bộ lọc 4h](forPhan/nghien-cuu/ket-qua/holdout-dec-entry-results.json) trên 1–17/12, với tháng 11 làm khởi động, chỉ nhận BUY khi nến 4h đã đóng trên EMA50 và EMA50 tăng so với ba nến trước. Cả ba mã đều nhận 0/7 cơ hội. Đã sửa lỗi tra thời điểm 4h trong công cụ trước khi lưu kết quả cuối. Mẫu quá ít để kết luận về hiệu quả.
- [Quy trình tháng 12](forPhan/nghien-cuu/holdout-dec-entry-protocol.json) và manifest ghi nguồn, mã băm. Các khoảng trên đã được xem, không dùng lại làm bằng chứng ngoài mẫu cho ý tưởng mới.
- Giữ nguyên Pine và mặc định. Các kết quả là mô hình mua Spot xấp xỉ, chưa đối chiếu đầy đủ secPhan hoặc khớp lệnh thực.

### 18/12/2026 — nguyên tắc định hướng secPhan, forPhan và robPhan

- **secPhan** là nguồn tín hiệu khách quan, độc lập. Giữ secPhan độc lập với việc cá nhân hoá cho người dùng.
- **forPhan** đã cá nhân hoá cho người dùng và là nền tảng chính để xây dựng **robPhan**.
- Khi thay đổi logic hoặc tham số tín hiệu của forPhan, robPhan cần cập nhật theo forPhan. Ghi rõ phiên bản forPhan tương ứng để đối chiếu khi đồng bộ.
- Có thể học hỏi và đối chiếu secPhan trong nghiên cứu forPhan. Luồng tín hiệu của robPhan theo forPhan, không phụ thuộc trực tiếp vào secPhan.
- Đây là định hướng kiến trúc đã thống nhất. Chưa thay mã robPhan trong lần ghi chú này.

### 18/12/2026 — forPhan, nghiên cứu dự báo đảo chiều và vào/ra từng phần

- [Báo cáo](forPhan/nghien-cuu/ket-qua/staged-reversals-20261218.json) dùng OHLC Binance Spot 1m BTCUSDT, ETHUSDT, SOLUSDT từ 1/10 đến hết 17/12, có dữ liệu trước đó để khởi động. Thử xác nhận 45m, vào/ra khi chạm ST, vào từng phần, ra từng phần và kết hợp.
- Trong các lần đảo ST tăng có tín hiệu 5m phù hợp trong nến 45m, tín hiệu đầu xuất hiện sớm trung vị 30 phút ở cả ba mã. Phần dịch chuyển từ giá tín hiệu 5m tới giá đóng xác nhận chiếm trung vị khoảng 18–19% biên thuận từ giá 5m tới cực trị trong 12 giờ sau xác nhận. Đây là phép đo hồi cứu, chọn các lần đã biết có đảo chiều, không đo được lợi nhuận có thể khớp.
- Với phí giả định 5 điểm cơ bản mỗi phía, tổng R theo BTC/ETH/SOL của vào và ra từng phần lần lượt là −2,753 / −2,488 / −2,309. Mốc xác nhận 45m lần lượt −6,787 / −4,817 / −12,252. Phương án vào đủ khi chạm ST đạt −5,592 / +3,053 / −4,257. Ra từng phần đạt −4,651 / −2,525 / +0,803.
- Mô phỏng chỉ mua Spot, một lần thử mỗi nhịp giảm 45m, giới hạn 12 giờ, ngân sách rủi ro dự kiến 1R gồm phí mô hình. Chạm ST dùng OHLC 1m và giả định thứ tự bất lợi khi cùng nến chạm SL. Gap có thể vượt 1R. Chưa mô phỏng sổ lệnh hoặc đối chiếu đầy đủ Pine.
- Chưa có phương án sinh lợi nhất quán trên ba mã. Kết quả lịch sử đã được xem, chưa đủ cơ sở thay mặc định. Giữ nguyên Pine, tiếp tục kiểm chứng trên dữ liệu mới.

### 18/12/2026 — forPhan, sửa hiển thị theo secPhan

- Sửa ô Tham chiếu bị hàng đợi bảng ghi đè. Vẽ khung và mũi tên sau khi vẽ các dòng, theo cách secPhan đã sửa.
- Bổ sung ADX14 vào dòng EMA50/200 ở chế độ Đầy đủ tiêu chí. ADX dùng nến khung xem đã đóng và chỉ cung cấp bối cảnh.
- Tín hiệu BUY/SELL, SL/TP, tham số và mặc định giữ nguyên. Tạo lại hai bản Lab từ nguồn mới.
- Lưu nguồn Pine cũ tại `forPhan/kiem-thu/fixtures/forPhan-v1.0.1-historical.pine` để kiểm lại báo cáo lịch sử. Các bài kiểm thử báo cáo cũ dùng bản này. Cổng phát hành vẫn so mã nguồn hiện tại, nên biên bản cũ không xác nhận bản mới.
- 225 kiểm thử đạt. Chưa biên dịch hoặc xác nhận hiển thị bản sửa trên TradingView. Cổng native_compile, comparison và walk_forward còn đóng.
- Hướng tiếp theo là xác nhận hiển thị TradingView và đo trên dữ liệu mới. forPhan tiếp tục là nền cá nhân hoá cho robPhan; secPhan giữ độc lập.

### 18/12/2026 — ghi chú forPhan và Exness

- Người dùng chốt forPhan là nền tín hiệu cá nhân hoá để xây dựng robPhan. robPhan sẽ giao dịch trên sàn Exness. secPhan giữ vai trò tín hiệu khách quan, độc lập.
- Khi kiểm chứng robPhan theo tín hiệu forPhan trên Exness, ghi rõ mã giao dịch, loại tài khoản, tiền tệ tài khoản và thời điểm lấy biểu phí. Tính spread, commission, swap qua đêm, trượt giá và quy đổi tiền tệ nếu có. Dùng thông số đúng sản phẩm và tài khoản.
- Báo cáo lợi nhuận gộp và ròng sau chi phí, expectancy, profit factor và drawdown. Phân biệt giá tín hiệu với giá khớp và tránh tính spread hai lần.
- Dữ liệu nghiên cứu Binance Spot hiện có không xác nhận chi phí hay lợi nhuận của robPhan trên Exness. Khi forPhan đổi logic hoặc tham số tín hiệu, đồng bộ robPhan theo phiên bản tương ứng. Chưa có biểu phí hoặc lịch sử khớp Exness của tài khoản để xác minh. Không ghi nhận con số giả định như phí thực.

### 19/12/2026 — forPhan, xác nhận biên dịch bản hiển thị mới

- TradingView Desktop báo hoàn thành và cập nhật trên biểu đồ với nguồn hiện tại. Đọc lại toàn bộ nguồn trong Pine Editor, chuẩn hóa xuống dòng và xác nhận SHA-256 trùng repo. [Biên bản native](forPhan/kiem-thu/native-1.0.1.json) giữ lại biên bản cũ trong mục lịch sử.
- Quan sát bảng trên BINANCE:BTCUSDT 45m có đủ 7 khung và dòng Tham chiếu. Bản này chưa kiểm lại kéo dọc hoặc gửi cảnh báo thực. Không lưu vào thư viện vì gói Basic giới hạn số script.
- Xác nhận biên dịch không mở các cổng comparison và walk_forward. Chưa phát hành hoặc thay mặc định tín hiệu. secPhan độc lập, forPhan là nền tín hiệu của robPhan trên Exness.

### 19/12/2026 — forPhan, đăng ký kiểm chứng nguồn hiện tại

- Bộ đăng ký đối chiếu trước đây từ chối nguồn mới vì ma trận lịch sử mang mã băm cũ. Sửa công cụ để xác minh báo cáo lịch sử bằng nguồn lưu tại fixtures và giữ mã băm nguồn hiện tại cho các lượt thu mới.
- [Kế hoạch hiện tại](forPhan/kiem-thu/native-all-plan-current.json) khóa mã băm secPhan và forPhan hiện tại, 96 tổ hợp mã/khung và mốc bắt đầu mới. Kế hoạch cũ và báo cáo cũ giữ nguyên.
- Chạy kiểm kê log cục bộ theo kế hoạch mới. 0/96 tổ hợp có đủ cặp secPhan–forPhan và ba chế độ sau mốc mới. Log cũ không chứng minh bản mới. Cần thu log TradingView đúng phiên bản, chấm điểm, kiểm tra ngoài mẫu và duyệt trước khi xét phát hành.
- 225 kiểm thử đạt. Cổng native_compile và raw_ohlc đạt theo phạm vi kiểm tra hiện có. Cổng comparison và walk_forward vẫn đóng. Chưa chọn lại chế độ mặc định hoặc phát hành.

### 19/12/2026 — chốt hướng forPhan

- Giữ lõi Supertrend và Cân bằng làm mốc hiện tại, chưa xác nhận đây là chế độ tốt nhất. Cảnh báo sớm và thoát khung nhỏ tiếp tục là tùy chọn thử nghiệm.
- Ưu tiên kiểm quy trình trên BTCUSDT, ETHUSDT, XAUUSD, EURUSD 45m và AAPL/NVDA 4h, sau đó hoàn thành 96 tổ hợp đã đăng ký. Mọi so sánh phải cùng nguồn, khung, thời gian và thiết lập.
- Đánh giá ngoài mẫu với chi phí phù hợp. Khi có dữ liệu Exness, tính lợi nhuận ròng theo tài khoản và sản phẩm thực. Chỉ đổi mặc định khi đạt cổng, sau đó mới đồng bộ robPhan.
- [Hướng triển khai](forPhan/docs/LOGIC.md) đã cập nhật. Chưa có bằng chứng mới mở comparison hoặc walk_forward.

### 19/12/2026 — forPhan, kết quả nghiên cứu 45m

- Thu và kiểm mã băm dữ liệu Binance Spot công khai. [Kết quả 45m](forPhan/nghien-cuu/ket-qua/snapshot-45m-wf-20261219.json) dùng 3.000 nến 15m mỗi mã, bỏ nến chưa đóng và ghép 999 nến 45m đầy đủ. Nguồn thô và manifest ở `du-lieu/binance/forphan-45m-20261219/`.
- Mô phỏng Supertrend đơn giản và phá kênh 10/20 nến, vào ở mở cửa kế tiếp, thoát theo quy tắc đóng nến chung. Chia bốn cửa sổ xác thực/ngoài mẫu trong nghiên cứu. Với chi phí giả định 10 bps mỗi vòng, bộ chọn giữ ST ở cả 12 cửa sổ. Tổng R theo BTC/ETH/SOL lần lượt −0,439 / −1,687 / −0,600 trên 10/10/11 lệnh.
- [Nghiên cứu các khung khác](forPhan/nghien-cuu/ket-qua/snapshot-wf-current.json) lưu riêng với nguồn nến Binance và thông số giả định. Các cửa sổ lịch sử có thể đã được xem trước. Kết quả là mô phỏng đơn giản, chưa tái hiện đầy đủ Pine, chưa có chi phí Exness hoặc khớp thực.
- Giữ lõi và mặc định Cân bằng. Chưa có cơ sở bật vào sớm hay TP thích ứng. Cổng comparison và walk_forward native vẫn đóng. Thu cặp tín hiệu mới đúng nguồn và kiểm chứng ngoài mẫu trước khi phát hành.

### 19/12/2026 — forPhan, đối chiếu TradingView thử BTCUSDT 45m

- Thu 5 log TradingView Desktop của secPhan, forPhan và ba chế độ advisory. Xác minh mã băm nguồn, thiết lập và OHLC trên 598 nến chung sau khi bỏ phần lệch ở hai đầu. Log thô giữ cục bộ theo điều khoản dữ liệu.
- [Báo cáo thử](forPhan/nghien-cuu/ket-qua/native-pilot-btc45-20261219.json) ghi mã băm log và kết quả. Trên đoạn lịch sử sau 200 nến khởi động, hai bên cùng 11 lệnh đóng, expectancy khoảng 0,149R, PF 1,465, drawdown 2,022R với phí giả định 10 bps mỗi vòng. Có 1 lệnh thoát thiếu điểm vào trong cửa sổ và một vị thế còn mở, không tính vào 11 lệnh.
- Precision 25%, recall 12%, bỏ sót 22/25 nhịp theo định nghĩa ATR của công cụ. Kết quả chỉ áp dụng cho đoạn thử này, chưa phản ánh phí Exness.
- Có 0 nến mở sau mốc đăng ký trong log. Chưa đủ dữ liệu ngoài mẫu để mở comparison hoặc walk_forward. Cần tiếp tục thu trên các nến đã đóng sau mốc, cùng nguồn và thiết lập. Giữ mặc định Cân bằng, chưa phát hành. Đã trả nguồn forPhan sản xuất lên chart thử.

### 19/12/2026 — forPhan, quyết định phát hành

- Chạy `build.py --require-release` trên main. 227/227 kiểm thử đạt, lệnh từ chối phát hành vì comparison và walk_forward chưa đạt. native_compile và raw_ohlc đạt theo phạm vi hiện có.
- Đã tạo gói ứng viên 1.0.1 cục bộ, kèm manifest và cảnh báo chưa phát hành. Đã kiểm SHA-256 từng tệp và tính toàn vẹn ZIP.
- Giữ nguyên tiêu chí đã thống nhất. Chưa tạo tag hoặc GitHub Release. Cần dữ liệu ngoài mẫu đúng phiên bản và duyệt đối chiếu trước khi phát hành.

### 19/12/2026 — quyết định phát hành forPhan v1.0.1, hoãn nghiên cứu

- Người dùng yêu cầu bỏ qua đối chiếu và walk-forward cho lần phát hành này, ghi làm sau. [Biên bản hoãn](forPhan/kiem-thu/release-waiver-1.0.1.json) khóa theo mã băm Pine 1.0.1.
- native_compile và raw_ohlc đạt theo phạm vi đã ghi. comparison và walk_forward vẫn chưa đạt. Không xác nhận lợi nhuận hoặc lựa chọn chế độ tối ưu.
- Gói phát hành ghi rõ ngoại lệ. Công cụ `build_deferred_release.py` chỉ chấp nhận đúng nguồn và hai cổng được hoãn. Cổng chuẩn `--require-release` vẫn khóa.
- Việc cần làm sau là đối chiếu cùng dữ liệu, walk-forward ngoài mẫu và đo chi phí Exness trước khi đánh giá hiệu quả hoặc đồng bộ logic giao dịch cho robPhan.

- Đã xuất bản [forPhan v1.0.1](https://github.com/phucduckhanh/secPhan/releases/tag/forPhan-v1.0.1) trên GitHub, tag trỏ tới commit `f8ca8c1`. Đã xác minh release có ZIP, nguồn TXT và manifest. Hai cổng nghiên cứu vẫn chưa đạt theo biên bản hoãn.

### 19/12/2026 — chọn nền cho robPhan

- [Nghiên cứu chọn nền](nghien-cuu-chung/CHON-NEN-ROBPHAN.md) chốt forPhan v1.0.1 làm đặc tả tín hiệu mục tiêu cho robPhan, secPhan giữ vai trò đối chứng độc lập.
- Ma trận cũ có 1.006 điểm vào trùng và khác biệt ở một phần lệnh thoát. Pilot nguồn hiện tại chưa đủ dữ liệu ngoài mẫu. Chưa xác nhận forPhan vượt secPhan về lợi nhuận ròng.
- Bước kỹ thuật tiếp theo là đối soát lõi MQL5 với forPhan, kiểm tra chi phí và khớp lệnh Exness trên demo. EA hiện có vẫn là bản thử, chưa đồng bộ toàn bộ forPhan. Chưa sửa EA trong lượt nghiên cứu này.

### 19/12/2026 — robPhan 1.0.1 phát triển và nghiên cứu khối lượng

- Đồng bộ nền Supertrend xác nhận 45m theo mục tiêu forPhan 1.0.1. Giới hạn đúng 12 mã, ánh xạ tên broker theo thứ tự và cho phép cấu hình hồ sơ riêng sau khi xác minh. [Phạm vi](robPhan/kiem-thu/forphan-target-1.0.1.json) còn thiếu thoát khung nhỏ và TP động.
- Hỗ trợ trần đòn bẩy 1:100, tính SL và ký quỹ qua MT5, làm tròn lot xuống, giới hạn số vị thế và tổng rủi ro. Thêm chi phí khứ hồi mỗi lot tùy chỉnh, hiện chưa có phí Exness thực. Lệnh thật vẫn khóa.
- [Kịch bản khối lượng](nghien-cuu-chung/doi-chieu/robphan-sizing-scenarios-20261219.json) dùng vốn và hợp đồng giả định. Với 1:100, SL 1%, rủi ro 1%, phí 0, bốn vị thế dùng 4% rủi ro và 4% ký quỹ. Chưa mô phỏng tương quan, gap hoặc phí thực.
- [Pilot](nghien-cuu-chung/doi-chieu/robphan-forphan-pilot-btc45-20261219.json) đối chiếu Python với forPhan trên BTCUSDT 45m cho 12/12 đảo chiều trùng. Chưa xác minh MQL5 chạy tương đương Pine.
- MetaEditor biên dịch nguồn mới 0 lỗi, 0 cảnh báo. Biên nhận cũ được giữ cho nguồn lịch sử. Cần chạy script parity mới trong MT5, Strategy Tester và demo Exness trước khi cân nhắc giao dịch thật.

### 19/12/2026 — robPhan, phân bổ danh mục thử nghiệm

- [Nghiên cứu danh mục](nghien-cuu-chung/doi-chieu/robphan-portfolio-45m-20261219.json) kiểm tra 12 mã 45m từ dữ liệu TradingView lịch sử, 17/11–18/12 UTC, sau khởi động. Chia 50%/25%/25% theo thời gian. Xếp hạng chỉ từ tập huấn luyện, so với theo dõi toàn bộ và giới hạn 1/2/4/6/8/12 vị thế.
- Với 1:100 và phí giả định 10 bps khứ hồi, toàn bộ mã, 4 vị thế cho +4,62% xác thực và +0,54% kiểm tra. Với thứ tự mã mặc định EA, chưa có trần nhóm đạt +5,02% và +1,11%; thêm trần nhóm 2% đạt +0,05% và −0,32%, sụt giảm đo được kỳ kiểm tra 4,77% so với 5,99%. Khi phí 20 bps, phương án 4 vị thế không có trần nhóm còn −2,31% kỳ kiểm tra.
- Chọn 4 vị thế và trần nhóm 2% làm cấu hình demo để tiếp tục đo. Mỗi lệnh tối đa 1%, tổng 4%, ký quỹ tối đa 20% equity. Nhóm kim loại, crypto, ngoại hối USD và cổ phiếu/chỉ số Mỹ. Đây là giới hạn quy ước, chưa tối ưu theo tương quan thực.
- EA xét đồng thời theo thứ tự mã cấu hình, nghiên cứu ưu tiên thứ hạng huấn luyện. Mô phỏng chỉ đo sụt giảm vốn đã chốt và đánh dấu cuối kỳ, chưa đo sụt giảm trong lệnh hoặc phí, trượt giá và quy cách lot Exness. Nguồn Pine lịch sử có trước thay đổi trình bày.
- Biên dịch EA mới bằng MetaEditor đạt 0 lỗi, 0 cảnh báo. Chưa kiểm thử thực thi MQL và khớp lệnh demo. Tài khoản thật tiếp tục khóa.

### 19/12/2026 — robPhan, rà lại số mã giao dịch đồng thời

- [Nghiên cứu mở rộng](nghien-cuu-chung/doi-chieu/robphan-concurrency-20261219.json) so sánh 1/2/3/4/6/12 vị thế, rủi ro 0,5%/1%, phí giả định 10/20 bps và đòn bẩy 1:20/1:100. Kiểm tra năm cửa sổ liên tiếp, đánh dấu vốn theo giá đóng và sự kiện, mô phỏng SL và gap. Thử thêm chọn mã theo dữ liệu quá khứ, giới hạn nhóm và tương quan giá.
- Mẫu 12 mã có kỳ kiểm tra 03–18/12. Với hai vị thế, mỗi lệnh 0,5%, tổng 1% và tối đa một vị thế mỗi nhóm, lợi nhuận ghép giả định +2,01% ở 10 bps, +0,59% ở 20 bps. Sụt giảm lớn nhất trong một cửa sổ lần lượt 2,14% và 2,20%. Không giới hạn số vị thế nhóm cho +1,13% và −0,04%.
- Binance BTC/ETH/SOL có kỳ kiểm tra 27/09–18/12. Giới hạn một vị thế nhóm crypto cho +3,59% và sụt giảm 2,73% ở 10 bps. Cho hai vị thế cùng nhóm đạt +8,48% và sụt giảm 5,18%. Tương quan BTC/ETH trên mẫu này khoảng 0,88.
- Chọn cấu hình demo tối đa hai vị thế trên 12 mã theo dõi, tối đa một vị thế mỗi nhóm, 0,5% mỗi lệnh, 1% tổng. Giữ trần ký quỹ 20% và 1:100. Đã cập nhật EA và biên dịch MetaEditor 0 lỗi, 0 cảnh báo. Giao dịch thật vẫn khóa.
- Nguồn lịch sử đã được xem, mẫu 12 mã ngắn, mô hình crypto là Supertrend thay thế, chưa có phí và khớp lệnh Exness. Chưa xác nhận tối ưu. Rủi ro giữ chỗ trong mô phỏng khác cách EA tính từ giá hiện tại tới SL. Cần kiểm chứng trên demo và dữ liệu mới.

### 19/12/2026 — robPhan, so sánh tăng lên 3–4 mã

- [Thử nghiệm bổ sung](nghien-cuu-chung/doi-chieu/robphan-three-four-20261219.json) so sánh 1–4 vị thế khác nhóm, rủi ro mỗi lệnh 0,5%/0,75%/1% và tổng rủi ro cố định 1%. Phí khứ hồi giả định 10/20/40 bps.
- Với 0,5% mỗi lệnh và 10 bps, 2/3/4 vị thế đạt +2,01%/+0,17%/+0,75% qua năm kỳ, sụt giảm lớn nhất mỗi kỳ 2,14%/3,93%/3,89%. Với 20 bps, lợi nhuận +0,59%/−1,73%/−1,51%.
- Giữ tổng rủi ro 1%, phí 10 bps, 2/3/4 vị thế đạt +2,01%/+0,13%/+0,40%. Với 2 vị thế, tăng rủi ro từ 0,5% lên 0,75%/1% cho +2,99%/+3,96% và sụt giảm 3,19%/4,24% ở 10 bps.
- Giữ hai vị thế và 0,5% mỗi lệnh làm mặc định demo. Mẫu lịch sử 12 mã ngắn, đã xem trước, chưa có phí khớp Exness và chưa xác nhận tối ưu. EA không đổi.

### 19/12/2026 — robPhan, xếp hạng mã thử nghiệm

- [Báo cáo ưu tiên](nghien-cuu-chung/doi-chieu/robphan-symbol-priority-20261219.json) dùng 12 nguồn 45m lịch sử. Xếp theo điểm xác thực 20 bps sau phạt drawdown và giảm trọng số mẫu nhỏ. Cần 3 lệnh huấn luyện, 2 lệnh xác thực.
- Thứ tự thăm dò EURUSD, ETHUSDT, BTCUSDT, XAUUSD, SPX500USD, XAGUSD, SOLUSDT, NAS100USD, GBPUSD, USDJPY. AAPL và NVDA thiếu mẫu. Ba mã đầu có điểm dương ở 20 bps. Ở 40 bps chỉ ETH và BTC còn dương. ETH/BTC cùng nhóm.
- Kiểm tra năm cửa sổ với hai vị thế khác nhóm. Chọn tối đa sáu mã theo điểm quá khứ đạt +1,28% ở 20 bps so với +0,59% theo thứ tự cố định. Sụt giảm lớn nhất mỗi kỳ 2,58% so với 2,20%. Chỉ lấy mã có điểm dương đạt −0,98%.
- Mẫu đã được xem và còn ngắn, phí giả định, nguồn khác Exness. Giữ thứ tự EA hiện tại. Danh sách ưu tiên là ứng viên nghiên cứu, cần kiểm tra dữ liệu mới trước khi áp dụng.

### 19/12/2026 — robPhan, M15 và theo dõi đảo chiều M1/M5

- [Báo cáo](nghien-cuu-chung/doi-chieu/robphan-m15-micro-20261219.json) thử BTC/ETH/SOL trên OHLC Binance 1m, năm cửa sổ từ 27/09 đến 18/12. Tín hiệu M15 và M45 dùng Supertrend 10/3 trên nến đóng. M1/M5 dùng cùng công thức để thử thoát sớm sau 1/2 nến đối hướng, thêm 5 nến cho M1.
- Ở phí khứ hồi giả định 20 bps, M15 không lọc có 516 lệnh, −19,60R, PF 0,93. Lọc M45 còn 180 lệnh, −1,16R, PF 0,99. Trong 180 lệnh, thoát M1 một nến đạt −37,50R, M5 một nến −42,15R. Với 10 bps, M15 không lọc +30,40R, có lọc +16,97R.
- M45 giảm số tín hiệu và cải thiện kết quả trên mỗi lệnh trong mẫu này. Chưa chứng minh có lợi nhuận sau phí thực. Giữ M45 trong EA, tiếp tục thử M15 trên demo trước khi đổi mặc định.
- Nguồn là Spot, bán khống giả định. Chưa có tick, spread và swap Exness. Mẫu từng được xem, R gộp chưa tính giới hạn danh mục.

### 19/12/2026 — robPhan, thử chốt một phần

- [Báo cáo chốt một phần](nghien-cuu-chung/doi-chieu/robphan-partial-exit-20261219.json) kiểm tra 25/50/75%, M1/M5 đối hướng, ngưỡng lãi 0/0,5/1R theo nghĩa chốt không điều kiện lãi hoặc chờ 0,5/1R. So sánh có và không lọc M45.
- Với lọc M45, 180 lệnh, phí 20 bps và thêm 2 bps cho phần chốt sớm, mốc M15 đạt −1,16R. Chốt 50% tại ít nhất 1R sau 5 nến M1 đối hướng đạt +2,72R. Một nến M5 đối hướng đạt +3,34R. Cả hai vượt mốc ở 3/5 kỳ.
- Tổng R gộp và sụt giảm theo chuỗi lệnh chưa phản ánh danh mục. Kết quả phụ thuộc mã, đặc biệt ETH. Nhiều cấu hình đã thử trên lịch sử cũ, chưa có kiểm chứng ngoài mẫu mới và phí Exness thực. Giữ EA hiện tại, ghi hai phương án làm ứng viên demo.

### 19/12/2026 — robPhan, bốn mã tự động

- [Nghiên cứu](nghien-cuu-chung/doi-chieu/robphan-four-symbols-20261219.json) tập trung EURUSD, ETHUSDT, BTCUSDT, XAUUSD trên nguồn Pine 45m lịch sử. So sánh 2/3/4 vị thế, tổng rủi ro 1% và rủi ro mỗi lệnh 0,5%, phí 10/20/40 bps, đòn bẩy giả định 1:20/1:100.
- Trong năm kỳ 03–18/12, ở 20 bps và tổng 1%, hai vị thế đạt +3,38%, sụt giảm lớn nhất mỗi kỳ 1,61%. Bốn vị thế đạt +2,16%, sụt giảm 1,37%. Với 0,5% mỗi lệnh và tổng 2%, bốn vị thế đạt +4,31%, sụt giảm 2,72%.
- Mô phỏng có lúc giữ bốn vị thế, tối đa hai lệnh mở đúng cùng dấu thời gian. Mỗi tín hiệu và giới hạn vốn quyết định việc mở lệnh.
- Thêm danh sách mã cho phép và thứ tự ưu tiên vào EA. Tạo preset demo bốn mã, 0,25% mỗi lệnh, tổng 1%, nhóm 0,5%. BTC/ETH cùng nhóm. Preset tắt gửi lệnh, yêu cầu xác minh tên mã, giờ máy chủ và chi phí.
- MetaEditor biên dịch 0 lỗi, 0 cảnh báo. Chưa chạy khớp lệnh demo. EA hiện dùng M45. Dữ liệu 1 phút Dukascopy bị giới hạn truy cập nên chưa xác nhận M15/chốt một phần trên cả bốn mã. Tài khoản thật tiếp tục khóa.

### 19/12/2026 — robPhan, lợi nhuận và khối lượng

- [So sánh rủi ro và vòng quay](nghien-cuu-chung/doi-chieu/robphan-profit-risk-20261219.json) thử 2/3/4 vị thế, 0,25–1% mỗi lệnh, chi phí giả định 10/20/40/80 bps và ký quỹ 1:20/1:100.
- Với phí 20 bps, hai vị thế 1% mỗi lệnh đạt +9,12%, sụt giảm lớn nhất mỗi kỳ 3,48%. Bốn vị thế 1% đạt +8,60%, sụt giảm 5,34%. Ở 10 bps, bốn vị thế đạt +13,68%. Ở 80 bps, tất cả kịch bản đều lỗ.
- Giữ tổng 1% và nhóm 0,5%, hai vị thế đạt +3,38%, bốn vị thế +2,16% ở 20 bps. Khuyến nghị giữ giới hạn rủi ro demo hiện tại và xác minh phí Exness trước khi tăng.
- Mẫu M45 lịch sử ngắn, nhiều phép thử trên cùng dữ liệu. Chưa xác nhận mức lợi nhuận tối đa hoặc thực thi. Không đổi EA hay bật giao dịch thật.

### 19/12/2026 — robPhan, chuẩn bị pilot demo 1.000 USD

- Tạo preset robPhan-1000-demo cho bốn mã EURUSD, ETHUSD, BTCUSD, XAUUSD. Tối đa hai vị thế, 0,25% mỗi lệnh, tổng 0,5%, một vị thế mỗi nhóm, ký quỹ tối đa 20%, trần đòn bẩy 1:100.
- Cài nguồn và EX5 đã đối chiếu SHA-256 với biên nhận native-1.0.1 vào thư mục Experts/robPhan-1.0.1-demo trên MT5 macOS và chép preset vào MQL5/Presets. Chưa gắn EA hoặc gửi lệnh.
- Giữ các cờ gửi lệnh và xác nhận tắt. Tên mã, giờ máy chủ, chi phí, lot và tài khoản demo cần xác minh tại MT5. RiskCostPerLot mặc định 0 chưa tính chi phí. Không thay đổi mã EA hoặc mở giao dịch thật.
- Khi kiểm tra chung phát hiện 10 báo cáo robPhan đã có nhưng thiếu trong index.json. Bổ sung mã băm và phạm vi, xác minh lại đủ 146 báo cáo.

### 19/12/2026 — secPhan mini 1.0.1 trên Exness

- Đổi màu SELL và đường dẫn sang cam đỏ #ff7043 để phân biệt TP tím. Giữ nguyên logic BUY/SELL/SL/TP.
- Kiểm thử đối chiếu BTCUSDT và ETHUSDT 45m không lệch. Đã cập nhật trên Exness Chrome, biểu đồ hiển thị tên secPhan mini 1.0.1 và giao diện báo đã lưu. Biểu đồ hiện ở 15m, chưa quan sát tín hiệu SELL mới trên khung này.

### 19/12/2026 — secPhan mini 1.0.2, vị trí nhãn Exness

- Theo yêu cầu, chuyển khung chữ lên trên đường chỉ, cách nến hiện tại 3 nến. Giữ kiểu khung và mũi tên của Exness, không thêm đoạn nối. Dùng độ lệch hiển thị 0,20 ATR.
- Đã nạp và lưu trên Exness, kiểm thử Python BTC/ETH đạt. Vị trí theo pixel có thể thay đổi khi zoom vì Indie neo nhãn theo giá. Công thức tín hiệu giữ nguyên.

### 19/12/2026 — secPhan mini 1.0.5, giảm rối màu Exness

- Đổi BUY xanh chanh, SELL hồng đào, SL kem, TP tím nhạt. Supertrend tăng xanh ngọc, giảm xám xanh. Đường chỉ giảm độ đậm và kết thúc tại khung thông báo.
- Giữ khung chữ cách nến hiện tại 3 nến và công thức tín hiệu. Kiểm thử Python BTC/ETH đạt. Đã cập nhật và lưu trên Exness Chrome, kiểm tra hiển thị BTC 15m. Màu thực tế còn phụ thuộc giao diện và các chỉ báo khác trên chart.

### 19/12/2026 — secPhan 2.1.3, bảng gọn cho iPhone

- Tách cài đặt «Hiện bảng thông tin» và «Hiện bảng hướng dẫn» thành hai công tắc độc lập, hướng dẫn mặc định tắt.
- Bảng thông tin có lựa chọn «Chỉ xu hướng» hiển thị khung và mũi tên ↑/↓ theo Supertrend nến đã đóng, xếp tăng dần, hai cột. Dấu — khi chưa có dữ liệu. Chế độ đầy đủ vẫn là mặc định.
- Không đổi tín hiệu, SL/TP, điều kiện thoát hoặc cảnh báo. Có thể tắt riêng dòng bản quyền trong mục Hiển thị. Pine không tự nhận diện iPhone.
- Kiểm thử hợp đồng nguồn đạt 53/53. Chưa xác nhận biên dịch và bố cục trên TradingView/iPhone bằng kiểm thử native.

### 19/12/2026 — Nạp secPhan 2.1.3 vào TradingView

- Đã lưu mã 2.1.3 trong Pine Editor của script cá nhân đang dùng. TradingView biên dịch và chart Binance:BTCUSDT 45m hiển thị tên secPhan v2.1.3.
- Bật «Chỉ xu hướng» trên chart, xác nhận bảng chỉ hiện khung và mũi tên. Lưu bố cục, TradingView báo All changes saved. Tên script trong danh sách cá nhân vẫn là secPhan 2.1.2.
- Chưa kiểm tra trực tiếp trên iPhone. Bố cục và cài đặt trên thiết bị phụ thuộc bố cục TradingView được mở.

### 19/12/2026 — robPhan, quan sát BTC M15

- Người dùng nhận thấy M15 hiệu quả, đặc biệt BTC. Ghi nhận là quan sát thực tế chưa có dữ liệu kèm theo để xác nhận.
- [Nghiên cứu M15](nghien-cuu-chung/doi-chieu/robphan-m15-micro-20261219.json) trên Binance Spot 1m, phí giả định 20 bps: BTC M15 không lọc 172 lệnh, −10,05R, PF 0,90; lọc M45 60 lệnh, −10,40R, PF 0,70. Chưa có spread và khớp lệnh Exness thực.
- Ưu tiên kiểm chứng BTC M15 trên dữ liệu mới với chi phí Exness, so với M45 và M15 có/không lọc M45. EA vẫn dùng M45; chưa đổi mặc định hoặc bật giao dịch.

### 19/12/2026 — robPhan 1.0.2 demo, M15 và xác nhận M1

- Theo định hướng người dùng, EA chỉ dùng M15 quyết định vào/thoát, chờ một nến M1 đóng cùng hướng trước khi vào. M5 chỉ dùng trong nghiên cứu. M45 và các khung đầu tư sẽ nghiên cứu riêng theo loại/mã, tham khảo cách phân hồ sơ của secPhan.
- [So sánh Binance](nghien-cuu-chung/doi-chieu/robphan-m15-delay-20261219.json) trên BTC/ETH/SOL cho thấy M1 xác nhận cải thiện BTC trong mẫu phí 20 bps, từ −18,14R lên −13,39R. M5 xác nhận −21,15R. Cả ba vẫn âm. M1 là lựa chọn thử demo.
- [So sánh 12 mã](nghien-cuu-chung/doi-chieu/robphan-m15-12-proxy-20261219.json) dùng 5 ngày Yahoo, vàng/bạc là futures, chỉ số là cash. Mẫu ngắn, có mã không có tín hiệu. Chưa xác nhận trên Exness hoặc ngoài mẫu.
- Biên dịch MetaEditor 0 lỗi, 0 cảnh báo. Khóa tài khoản thật và gửi lệnh mặc định. Gói kèm hướng dẫn cài và sử dụng MT5 Windows. Người dùng giao quyền tự quyết các điểm còn thiếu, ghi câu hỏi và kết quả cần kiểm chứng vào nhật ký.
- Cần dữ liệu Exness M1/M15, đối chiếu Strategy Tester và chi phí thực trước khi đánh giá triển khai. Chưa thực hiện giao dịch thật.

### 19/12/2026 — robPhan 1.0.3 demo, đối chiếu TradingView và tên MT5

- Rà bản chụp OHLC Pine Logs cũ của 12 mã. [Báo cáo](nghien-cuu-chung/doi-chieu/robphan-tv-frames-20261219.json) so sánh 10/3, 14/2,5, 20/4 trên M15/M45/1h/4h/1D/1W và bộ lọc khung lớn cho M15. [Bảng diễn giải](robPhan/DOI-CHIEU-TV-20261219.md) ghi khoảng giao nhau, chi phí giả định và giới hạn.
- M1/M5 chỉ có 5 cơ hội chung đủ dữ liệu sau khởi động. Chưa đủ chọn lại bộ xác nhận. Giữ M15 + M1 demo, chưa thêm lọc khung lớn vào EA.
- Trước mắt 12 mã, sau đó mở rộng 5 nhóm Vàng/bạc, Crypto, Cổ phiếu Mỹ + Chỉ số, Cổ phiếu VN, Ngoại tệ/CFD/khác. Cần lịch sử dài hơn, dữ liệu Exness và kiểm chứng riêng từng mã.
- Thêm phiên bản trên chart MT5 và tên file EA trong Navigator. Hướng dẫn cài, nâng cấp và sử dụng đã cập nhật. MetaEditor 0 lỗi, 0 cảnh báo. Chưa kiểm thử khớp lệnh Exness.

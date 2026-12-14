# Tiếp nối secPhan — 13/12/2026

**Chỉ dẫn mới nhất sau phát hành: kế hoạch nghiên cứu tiếp theo CHƯA BẮT ĐẦU.** Người dùng yêu cầu ghi vào GitHub để làm lần sau, “hiện chưa làm”. Lần cập nhật tài liệu này không chạy nghiên cứu TV, không thu/đo dữ liệu mới, không đổi tham số hoặc phát hành. Khi người dùng yêu cầu tiếp tục nghiên cứu, triển khai [kế hoạch đã ghi](KE-HOACH-NGHIEN-CUU-TV-TIEP.md). Chỉ dẫn này ưu tiên hơn các đoạn cho phép chủ động nghiên cứu/build trước đây.

Đọc tiếp đầu [NHAT-KY.md](NHAT-KY.md), [hướng dẫn sử dụng](HUONG-DAN.md), [LOGIC.md](LOGIC.md) và [KET-QUA-TV.md](KET-QUA-TV.md). Giữ các lựa chọn đã chốt, không yêu cầu người dùng nhắc lại.

**Bổ sung14/12/2026, chưa làm:** thêm phép thử RSI + CCI + Stochastic theo vùng/cắt ngưỡng/điều kiện đồng thời, có/không khối lượng, để đo cải thiện định hướng và đánh đổi nhiễu/độ trễ/bỏ nhịp theo nhóm/mã. Xem [mục7 kế hoạch](KE-HOACH-NGHIEN-CUU-TV-TIEP.md#7-ý-tưởng-bổ-sung-14122026-rsi--cci--stochastic--khối-lượng). Chưa thêm chỉ số/bộ lọc, đổi ngưỡng hoặc mặc định trong bản hiện tại.

**Mở rộng14/12/2026, chưa làm:** nghiên cứu nhiều bộ chỉ báo có công thức chuẩn/kiểm được, so sánh từng thành phần và phối hợp, hiệu chỉnh theo loại/nhóm/mã/nguồn/khung/phiên. Không chỉ giới hạn RSI–CCI–Stochastic. Danh sách họ ứng viên, cách kiểm và lưu kết quả ở mục8 kế hoạch; chưa chọn bộ thắng hoặc sửa mặc định.

**Bổ sung14/12/2026, chưa làm:** nghiên cứu cảnh báo/thoát sớm khi các khung nhỏ cùng giảm trước ST4h đảo (và đối xứng cho SELL); đo riêng tín hiệu đang lỗ vì LTF cũ chỉ thoát sớm khi còn lời. Tách nghĩa “Giữ, còn khoẻ” khỏi lời/lỗ và khuyến nghị giữ giao dịch thực. Xem mục9 kế hoạch; chưa sửa logic/nhãn hoặc tạo alert.

**Chốt bổ sung14/12/2026, chưa làm:** bản sau nghiên cứu một lựa chọn thoát sớm **cả khi đang lỗ**, khi khung nhỏ đồng thuận giảm trước ST4h đảo; tách khỏi lọc vào và LTF cũ yêu cầu còn lời. Thử bật/tắt theo nhóm/mã, đo thoát nhầm và bỏ lỡ nhịp hồi; chưa chốt ngưỡng/mặc định. Chi tiết ở phần bổ sung mục9 kế hoạch.

**Chốt14/12/2026: bố cục cũng CHƯA LÀM.** Ghi mục10 kế hoạch: chuyển4hR/khung tham chiếu xuống Tham chiếu, tách ô khung và Chỉ xem/Lọc có màu hướng; cho phép thêm/chọn khung khác ở hàng Xu hướng. Người dùng yêu cầu làm sau; đã hoàn lại mã bố cục thử, giữ nguyên Pine hiện tại.

**Bổ sung chốt14/12/2026, CHƯA LÀM:** hàng Xu hướng cho chọn và bật/tắt từng khung độc lập; mặc định giữ1m/5m/15m/45m. Tham chiếu hiển thị riêng ở dưới. Yêu cầu này xác định danh sách mặc định còn để mở ở mục10; chưa sửa mã hoặc phát hành.

**Bổ sung14/12/2026, CHƯA LÀM:** các khung chọn/bật xếp theo thời lượng nhỏ→lớn; khung đang xem có nền khác; mũi tên tăng xanh/giảm đỏ áp dụng cả hàng Xu hướng và ô Tham chiếu riêng. Giữ mặc định1m/5m/15m/45m, xem bổ sung mục10 kế hoạch. Chỉ ghi chú, không sửa mã hiện tại.

## Trạng thái thực tế

- **Đã phát hành 1.4.0 lúc 22:11:03 ngày 13/12/2026**, PR3, merge `aeac99c02bb97d9d057b2224b734b02c84460663`. [Release](https://github.com/phucduckhanh/secPhan/releases/tag/secPhan-1.4.0). Tải lại lúc 22:12:07 kiểm outer SHA và đủ 37 tệp manifest đạt, commit sạch/native hash khớp. [Biên bản tải lại](kiem-chung-1.4.0/release-verification.json). Giữ bất biến 1.3.0/1.3.1 và mọi bản cũ.
- Chỉ nghiên cứu **TradingView**, giữ đúng provider:ticker/khung/phiên/múi giờ. Các ý Exness, Pepperstone và tài khoản đã bị người dùng rút lại. VN nghiên cứu sau cùng, không lấy mới intraday.
- **Cá nhân hoá (khảo sát TV) mặc định bật**, tắt về tham số tay/cơ sở. Bốn hồ sơ: OANDA:XAUUSD 45m ST14/2; OANDA:XAGUSD 45m ST7/3; BINANCE:ETHUSDT 45m ST14/2; BATS:COST 1D ST14/2. Chỉ biểu đồ chuẩn, phiên regular và chiều đã đo; lọc tham chiếu/thoát LTF riêng tắt. Mỗi request dùng hồ sơ đúng khung của nó. Ngoài phạm vi dùng cơ sở, ghi rõ trên bảng. Chưa có bằng chứng tối ưu ngoài mẫu.
- Đã lưu **51 ngữ cảnh × 9 ST × 3 đoạn = 1.377 dòng**, thêm **20 ngữ cảnh × 9 ý tưởng vào sớm = 180 dòng**. Bằng chứng gốc/CSV ở `docs/kiem-chung-1.4.0`; công thức `nghien-cuu/tradingview_profiles.pine` và `tradingview_research.pine`. Báo cáo tái tạo bằng `python3 scripts/analyze_tv_profiles.py`, kiểm bằng `--check`.
- Có danh mục **31 cổ phiếu / 15 nhóm**, nguồn thực BATS/Cboe One khi TV chuyển feed. Đã đo AVG30 và đặc thù 60 phiên: giá×KL, CV KL, ATR%, gap/ATR. Chưa xếp hạng lợi nhuận. Không áp tham số COST sang cả ngành.
- Đã có biên bản native **1.4.0** cho mã cuối `d07e5cd`, SHA256 `c0aeb63bbe73a5391398a61c0431bb3ea8e40366837a8651c127919db2bc4735`. Đối chiếu nội dung GitHub trùng mã thử, lưu và reload giữ indicator2500 bars trên ETH45m. Đã hợp nhất/phát hành và tải kiểm hash. Chi tiết giới hạn ở `native-1.4.0.json`.

## Bổ sung mới nhất khi kiểm native

Cài đặt theo ảnh hưởng: Tín hiệu/Cá nhân hoá → lọc → thoát/mục tiêu → tham số → hiển thị, khuyến nghị làm mặc định và đứng đầu; không biến thứ tự các lựa chọn chưa đo thành thứ hạng hiệu quả. Tên mã ở tiêu đề bảng căn phải, secPhan version đậm, nhãn cột trái đậm rõ. Hình thức khác để sau.

Mã88e7879 đã compile và render BTC/ETH45m, ETH profile ON14/2/OFF10/3 đúng; sau đổi input gặp giới hạn thời gian Basic. Đang giảm từ3 ST xuống1 ST/ngữ cảnh và dừng tìm TP ngay khi có đáp án. Sau sửa kiểu simple và adapter riêng, bản cuối d07e5cd đã chạy kiểm nguồn1m/bốn hồ sơ/ngoài phạm vi/vùng4h và1M; có48 bài kiểm, gồm10.000 ca bất biến tìm TP. Bản cũ đã gỡ khỏi chart, bản mới lưu/reload được. Không dùng lỗi hoặc kết quả của bản trung gian làm biên bản đạt mã cuối.

## Các yêu cầu phải giữ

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

## Cách phát triển tiếp

Bước 1–3 đã hoàn tất cho 1.4.0, giữ làm quy trình cho bản sau. Bước 4–5 thuộc kế hoạch **chưa triển khai**, chỉ làm khi người dùng yêu cầu tiếp tục; không cần lặp thu toàn bộ số liệu đã lưu.

1. `python3 scripts/build.py --output out` chạy kiểm mã và tính nhất quán số liệu; cần numpy,pandas. Không phải trình biên dịch Pine.
2. Biên dịch đúng mã cuối trên TV, kiểm bốn hồ sơ bật/tắt/ngoài phạm vi, nguồn1m, bảng/tooltip/4 trang/size và HT/KC ba hạn. Ghi receipt `kiem-thu/chi-bao/native-1.4.0.json` theo điều thực thấy, SHA256 phải khớp Pine.
3. `python3 scripts/build.py --output out --require-native`; commit sạch, CI/PR rồi phát hành tag mới `secPhan-1.4.0`. Tải lại kiểm outer SHA và mọi file manifest, không ghi đè release cũ.
4. Sau phát hành, thu đoạn mới chưa xem trên đúng nguồn/khung; khoá tiêu chí trước khi đo. Thử RSI/WT/EMA/Squeeze/TP riêng từng yếu tố, so với cơ sở rồi mới phối hợp. Giữ cả kết quả thất bại, đếm mẫu và nguyên nhân loại. Kiểm cuốn chiếu nhiều cửa sổ cùng lịch trước khi mở rộng hồ sơ ngành/nhóm.
5. Ghi ngày/nguồn/script hash/cửa sổ/tiêu chí/tham số/kết quả/quyết định và giới hạn vào journal + JSON/CSV, dùng lại báo cáo đã có để tiết kiệm usage. Chưa có parity từng sự kiện Pine/Python và kiểm alert realtime đầy đủ.

Không Publish script lên TV, không Save ghi đè bitPhan hoặc script cloud; dùng Untitled indicator. Không sửa MT5 hoặc xóa tag/release cũ. Browser2 từng dùng viewport1280×720 để mở PineEditor; phải reset viewport trước khi kết thúc.

Giới hạn cần giữ khi phát triển: hồ sơ COST đo As traded/TRD; Pine chưa tự phát hiện chế độ điều chỉnh cổ tức. Kiểm TRD hoặc tắt Cá nhân hoá nếu thay cơ sở giá; ghi vào hồ sơ thay vì tuyên bố tự chặn mọi ngữ cảnh. Nguồn Indicative/giới hạn Basic giải thích ở NGUON-DU-LIEU.md.

Bố cục cuối đã lưu và reload ETH45m với secPhan1.4.0,2500 bars; gỡ các bản thử/bản1.3.1 trên chart, không Save đè script cloud. Viewport thử đã reset. Người dùng hỏi nhãn dữ liệu trong ảnh; đã giải thích Open/Indicative/Get real-time theo nguồn/quyền TV, ghi popup cập nhật mỗi giây của Basic và không suy thành trễ15 phút. Việc còn cần bằng chứng: theo dõi ngoài mẫu mới, tối ưu từng chỉ số còn lại, parity/alert realtime và nghiên cứu VN sau cùng.

# Dữ liệu dùng chung

Dữ liệu dùng chung cho secPhan, forPhan và robPhan. Thứ tự loại mã khi nghiên cứu/kiểm thử: Ngoại tệ/CFD → Vàng/bạc → Crypto → Cổ phiếu Mỹ + Chỉ số → Cổ phiếu VN sau cùng.

- `vn/`: cổ phiếu VN (nến ngày `ngay/`, nến 1 phút `m1/`, phái sinh `fut/`, nước ngoài `nn/`) và script thu `vn/scripts/`. Lịch thu cuối phiên đã tắt từ 17/12/2026.
- `binance/`: OHLC thô Binance Spot BTCUSDT, ETHUSDT 15m (17.280 nến) và 45m ghép từ đúng 3 nến 15m liên tiếp, kèm metadata `.json`. Thu bằng `forPhan/scripts/download_binance_ohlc.py`.

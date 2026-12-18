# forPhan

Chỉ báo TradingView (Pine v6) **forPhan v1.0.0 — chưa phát hành**. Sản phẩm độc lập, bắt đầu từ secPhan 2.0.0; secPhan là đường cơ sở để so sánh, forPhan không phụ thuộc secPhan khi chạy.

- Mã Pine: [tradingview/forPhan.pine](tradingview/forPhan.pine) · [Logic và khác biệt với secPhan](docs/LOGIC.md) · [Lịch sử phiên bản](docs/LICH-SU.md) (mỗi bản có dòng «Học từ»).
- Trạng thái, bàn giao, việc chờ: mục forPhan trong [NHAT-KY.md](../NHAT-KY.md#forphan) (file ghi chú duy nhất của kho).
- Tag phát hành: `forPhan-vX.Y.Z`. Chỉ phát hành khi cổng phát hành đủ 4 biên nhận: biên dịch TV, OHLC thô đúng nguồn, so sánh với secPhan, walk-forward.

## Thư mục

| Đường dẫn | Nội dung |
|---|---|
| `tradingview/forPhan.pine` | Mã chỉ báo forPhan |
| `nghien-cuu/forphan_*.py` | Event engine, evaluator, mô hình rủi ro, chính sách chế độ, thí nghiệm, walk-forward, cổng phát hành; `forphan_backtest_protocol.md` |
| `nghien-cuu/ket-qua/` | Kết quả proxy (nhãn PROXY, không mở cổng phát hành) |
| `scripts/` | `build.py` (kiểm tra + đóng gói), `forphan_gate_report.py`, `download_binance_ohlc.py`, `compare_signal_exports.py` |
| `kiem-thu/chi-bao/` | Test và biên bản biên dịch TV (`native-forphan-*.json`) |
| `../du-lieu/binance/` | OHLC thô Binance BTCUSDT/ETHUSDT 15m → 45m (dữ liệu dùng chung) |

## Kiểm tra

```
python3 -m pip install -r forPhan/requirements-research.txt
python3 forPhan/scripts/build.py --output out-forphan
python3 forPhan/scripts/forphan_gate_report.py
```

`build.py` kiểm số bản khớp giữa Pine/README/LICH-SU/LOGIC, chạy test và báo cổng phát hành; không phải trình biên dịch Pine (biên dịch phải làm trong TradingView).

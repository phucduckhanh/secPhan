# Ma trận tham số nghiên cứu

Mỗi ô là ATR length / hệ số Supertrend khởi đầu. Dấu † chỉ có đối chiếu tín hiệu Pine trong mẫu. Dấu ‡ chỉ có walk-forward Supertrend mô phỏng trên Binance. Dấu § là walk-forward bộ lọc mô phỏng từ cặp Pine. Dấu ◇ là bộ lọc Lab chạy native. Các tham số khởi đầu chưa được phê duyệt ngoài mẫu.

| Nguồn | 1m | 5m | 15m | 45m | 1h | 4h | 1D | 1W |
|---|---|---|---|---|---|---|---|---|
| OANDA:XAUUSD | 10/3 | 10/3 | 10/3 | 14/2 [†](doi-chieu/forphan-native-xauusd-45m-20261218.json) [§](doi-chieu/forphan-multimarket-filter-wf-20261218.json) | 10/3 | 10/3 | 10/3 | 10/3 |
| OANDA:XAGUSD | 10/3 | 10/3 | 10/3 | 7/3 | 10/3 | 10/3 | 10/3 | 10/3 |
| BINANCE:BTCUSDT | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 10/2.5 [†](doi-chieu/forphan-native-btcusdt-45m-20261218.json) [‡](doi-chieu/binance-chart-walk-forward-20261218.json) [§](doi-chieu/forphan-multimarket-filter-wf-20261218.json) [◇](doi-chieu/forphan-lab-native-btcusdt-45m-20261218.json) | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) |
| BINANCE:ETHUSDT | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 14/2 [†](doi-chieu/forphan-native-ethusdt-45m-20261218.json) [‡](doi-chieu/binance-chart-walk-forward-20261218.json) [§](doi-chieu/forphan-multimarket-filter-wf-20261218.json) | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) |
| BINANCE:SOLUSDT | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 10/2.5 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) | 10/3 [‡](doi-chieu/binance-chart-walk-forward-20261218.json) |
| OANDA:EURUSD | 10/3 | 10/3 | 10/3 | 10/3 | 10/3 | 10/3 | 10/3 | 10/3 |
| OANDA:GBPUSD | 10/3 | 10/3 | 10/3 | 10/3 | 10/3 | 10/3 | 10/3 | 10/3 |
| OANDA:USDJPY | 10/3 | 10/3 | 10/3 | 10/3 | 10/3 | 10/3 | 10/3 | 10/3 |
| OANDA:SPX500USD | 10/3 | 10/3 | 10/3 | 10/3 | 10/3 | 20/5 | 10/3 | 10/3 |
| OANDA:NAS100USD | 10/3 | 10/3 | 10/3 | 10/3 | 10/3 | 20/5 | 10/3 | 10/3 |
| BATS:AAPL | 10/3 | 10/3 | 10/3 | 10/3 | 10/3 | 20/5 [†](doi-chieu/forphan-native-aapl-4h-20261218.json) [§](doi-chieu/forphan-multimarket-filter-wf-20261218.json) | 10/3 [†](doi-chieu/forphan-native-aapl-1d-20261218.json) [§](doi-chieu/forphan-multimarket-filter-wf-20261218.json) | 10/3 |
| BATS:NVDA | 10/3 | 10/3 | 10/3 | 10/3 | 10/3 | 20/5 [†](doi-chieu/forphan-native-nvda-4h-20261218.json) [§](doi-chieu/forphan-multimarket-filter-wf-20261218.json) | 10/3 [†](doi-chieu/forphan-native-nvda-1d-20261218.json) [§](doi-chieu/forphan-multimarket-filter-wf-20261218.json) | 10/3 |

Nguồn tham số là [danh mục nghiên cứu](../forPhan/nghien-cuu/forphan_research_catalog.py). Kiểm tra từng nguồn, chi phí, validation và OOS trước khi chọn mặc định. [Dữ liệu máy đọc](ma-tran-nghien-cuu.json) giữ trạng thái khảo sát và mã băm.

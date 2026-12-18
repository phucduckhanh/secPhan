#!/usr/bin/env python3
"""Build a source-labelled stock research universe, not a trading recommendation."""
import argparse
import csv
import io
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / 'cau-hinh/danh-muc-co-phieu.json'
SNAPSHOT = ROOT / 'docs/kiem-chung-1.4.0/tv-liquidity-2026-12-13.json'
REPORT = ROOT / 'docs/DANH-MUC-TV.md'
WATCHLIST = ROOT / 'tradingview/secPhan-co-phieu-TV.txt'
EXPORT = ROOT / 'docs/kiem-chung-1.4.0/tv-stock-candidates.csv'


def load_rows(catalog, snapshot):
    if catalog.get('primary_source') != 'TradingView':
        raise ValueError('Research source must be TradingView')
    groups = {g['id']: g for g in catalog['research_groups']}
    stocks = catalog['stocks']
    symbols = [s['symbol'] for s in stocks]
    if len(symbols) != len(set(symbols)):
        raise ValueError('Duplicate symbol in catalog')
    observations = {o['symbol']: o for o in snapshot['observations']}
    if len(observations) != len(snapshot['observations']) or set(observations) != set(symbols):
        raise ValueError('Observation coverage differs from catalog')
    rows = []
    for s in stocks:
        if s['research_group'] not in groups:
            raise ValueError('Unknown group: ' + s['symbol'])
        o = observations[s['symbol']]
        if o['reference_symbol'] != s['reference_symbol']:
            raise ValueError('Reference mismatch: ' + s['symbol'])
        if not o.get('actual_feed_label') or not o.get('last_update_display'):
            raise ValueError('Missing source/time: ' + s['symbol'])
        for name in ['price_usd', 'avg_volume_30d_display', 'volume_display']:
            if not isinstance(o[name], (int, float)) or not math.isfinite(o[name]) or o[name] <= 0:
                raise ValueError('Invalid observed metric: ' + s['symbol'] + '/' + name)
        group = groups[s['research_group']]
        # This is explicitly a proxy, NOT mean(close * volume) and NOT CFD liquidity.
        proxy = o['price_usd'] * o['avg_volume_30d_display']
        screen = proxy >= catalog['liquidity_screen']['min_price_times_avg_volume_usd']
        rows.append(dict(s, **o, group_name=group['name'], group_order=group['order'],
                         liquidity_proxy_usd=round(proxy, 2), liquidity_screen_pass=screen,
                         stability_status='pending', performance_status='pending',
                         profit_rank=None, selected_parameters=None))
    return sorted(rows, key=lambda r: (r['group_order'], -r['liquidity_proxy_usd'], r['symbol']))


def render(catalog, snapshot, rows):
    lines = [
        '# Danh mục cổ phiếu nghiên cứu trên TradingView', '',
        '**Chỉ dùng dữ liệu TradingView.** Danh mục ban đầu gồm **%d mã**, chia **%d nhóm nghiên cứu**. '
        'Thứ tự trong từng nhóm dựa vào thanh khoản tham chiếu, chưa phải xếp hạng hiệu quả chiến lược.' % (
            len(rows), len(catalog['research_groups'])), '',
        'Quan sát giao diện TV ngày 13/12/2026, kết thúc 16:35:55 giờ Việt Nam. '
        'Trang ghi cập nhật cuối 12/12 lúc 07:51–07:59 GMT+7, thị trường đóng. '
        'AVG30 là số Avg. volume (30D) do TV hiển thị và làm tròn; không tự suy ngày giao dịch hoặc trộn với Rel vol của Screener.', '',
        'Nguồn đo: [TradingView Screener](https://www.tradingview.com/screener/) và trang từng mã. '
        'Các trang quan sát ghi **NASDAQ/NYSE by Cboe One**. '
        '[TV giải thích nguồn cổ phiếu Mỹ mặc định]('
        'https://www.tradingview.com/support/solutions/43000473924-is-us-stock-market-data-free-by-default/). '
        'Nguồn trên trang số liệu này không tự chứng minh nguồn lịch sử của một chart khác; mỗi phép thử phải ghi lại nguồn thực.', '',
        '| Nhóm nghiên cứu | Mã / trang nguồn TV | AVG30 (triệu) | Giá × AVG30 (tỷ USD, xấp xỉ) |',
        '| --- | --- | ---: | ---: |',
    ]
    for r in rows:
        lines.append('| %s | [%s](%s) | %.2f | %.2f |' % (
            r['group_name'], r['reference_symbol'], r['url'],
            r['avg_volume_30d_display'] / 1e6, r['liquidity_proxy_usd'] / 1e9))
    lines += ['',
        'Giá × AVG30 = giá cuối hiển thị × KL bình quân 30D; đây là đại lượng xấp xỉ, '
        'không phải giá trị giao dịch bình quân 30 phiên. Ngưỡng khảo sát ban đầu 100 triệu USD: '
        '%d/%d mã vượt ngưỡng. Ảnh chụp số liệu không chứng minh giá/KL ổn định hoặc lợi nhuận tối ưu.' % (
            sum(r['liquidity_screen_pass'] for r in rows), len(rows)), '',
        'Cấu trúc: loại thị trường → ngành → nhóm → mã → nguồn TV/khung/phiên. '
        'Bán dẫn tách phần mềm; ngân hàng tách thanh toán; dịch vụ y tế tách dược. '
        'Nhãn ngành của TV được lưu riêng với nhóm nghiên cứu secPhan. Nhóm chỉ có một mã chưa đủ để suy tham số ngành. '
        'Giữ năm nhóm thị trường đã thống nhất; danh mục này thuộc Mỹ + Chỉ số. VN nghiên cứu sau cùng.', '',
        'Thanh khoản ổn định cần đo ít nhất 60 phiên cùng nguồn: trung vị/phân vị thấp giá trị giao dịch ngày, '
        'độ phân tán KL, ATR/giá, gap mở cửa/ATR, tỷ lệ thiếu nến. Tách phiên chính/ngoài giờ và các phiên báo cáo. '
        'KL cao không tự đồng nghĩa giá ít nhiễu.', '',
        'Tôn chỉ chọn tham số: thống kê trên TV theo từng nhóm và từng mã, đối chiếu mốc chuẩn trước khi thay. '
        'Đo kỳ vọng biến động giá/ATR mỗi lệnh, PF, sụt giảm, số lần đảo sai, độ trễ và cơ hội bỏ lỡ. '
        'Chia thời gian phát triển → xác nhận → giữ lại, khóa lựa chọn trước khi xem tập giữ lại; '
        'không dùng cửa sổ đã xem làm bằng chứng ngoài mẫu mới. Ngưỡng xét ban đầu 30 lệnh đóng mỗi giai đoạn '
        'xác nhận/giữ lại là quy tắc vận hành, chưa phải chứng minh thống kê. '
        'Chỉ so cùng nguồn/khung/chiều giao dịch và quy tắc khớp; chưa có kết quả đủ điều kiện thì '
        'profit_rank/selected_parameters giữ null.', '',
        'Mỗi bộ tham số riêng phải cải thiện bền qua nhiều giai đoạn và vùng tham số lân cận. '
        'Chưa đủ bằng chứng thì kế thừa mức đã kiểm của nhóm hoặc giữ mốc chuẩn và ghi rõ. '
        'Không áp một bộ chung rồi gọi là tối ưu cho mọi cổ phiếu. Cá nhân hoá mặc định bật khi thuật toán riêng '
        'được đưa vào sản phẩm; tắt trả cách chuẩn. Trạng thái chưa nghiên cứu không được giả thành cấu hình đã duyệt.', '',
        'Nến, giá và KL trong một phép tính phải cùng nhà cung cấp trên TV; tín hiệu xác nhận dùng nến đã đóng. '
        'TV là nền tảng có nhiều nguồn, nên phải ghi provider:ticker, loại KL (cổ phiếu/tick/thiếu), '
        'khung, phiên và khoảng dữ liệu; không xem mọi nguồn trên TV là giống nhau.', '',
        '[Watchlist cổ phiếu TV](../tradingview/secPhan-co-phieu-TV.txt) tách khỏi danh sách 22 mã đang dùng; '
        'giữ thứ tự nghiên cứu ưu tiên EURUSD/XAUUSD/XAGUSD/ETH/BTC. '
        'Không thêm dữ liệu từ sàn giao dịch ngoài TV hoặc tích hợp tài khoản vào phạm vi này.', '',
        'Bằng chứng: [JSON nguồn](kiem-chung-1.4.0/tv-liquidity-2026-12-13.json), '
        '[CSV danh mục](kiem-chung-1.4.0/tv-stock-candidates.csv), '
        '[cấu hình nhóm](../cau-hinh/danh-muc-co-phieu.json). '
        'Tái tạo bằng `python3 scripts/stock_catalog.py`; thêm `--check` để kiểm tệp sinh.',
    ]
    return '\n'.join(lines) + '\n'


def artifacts(catalog, snapshot):
    rows = load_rows(catalog, snapshot)
    fields = ['group_name', 'symbol', 'reference_symbol', 'screener_sector',
              'avg_volume_30d_display', 'price_usd', 'liquidity_proxy_usd', 'liquidity_screen_pass',
              'actual_feed_label', 'last_update_display', 'stability_status', 'performance_status',
              'profit_rank', 'selected_parameters']
    out = io.StringIO(newline='')
    writer = csv.DictWriter(out, fieldnames=fields, extrasaction='ignore', lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return {REPORT: render(catalog, snapshot, rows),
            WATCHLIST: '\n'.join(r['reference_symbol'] for r in rows) + '\n', EXPORT: out.getvalue()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    catalog = json.loads(CATALOG.read_text())
    snapshot = json.loads(SNAPSHOT.read_text())
    for path, content in artifacts(catalog, snapshot).items():
        if args.check:
            if not path.exists() or path.read_text() != content:
                raise SystemExit('Stale generated catalog: ' + str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
    print(str(len(catalog['stocks'])) + '-source stock catalog ' + ('checked' if args.check else 'generated') + '; performance pending')


if __name__ == '__main__':
    main()

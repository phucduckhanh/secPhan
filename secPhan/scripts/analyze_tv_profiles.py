#!/usr/bin/env python3
"""Parse visible TV study captures and report calibration evidence without inventing fills."""
import csv
import argparse
import hashlib
import io
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROOF = ROOT / 'docs/kiem-chung-1.4.0'
MODELS = {'ST%d/%d' % (n, f) for n in (7, 10, 14) for f in (2, 3, 4)}


def pairs(line):
    return dict(item.split('=', 1) for item in line.split(';'))


def parse(path):
    records = []
    for block in path.read_text().split('SEC_PHAN_TV_PROFILES\n')[1:]:
        lines = block.strip().splitlines()
        meta = dict(pairs(lines[0]), **pairs(lines[1]))
        metrics = {}
        for line in lines[3:]:
            if len(line) > 2 and line[0] in '012' and line[1] == ';':
                cells = line.split(';')
                if len(cells) != 11:
                    raise ValueError('Incomplete model row')
                phase, model = int(cells[0]), cells[1]
                if (phase, model) in metrics or model not in MODELS:
                    raise ValueError('Duplicate or unknown model row')
                numbers = [float(x) for x in cells[2:]]
                if any(not math.isfinite(n) for i, n in enumerate(numbers) if i != 2):
                    raise ValueError('Missing count or result')
                metrics[phase, model] = dict(zip(
                    ['n', 'avg_atr', 'pf', 'sum_atr', 'dd_closed_atr', 'noise3', 'mfe_atr', 'mae_atr', 'cross_fold_excluded'], numbers))
        if len(metrics) != 27:
            raise ValueError('Expected all 27 phase/model rows')
        liquidity = next((pairs(line[4:]) for line in lines if line.startswith('D60;')), None)
        if liquidity:
            liquidity = {k: float(v) for k, v in liquidity.items()}
        records.append(dict(meta=meta, metrics=metrics, liquidity=liquidity, source_file=path.name))
    return records


def select_validation(record):
    # Selection ONLY reads phase 1. Phase 2 is reported separately after locking.
    return max(sorted(MODELS), key=lambda model: (
        record['metrics'][1, model]['sum_atr'],
        -record['metrics'][1, model]['dd_closed_atr'], model == 'ST10/3'))


def provisional_models(record):
    """Exploratory screening of ALL viewed segments; not untouched OOS approval."""
    metrics = record['metrics']
    eligible = []
    for model in sorted(MODELS - {'ST10/3'}):
        x = [metrics[f, model] for f in range(3)]
        b = [metrics[f, 'ST10/3'] for f in range(3)]
        passed = x[0]['n'] >= 50 and x[0]['avg_atr'] > 0 and x[0]['pf'] >= 1.05
        passed = passed and all(
            x[f]['n'] >= 15 and x[f]['avg_atr'] > 0 and x[f]['pf'] >= 1.1
            and x[f]['sum_atr'] >= b[f]['sum_atr']
            and x[f]['dd_closed_atr'] <= 1.05 * b[f]['dd_closed_atr']
            and x[f]['noise3'] <= b[f]['noise3'] + 1
            and x[f]['noise3']/x[f]['n'] <= b[f]['noise3']/b[f]['n'] + 0.10
            for f in [1, 2])
        passed = passed and x[0]['noise3']/x[0]['n'] <= b[0]['noise3']/b[0]['n'] + 0.05
        if passed:
            eligible.append(model)
    return eligible


def registry(records):
    profiles = []
    for record in records:
        eligible = provisional_models(record)
        if not eligible:
            continue
        model = max(eligible, key=lambda n: record['metrics'][1, n]['sum_atr'])
        period, factor = (int(x) for x in model[2:].split('/'))
        profiles.append(dict(source=record['meta']['SRC'], timeframe=record['meta']['TF'],
            session=record['meta']['SESSION'], side=record['meta']['SIDE'],
            st_atr=period, st_factor=factor, status='exploratory_default',
            untouched_oos_verified=False, last_closed_used=record['meta']['LAST_CLOSED'],
            source_file=record['source_file'], eligible_models=eligible,
            baseline={str(f): record['metrics'][f, 'ST10/3'] for f in range(3)},
            selected={str(f): record['metrics'][f, model] for f in range(3)}))
    return dict(schema_version=1, source='TradingView only', as_of='2026-12-13',
        default_enabled=True, kind='exploratory calibration, NOT optimal-profit certification',
        policy=dict(train_min_n=50, train_min_pf=1.05, recent_min_n_each=15,
            recent_min_pf=1.1, all_phase_expectancy_positive=True,
            recent_sum_not_below_baseline=True, recent_dd_max_baseline_ratio=1.05,
            recent_noise3_max_extra_count=1, recent_noise3_max_extra_rate=0.10,
            train_noise3_max_extra_rate=0.05,
            selection='Highest validation SUM_ATR among models passing all VIEWED phase gates'),
        manual_checks=['Stock calibration used As traded, not dividend-adjusted; Pine does not automatically detect adjustment mode'],
        restrictions=['Exact provider:ticker / timeframe / regular session / tested side / standard chart',
            'Reference filter OFF and separate LTF exit OFF',
            'All three viewed phases used for screening; no untouched OOS claim',
            'Recomputed Pine history with frozen selected parameters is a what-if replay',
            'Other indicators retain reference defaults; not certified optimised',
            'Unsupported contexts inherit manual/reference parameters',
            'Forward monitoring and larger untouched samples required before stronger status'],
        profiles=profiles)


def render(records, catalog):
    stocks = {s['symbol']: s for s in catalog['stocks']}
    groups = {g['id']: g for g in catalog['research_groups']}
    lines = ['# Kết quả khảo sát tham số trực tiếp trên TradingView', '',
        '**51 nguồn/mã/khung, 9 bộ Supertrend, 3 giai đoạn = 1.377 dòng thống kê.** '
        'Gồm31 cổ phiếu khung1D và EURUSD/XAUUSD/XAGUSD/ETH/BTC ở1m/5m/15m/45m. '
        'Chỉ dữ liệuTV; mọi chart quan sát có nhãnIndicative data. Đây là khảo sát trên nguồn tài khoản đang được cấp, '
        'chưa chứng nhận dữ liệu thời gian thực/nguồn chính thống đủ quyền.', '',
        'Nguồn phép thử: `nghien-cuu/tradingview_profiles.pine`, commit7bcd116. '
        'ST ATR7/10/14 × hệ số2/3/4; vào/thoát mở nến sau tín hiệu đóng, thoát khiST đảo. '
        'Cổ phiếuBUY/THOÁT, mã khác hai chiều. Chuẩn hoá kết quả theoATR14 tại tín hiệu vào; '
        'không tính tiền, phí hoặc giả định danh mục đầu tư. Sụt giảm chỉ tính chuỗi lệnh đóng; '
        'Noise3 chỉ đếm lệnh lỗ đảo trong3 nến, không đại diện toàn bộ nhiễu.', '',
        'Chia70/15/15 theo số nến tải, warmup200, loại lệnh cắt ranh giới/chưa thoát. '
        'Độ dài và ngày bắt đầu khác theo nguồn/mã, có trong bằng chứng gốc. '
        'Không cộng các mã khác cửa sổ thành một kiểm chứng ngành đồng thời. '
        'Cửa sổ giữ lại đã được xem trong khảo sát nên không gọi là ngoài mẫu chưa đụng.', '',
        'Cộtứngviên chọn tổng biến độngATR cao nhất ởtập xácnhận, khóa lựa chọn rồi báo kết quả đoạn sau. '
        'Đây là phép đo độ bền, không tự áp tham số thắng vào sản phẩm. '
        'Ngưỡng ban đầu30 lệnh mỗi đoạn xácnhận/giữlại chưa đủ ởphần lớn trường hợp. '
        'Các chỉ sốRSI/WaveTrend/EMA/TP chưa được xác nhận đã tối ưu từ lướiST này.', '',
        '| Nguồn / mã | Khung | ST10/3: N xácnhận / sau | ST10/3: TB ATR xácnhận / sau | Ứng viên theo xácnhận | TB ATR đoạn sau của ứng viên |',
        '| --- | --- | ---: | ---: | --- | ---: |']
    deteriorated = 0
    lower_than_baseline = 0
    eligible = 0
    for r in records:
        model = select_validation(r)
        m = r['metrics']
        v, h = m[1, model], m[2, model]
        bv, bh = m[1, 'ST10/3'], m[2, 'ST10/3']
        deteriorated += h['sum_atr'] < 0
        lower_than_baseline += h['sum_atr'] < bh['sum_atr']
        eligible += v['n'] >= 30 and h['n'] >= 30 and v['avg_atr'] > 0 and h['avg_atr'] > 0
        lines.append('| %s | %s | %d / %d | %.3f / %.3f | %s | %.3f |' % (
            r['meta']['SRC'], r['meta']['TF'], bv['n'], bh['n'], bv['avg_atr'], bh['avg_atr'], model, h['avg_atr']))
    lines += ['',
        'Kết quả chọn theo xácnhận: **%d/51 ứng viên âm ởđoạn sau; %d/51 thấp hơn tổngATR củaST10/3 ởđoạn sau**. '
        '%d/51 đạt đồng thời30 lệnh mỗi đoạn và kỳ vọng dương ởcả hai đoạn; '
        'đạt ngưỡng này cũng chưa thay cho kiểm cuốn chiếu/nguồn/phản ứng realtime.' % (
            deteriorated, lower_than_baseline, eligible), '',
        'Ví dụ khác biệt: NVDA1D chọnST10/2 theo xácnhận nhưng đoạn sau yếu hơn10/3; '
        'EURUSD45m chọnST7/2 theo xácnhận nhưng đoạn sau âm. '
        'XAUUSD45m có ứng viên7/3 và14/2 đáng kiểm tiếp; không áp kết quả này choXAGUSD hoặc mọi khung. '
        'Các ví dụ đều là phát hiện trong tập đã xem, chưa là mặc định tối ưu.', '',
        'Đặc thù từng cổ phiếu từ60 phiên trên đúng nguồnBATS1D, giá trị thực `mean(close×volume)` '
        'khác đại lượnggiá×AVG30 ởdanh mục ban đầu. CV = độ lệch chuẩnKL / KL bình quân; '
        'CV thấp hơn thể hiện KL đều hơn trong cửa sổ này. ATR% đo biên biến động, không là chỉ số lợi nhuận.', '',
        '| Nhóm | Mã TV | AVG giá×KL 60D (tỷ USD) | CV KL60 | ATR14/giá % | Gap/ATR TB60 |',
        '| --- | --- | ---: | ---: | ---: | ---: |']
    stock_records = [r for r in records if r['liquidity']]
    stock_records.sort(key=lambda r: (groups[stocks[r['meta']['SRC'].split(':')[1]]['research_group']]['order'],
                                      -r['liquidity']['AVG_CLOSE_X_VOL']))
    for r in stock_records:
        l = r['liquidity']
        symbol = r['meta']['SRC'].split(':')[1]
        group = groups[stocks[symbol]['research_group']]['name']
        lines.append('| %s | %s | %.2f | %.3f | %.3f | %.3f |' % (
            group, r['meta']['SRC'], l['AVG_CLOSE_X_VOL'] / 1e9, l['VOL_CV'], l['ATR14_PCT'], l['AVG_GAP_ATR']))
    lines += ['',
        'Ứng dụng: tách ngành/nhóm để hình thành giả thuyết, sau đó kiểm riêng từng mã/nguồn/khung. '
        'Mã thiếu mẫu không được mang tham số của mã cùng ngành sang rồi gọi đã tối ưu. '
        'Bản1.4.0 có lựa chọn Cá nhân hoá khảo sát, mặc định bật theo yêu cầu; '
        'tắt hoặc ngoài phạm vi hồ sơ dùng mốc chuẩn/tay. '
        'Các thay đổi giao diện không được mô tả thành đã tăng lợi nhuận.', '',
        'Bằng chứng gốc: [cổ phiếu](kiem-chung-1.4.0/tv-profiles-stocks-2026-12-13.txt), '
        '[năm mã/bốn khung](kiem-chung-1.4.0/tv-profiles-core-2026-12-13.txt). '
        'Tái tạo báo cáo/CSV bằng `python3 scripts/analyze_tv_profiles.py`.', '']
    return '\n'.join(lines)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    paths = [PROOF / ('tv-profiles-' + part + '-2026-12-13.txt') for part in ['core', 'stocks']]
    records = [record for path in paths for record in parse(path)]
    keys = [(r['meta']['SRC'], r['meta']['TF']) for r in records]
    if len(keys) != 51 or len(set(keys)) != 51:
        raise SystemExit('Expected 51 unique TV contexts')
    fields = ['source', 'timeframe', 'session', 'side', 'bars', 'from', 'validation', 'holdout', 'last_closed',
              'phase', 'model', 'n', 'avg_atr', 'pf', 'sum_atr', 'dd_closed_atr', 'noise3', 'mfe_atr', 'mae_atr', 'cross_fold_excluded']
    buf = io.StringIO(newline='')
    w = csv.DictWriter(buf, fieldnames=fields, lineterminator='\n')
    w.writeheader()
    for r in records:
        m = r['meta']
        base = dict(zip(fields[:9], [m[k] for k in ['SRC', 'TF', 'SESSION', 'SIDE', 'BARS', 'FROM', 'VALIDATION', 'HOLDOUT', 'LAST_CLOSED']]))
        for (phase, model), values in sorted(r['metrics'].items()):
            clean = {k: v if math.isfinite(v) else None for k, v in values.items()}
            w.writerow(dict(base, phase=phase, model=model, **clean))
    artifacts={PROOF / 'tv-profile-results.csv':buf.getvalue()}
    catalog = json.loads((ROOT / 'cau-hinh/danh-muc-co-phieu.json').read_text())
    report=render(records,catalog)
    selected = registry(records)
    report+='\nMặc định khảo sát có lựa chọn: **Cá nhân hoá**, bật mặc định; tắt dùng tham số tay. '
    report+='Sàng cả ba đoạn đã xem theo tiêu chí trongJSON, chọn tổngATR xácnhận cao nhất trong các bộ qua sàng. '
    report+='Đây là mức thử nghiệm, khác ngưỡng kiểm chứng mạnh30 lệnh mỗi đoạn. Chưa có kết quả theo dõi giai đoạn mới.\n\n'
    report+='| Đúng nguồn/mã/khung | ST khảo sát | N xác nhận/sau | TổngATR khảo sát xác nhận/sau | DD đóng xác nhận/sau |\n| --- | --- | ---: | ---: | ---: |\n'
    for p in selected['profiles']:
        v,h=p['selected']['1'],p['selected']['2']
        report+='| %s %s | %d/%d | %d/%d | %.2f/%.2f | %.2f/%.2f |\n' % (p['source'],p['timeframe'],p['st_atr'],p['st_factor'],v['n'],h['n'],v['sum_atr'],h['sum_atr'],v['dd_closed_atr'],h['dd_closed_atr'])
    report+='\nChỉ biểu đồ chuẩn, đúng phiênregular/chiều đã đo, lọc tham chiếu và thoátLTF riêngtắt. Ngoài phạm vi dùng cơ sở. '
    report+='Lịch sửPine với hồ sơ cố định mới là tái mô phỏng; không là ngoài mẫu. [Hồ sơ và tiêu chí](../cau-hinh/ho-so-tham-so-tv.json).\n'
    artifacts[ROOT/'cau-hinh/ho-so-tham-so-tv.json']=json.dumps(selected,ensure_ascii=False,indent=2)+'\n'
    receipt = dict(kind='TV native visible aggregate research, exploratory', contexts=len(records), model_phase_rows=len(records)*27,
                   research_source_commit='7bcd116cd0d03370f70e2724c3ff18d8e4a95260',
                   research_source_sha256=hashlib.sha256((ROOT / 'nghien-cuu/tradingview_profiles.pine').read_bytes()).hexdigest(),
                   production_parameters_approved=[],
                   exploratory_default_contexts=[p['source']+'/'+p['timeframe'] for p in selected['profiles']],
                   data_labels=['Indicative data', 'Stocks served as BATS / Cboe One; as traded, no dividend adjustment'],
                   raw_sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    artifacts[PROOF/'tv-profile-scope.json']=json.dumps(receipt,ensure_ascii=False,indent=2)+'\n'
    early_path=PROOF/'tv-early-core-2026-12-13.txt'
    early=[]
    for block in early_path.read_text().split('SEC_PHAN_TV_RESEARCH\n')[1:]:
        lines=block.strip().splitlines();meta=pairs(lines[0]);models={}
        for line in lines[2:]:
            cells=line.split(';')
            if len(cells)==7:
                models[cells[0]]=dict(zip(['n','avg_r','win_pct','sum_r','dd_r','ambiguous'],[float(x) for x in cells[1:]]))
        if len(models)!=9:raise ValueError('Incomplete early-entry capture')
        early.append(dict(meta=meta,models=models))
    if len(early)!=20:raise ValueError('Expected20 early contexts')
    fields=['source','timeframe','benchmark','test_start','last_closed','model','n','avg_r','win_pct','sum_r','dd_r','ambiguous']
    buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=fields,lineterminator='\n');w.writeheader()
    report+='\nPhép thử vào sớm:20 ngữ cảnh ×9 ý tưởng, cùngSL2ATR/TP3ATR của khungbenchmark đã đóng, '
    report+='mở nến kế, giới hạn12 giờ giao dịch theo sốnến; chạmSL/TP cùngnến tínhSL trước. '
    report+='Khác cách thoátST/TP động của sản phẩm, nên chưa dùng để tự đổi điều kiện vào sớm. '
    report+='Các số liệu của khung/nguồn chồng nhau không cộng thành lợi nhuận độc lập.\n\n'
    report+='| Nguồn/khung | STbenchmark: N/TB R | STlocal+MA co: N/TB R | Hồi RSI/WT: N/TB R |\n| --- | ---: | ---: | ---: |\n'
    for r in early:
        m=r['meta']
        for name,metrics in r['models'].items():
            w.writerow(dict(source=m['SRC'],timeframe=m['TF'],benchmark=m['BENCH'],test_start=m['TEST_START'],last_closed=m['LAST_CLOSED'],model=name,**{k:v if math.isfinite(v) else None for k,v in metrics.items()}))
        a,b,c=[r['models'][name] for name in ['ST benchmark','ST local + MA co','RSI/WT recovery']]
        cells=['%d/%s' % (x['n'], '%.3f' % x['avg_r'] if math.isfinite(x['avg_r']) else '—') for x in [a,b,c]]
        report+='| %s %s | %s | %s | %s |\n' % (m['SRC'],m['TF'],*cells)
    report+='\nN nhỏ không thể xác nhận tỉ lệ thắng. LọcMA co có thể bỏ nhịp; chưa áp như cửa bắt buộc. '
    report+='[Bằng chứng vào sớm](kiem-chung-1.4.0/tv-early-core-2026-12-13.txt), [CSV](kiem-chung-1.4.0/tv-early-results.csv).\n'
    artifacts[PROOF/'tv-early-results.csv']=buf.getvalue()
    # Editorial spacing only; source identifiers and numeric cells are unchanged.
    for a,b in {'Gồm31':'Gồm 31','khung1D':'khung 1D','ở1m':'ở 1m','dữ liệuTV':'dữ liệu TV','nhãnIndicative':'nhãn Indicative','commit7bcd116':'commit 7bcd116','ST ATR7':'ST ATR 7','hệ số2':'hệ số 2','khiST':'khi ST','phiếuBUY':'phiếu BUY','theoATR':'theo ATR','trong3':'trong 3','Chia70':'Chia 70','warmup200':'warmup 200','Cộtứngviên':'Cột ứng viên','ởtập':'ở tập','xácnhận':'xác nhận','đoạn30':'đoạn 30','đầu30':'đầu 30','ởphần':'ở phần','chỉ sốRSI':'chỉ số RSI','lướiST':'lưới ST','ởđoạn':'ở đoạn','tổngATR':'tổng ATR','củaST':'của ST','thời30':'thời 30','ởcả':'ở cả','NVDA1D':'NVDA 1D','chọnST':'chọn ST','hơn10/3':'hơn 10/3','EURUSD45m':'EURUSD 45m','XAUUSD45m':'XAUUSD 45m','viên7':'viên 7','và14/2':'và 14/2','choXAGUSD':'cho XAGUSD','từ60':'từ 60','nguồnBATS1D':'nguồn BATS 1D','lượnggiá':'lượng giá','ởdanh':'ở danh','bản1.4':'bản 1.4','Bản1.4':'Bản 1.4','bật; tắt':'bật; tắt','phiênregular':'phiên regular','thoátLTF':'thoát LTF','riêngtắt':'riêng tắt','Lịch sửPine':'Lịch sử Pine','cùngSL':'cùng SL','TP3ATR':'TP3ATR','khungbenchmark':'khung benchmark','hạn12':'hạn 12','sốnến':'số nến','chạmSL':'chạm SL','cùngnến':'cùng nến','tínhSL':'tính SL','thoátST':'thoát ST','LọcMA':'Lọc MA','tậpgiữlại':'tập giữ lại','1377':'1377'}.items():report=report.replace(a,b)
    artifacts[ROOT/'docs/KET-QUA-TV.md']=report
    for path,content in artifacts.items():
        if args.check:
            if not path.exists() or path.read_text()!=content:raise SystemExit('Stale research artifact: '+str(path.relative_to(ROOT)))
        else:path.write_text(content)
    print('51 contexts / 1377 rows; '+str(len(selected['profiles']))+' exploratory defaults; no strong OOS approval')


if __name__ == '__main__':
    main()

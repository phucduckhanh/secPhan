"""Source-contract checks and evaluation of pure Pine expressions.

Does not emulate Pine rollback, security() or its renderer; native chart review
is recorded separately. No test claims profitable or optimal parameters.
"""
import math
import re
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[2]
PINE = (ROOT/'tradingview/forPhan.pine').read_text()
VERSION = re.search(r'indicator\("forPhan v([0-9.]+)"', PINE).group(1)

def split_top(s, char):
    depth=0; quote=False; out=[]; start=0
    for i,c in enumerate(s):
        if c=='"' and (i==0 or s[i-1]!='\\'): quote=not quote
        if quote: continue
        if c=='(': depth+=1
        elif c==')': depth-=1
        elif c==char and depth==0: out.append(s[start:i]); start=i+1
    return out+[s[start:]]

def translate(s):
    # Recurse through parentheses first, preserving function argument commas.
    out=''; i=0
    while i<len(s):
        if s[i]=='"':
            j=i+1
            while j<len(s) and (s[j]!='"' or s[j-1]=='\\'): j+=1
            out+=s[i:j+1]; i=j+1
        elif s[i]=='(':
            depth=1; j=i+1; quote=False
            while depth:
                c=s[j]
                if c=='"' and s[j-1]!='\\': quote=not quote
                if not quote: depth += (c=='(')-(c==')')
                j+=1
            out+='('+','.join(translate(x) for x in split_top(s[i+1:j-1],','))+')'; i=j
        else: out+=s[i]; i+=1
    parts=split_top(out,'?')
    if len(parts)==1: return out
    condition=parts[0]; rest='?'.join(parts[1:]); depth=0; quote=False
    for i,c in enumerate(rest):
        if c=='"' and (i==0 or rest[i-1]!='\\'): quote=not quote
        if quote: continue
        if c=='?': depth+=1
        elif c==':':
            if depth: depth-=1
            else: return '('+translate(rest[:i])+' if '+condition+' else '+translate(rest[i+1:])+')'
    raise ValueError(s)

STR=SimpleNamespace(contains=lambda a,b:b in a, startswith=lambda a,b:a.startswith(b))
MATH=SimpleNamespace(abs=abs,min=min,max=max,floor=math.floor)
def expr(formula, **env):
    return eval(translate(formula), {'__builtins__':{}}, dict(str=STR,math=MATH,int=int,**env))
def assignment(name): return re.search(r'^'+name+r' = (.+)$',PINE,re.M).group(1)
def classify(kind,ticker,prefix,currency,root=''):
    env={'syminfo':SimpleNamespace(type=kind,ticker=ticker,prefix=prefix,currency=currency,root=root)}
    for k in ['isStock','isIndex','isVNMarket','isVN','isMetal','isCoin','isUSIndex','clsAuto']:
        env[k]=expr(assignment(k),**env)
    return env['clsAuto']

class Contract(unittest.TestCase):
    def test_overlay_uses_chart_price_scale_by_default(self):
        # A separate scale can detach drawings from the symbol when panning.
        # This source check cannot verify TradingView's saved Pin to Scale state.
        declaration = next(line for line in PINE.splitlines() if line.startswith('indicator('))
        self.assertRegex(declaration, r'\boverlay\s*=\s*true\b')
        self.assertNotRegex(declaration, r'\bscale\s*=')

    def test_only_price_series_are_visible_on_chart_scale(self):
        # Export codes and timestamps must never stretch the candle price scale.
        expected = {
            "forPhan output": "display.none",
            "forPhan export event code": "display.none",
            "forPhan export event price": "display.none",
            "forPhan export event time": "display.none",
            "Supertrend": "display.pane",
            "Supertrend đã đóng": "display.price_scale",
            "BUY / SELL": "display.price_scale",
            "SL": "display.price_scale",
            "TP": "display.price_scale",
            "EMA 50": "showEmaScale ? display.pane + display.price_scale : display.pane",
            "EMA 200": "showEmaScale ? display.pane + display.price_scale : display.pane",
        }
        found = {}
        for line in PINE.splitlines():
            if not line.startswith("plot("):
                continue
            args = split_top(line[5:-1], ",")
            title = args[1].strip().strip('"')
            display = next(a.strip()[len("display = "):] for a in args
                           if a.strip().startswith("display = "))
            self.assertNotIn(title, found)
            found[title] = display
        self.assertEqual(found, expected)

    def test_frame_cells_follow_table_text_size(self):
        self.assertIn('float cellWidth = tblWidth > 0 ? tblWidth * 0.74 / n : 5.5 * tScale', PINE)
        self.assertIn('tblWidth == 0 ? 6.4 * tScale : cellWidth * paneAspect', PINE)
        self.assertIn('tScale = tblSz == "Nhỏ" ? 0.75 : tblSz == "Lớn" ? 1.4 : 1.0', PINE)

    def test_five_groups_from_actual_expressions(self):
        cases=[('forex','EURUSD','OANDA','USD','',4),('forex','XAUUSD','OANDA','USD','',0),('forex','XAGUSD','OANDA','USD','',0),('futures','GC1!','COMEX','USD','GC',0),('crypto','BTCUSDT','BINANCE','USDT','',1),('cfd','ETHUSD','BROKER','USD','',1),('stock','SOL','NYSE','USD','',2),('stock','XAU','NYSE','USD','',2),('index','SPX','SP','USD','',2),('stock','FPT','HOSE','VND','',3),('index','VNINDEX','HOSE','VND','',3),('futures','VN30F1M','HNX','VND','',3),('forex','GBPJPY','OANDA','JPY','',4)]
        for *args,expected in cases:
            with self.subTest(args=args): self.assertEqual(classify(*args),expected)
    def test_cash_product_independent_of_group(self):
        self.assertTrue(expr(assignment('cashOnly'),isStock=True,cls=4))
        self.assertFalse(expr(assignment('cashOnly'),isStock=False,cls=2))
    def test_reference_defaults(self):
        for cls,sec,expected in [(0,60,'180'),(1,900,'240'),(2,2700,'D'),(3,60,'D'),(4,300,'180'),(0,14400,'D'),(1,86400,'W')]:
            self.assertEqual(expr(assignment('refAuto'),cls=cls,signalSec=sec),expected)
    def test_target_progress_real_expression(self):
        block=PINE.split('f_part(',1)[1].split('f_ptr(',1)[0]
        formula=block.strip().splitlines()[-1].strip()
        for side,entry,target,best,want in [(1,100,110,106,3),(1,100,110,111,5),(-1,100,90,94,3),(-1,100,90,89,5),(1,100,110,99,0),(1,100,100,120,0)]:
            self.assertEqual(expr(formula,s=side,e=entry,b=best,tp=target,dist=abs(target-entry)),want)
    def test_monotonic_target_actual_guard(self):
        guard=re.search(r'if (\(nt - target\) \* pos > 0)',PINE).group(1)
        for side,start,sequence in [(1,110,[108,113,111,118,116]),(-1,90,[92,87,89,82,84])]:
            current=start
            for candidate in sequence:
                old=current
                if expr(guard,nt=candidate,target=current,pos=side): current=candidate
                self.assertGreaterEqual((current-old)*side,0)
            self.assertEqual(current,118 if side==1 else 82)
    def test_touch_before_retarget_and_fixed_origin(self):
        self.assertLess(PINE.index('if canObserve'), PINE.index('if pos != 0 and barstate.isconfirmed'))
        self.assertIn('bar_index > entryBar',PINE)
        self.assertEqual(PINE.count('firstTarget := nt'),2)   # khung xem + vào theo 1m (1.5.0)
        self.assertEqual(PINE.count('maxPart := math.max'),2)
        self.assertIn('f_part(pos, entry, best, firstTarget)',PINE)
    def test_no_future_or_pre_entry_children(self):
        self.assertIn('tc > entryTime and tc <= timenow and not exitEvent',PINE)
        self.assertIn('[f_dir()[1], time_close[1]]',PINE)
        self.assertEqual(PINE.split('// HT/KC:')[0].count('lookahead = barmerge.lookahead_on, calc_bars_count = 1000'),2)
        self.assertIn('barstate.isconfirmed and flip',PINE)
    def test_ltf_confirm_still_profitable(self):
        self.assertIn('if ld == -pos and not hold and (px - entry) * pos > 0',PINE)
        # 1.8.0: mặc định Theo nhóm (đợt 4): Crypto + Ngoại tệ/CFD thoát nhỏ hơn 1 bậc, nhóm khác và hồ sơ riêng theo khung xem.
        self.assertIn('ltfIn = input.string("Theo nhóm (khuyến nghị)"',PINE)
        self.assertIn('ltfGroupOn = ltfByGroup and (forphanPolicyOn ? forphanSelectedRule == 1 : ((cls == 1 or cls == 4) and activeProfile == 0))',PINE)
    def test_display_defaults_and_source(self):
        self.assertIn('overlay = true, max_labels_count', PINE)
        self.assertIn('showHistory = input.bool(false',PINE)
        self.assertIn('showScale = input.bool(false',PINE)
        self.assertIn('showSTScale = input.bool(true',PINE)
        self.assertIn('filterRef = input.bool(false',PINE)
        self.assertIn('syminfo.prefix + ":" + syminfo.ticker',PINE)
        self.assertEqual(PINE.count('display = display.price_scale'),4)
        for i,tf in enumerate(['1','5','15','45']): self.assertIn('fTf%d = input.timeframe("%s"'%(i+1,tf),PINE)
        for i in range(1,7): self.assertIn('fOn%d = input.bool(true'%i,PINE)
        self.assertIn('fOn7 = input.bool(true',PINE)
        self.assertNotRegex(PINE,r'(?i)input\.[^\n]*(margin|ký quỹ|đòn bẩy)')
    def test_history_does_not_gate_events_or_settlement(self):
        self.assertNotIn('showHistory',PINE[PINE.index('bool canObserve'):PINE.index('// Cùng một luồng sự kiện')])
        self.assertNotIn('showT2',PINE[PINE.index('var int dayIndex'):PINE.index('ltf =')])
    def test_alerts_use_same_events(self):
        for event in ['buyEvent','sellEvent','exitEvent','tpEvent']:
            self.assertIn('alertcondition('+event+',',PINE)
        self.assertIn('varip array<string> sentAlerts',PINE)
        self.assertIn('not sentAlerts.includes(key)',PINE)
        self.assertIn('string prefix = "forPhan '+VERSION+' · "',PINE)

    def test_forphan_event_contract_is_explicit_and_complete(self):
        self.assertIn('f_eventId(string kind, int primaryTime, string detail) =>', PINE)
        for kind in ['CONFIRMED_ENTRY', 'CONFIRMED_EXIT', 'DATA_WARNING', 'TP_TOUCH']:
            self.assertIn('f_eventId("%s"' % kind, PINE)
        self.assertIn('"forPhan:" + kind + ":"', PINE)
        # The event identity must be the key passed to the de-duplication layer.
        self.assertGreaterEqual(PINE.count('f_notify(f_eventId('), 4)

    def test_forphan_modes_change_advisory_sensitivity_only(self):
        self.assertIn('forphanMode = input.string("Cân bằng"', PINE)
        self.assertIn('forphanMode == "Bắt nhịp mạnh" ? 10', PINE)
        self.assertIn('forphanMode == "Bảo toàn" ? 30', PINE)
        self.assertIn('forphanLongMomentum', PINE)
        self.assertIn('forphanShortMomentum', PINE)
        self.assertIn('không thay BUY/SELL lõi', PINE)

    def test_advisory_alerts_use_selected_breakout_length(self):
        self.assertEqual(PINE.count('" · phá " + str.tostring(forphanBreakoutLen)'), 2)
        self.assertNotIn("phá 20 nến · chưa xác nhận", PINE)

    def test_reentry_state_is_scoped_to_current_trend_and_position(self):
        block = PINE.split("// Discard an armed pullback", 1)[1].split("if not minuteMode and barstate.isconfirmed and flip", 1)[0]
        self.assertIn("pos != 0 or flip or trend != 1", block)
        self.assertIn("pos != 0 or flip or trend != -1", block)
        self.assertIn("not exitEvent and chartSideOn", block)
        self.assertIn('side != "Chỉ SELL"', block)
        self.assertIn('side != "Chỉ BUY"', block)
        self.assertIn("earlyBuyEvent and not (reEntryBuyEvent or reEntrySellEvent)", block)
        self.assertIn("earlySellEvent and not (reEntryBuyEvent or reEntrySellEvent)", block)

    def test_forphan_learns_secphan_210_type_timeframe_profiles(self):
        self.assertIn('cls == 2 and tf == "240" ? 3', PINE)
        self.assertIn('cls == 1 and tf == "45" ? 4', PINE)
        self.assertIn('f_pN(p) => p == 1 ? 14 : p == 2 ? 7 : p == 3 ? 20 : p == 4 ? 10 : stN', PINE)
        self.assertIn('f_pF(p) => p == 1 ? 2.0 : p == 2 ? 3.0 : p == 3 ? 5.0 : p == 4 ? 2.5 : stF', PINE)
        self.assertIn('theo loại · đợt 2.1.0', PINE)

    def test_early_signal_is_advisory_and_opt_in(self):
        self.assertIn('earlySignalOn = input.bool(false', PINE)
        early = PINE.split('earlyBuyEvent :=', 1)[1].split('if not minuteMode and barstate.isconfirmed and flip', 1)[0]
        self.assertIn('barstate.isconfirmed', early)
        self.assertIn('breakUp', early)
        self.assertIn('breakDown', early)
        self.assertIn('forphanLongMomentum', early)
        self.assertIn('forphanShortMomentum', early)
        self.assertNotIn('pos :=', early)
        self.assertIn('f_eventId("EARLY_ENTRY"', PINE)

    def test_continuation_signal_is_advisory_and_opt_in(self):
        self.assertIn('continuationSignalOn = input.bool(false', PINE)
        block = PINE.split('continuationBuyEvent :=', 1)[1].split('if not minuteMode and barstate.isconfirmed and flip', 1)[0]
        self.assertIn('pos == 1', block)
        self.assertIn('pos == -1', block)
        self.assertIn('barstate.isconfirmed', block)
        self.assertIn('breakUp', block)
        self.assertIn('breakDown', block)
        self.assertIn('forphanLongMomentum', block)
        self.assertIn('strongShort', block)
        self.assertNotIn('pos :=', block)
        self.assertIn('f_eventId("CONTINUATION"', PINE)

    def test_reentry_signal_requires_pullback_and_recovery(self):
        self.assertIn('reEntrySignalOn = input.bool(false', PINE)
        block = PINE.split('reEntryBuyEvent :=', 1)[1].split('if not minuteMode and barstate.isconfirmed and flip', 1)[0]
        self.assertIn('reEntryBuyReady', block)
        self.assertIn('reEntrySellReady', block)
        self.assertIn('recoverUp', block)
        self.assertIn('recoverDown', block)
        self.assertIn('strongLong', block)
        self.assertIn('strongShort', block)
        self.assertNotIn('pos :=', block)
        self.assertIn('f_eventId("RE_ENTRY"', PINE)

    def test_forphan_risk_profiles_cover_all_secphan_groups(self):
        self.assertIn('f_riskProfile(int group) =>', PINE)
        profile = PINE.split('f_riskProfile(int group) =>', 1)[1].split('// 4. TRẠNG THÁI', 1)[0]
        for group in range(5):
            self.assertIn('%d =>' % group, profile)
        self.assertIn('SL ATR multiplier', PINE)
        self.assertIn('trailing ATR multiplier', PINE)
        self.assertIn('minimum risk in ATR', PINE)

    def test_forphan_simulated_sl_uses_structure_and_atr(self):
        self.assertIn('f_forphanSL(int group, int s, float px, float st, float swingPx, float rangeAtr) =>', PINE)
        block = PINE.split('f_forphanSL(int group', 1)[1].split('// 4. TRẠNG THÁI', 1)[0]
        self.assertIn('math.min(st, swingPx)', block)
        self.assertIn('math.max(st, swingPx)', block)
        self.assertIn('slMult * rangeAtr', block)
        self.assertIn('minRisk * rangeAtr', block)
        self.assertIn('math.round_to_mintick(candidate)', block)
        self.assertIn('không thay thế initialSL/confirmedST', PINE)

    def test_forphan_simulated_tp_is_independent_from_sl(self):
        self.assertIn('f_forphanTPMax(int group, int s, float px, float rangeAtr, float bbU, float bbL, float hh, float ll) =>', PINE)
        block = PINE.split('f_forphanTPMax(int group', 1)[1].split('// 4. TRẠNG THÁI', 1)[0]
        self.assertIn('math.max(bbU, hh)', block)
        self.assertIn('math.min(bbL, ll)', block)
        self.assertIn('3.0 * rangeAtr', block)
        self.assertIn('syminfo.mintick', block)
        self.assertNotIn('f_forphanSL', block)
        self.assertIn('độc lập với SL', PINE)

    def test_forphan_tp_ladder_is_derived_from_tp_max(self):
        self.assertIn('f_forphanTPLadder(int group, int s, float px, float tpMax) =>', PINE)
        block = PINE.split('f_forphanTPLadder(int group', 1)[1].split('// 4. TRẠNG THÁI', 1)[0]
        self.assertIn('(tpMax - px) * s', block)
        self.assertIn('group == 1 ? 0.25', block)
        self.assertIn('group == 2 ? 0.35', block)
        self.assertIn('r1', block)
        self.assertIn('r2', block)
        self.assertIn('math.round_to_mintick(tpMax)', block)
        self.assertNotIn('f_forphanSL', block)

    def test_forphan_trailing_activates_after_tp1_and_respects_direction(self):
        self.assertIn('f_forphanTrail(int group, int s, float entryPx, float bestPx, float atrPx, float tp1Px, bool momentumStrong) =>', PINE)
        block = PINE.split('f_forphanTrail(int group', 1)[1].split('// 4. TRẠNG THÁI', 1)[0]
        self.assertIn('(bestPx - tp1Px) * s >= 0', block)
        self.assertIn('momentumStrong ? trailMult', block)
        self.assertIn('math.max(entryPx, raw)', block)
        self.assertIn('math.min(entryPx, raw)', block)
        self.assertIn('không hạ mức bảo vệ', PINE)

    def test_forphan_keeps_exit_policy_separate_from_baseline(self):
        self.assertIn('forPhan risk profiles', PINE)
        self.assertIn('secPhan SL/exit path is intentionally not replaced', PINE)

    def test_forphan_exit_policy_shell_has_symbol_type_chart_priority(self):
        self.assertIn('f_forphanExitRule(int symbolRule, int typeRule, int chartRule) =>', PINE)
        block = PINE.split('f_forphanExitRule(int symbolRule', 1)[1].split('// 4. TRẠNG THÁI', 1)[0]
        self.assertIn('symbolRule != -1', block)
        self.assertIn('typeRule != -1', block)
        self.assertIn('chartRule', block)
        self.assertIn('not silently alter', PINE)

    def test_forphan_known_symbol_profiles_are_explicit_and_safe(self):
        self.assertIn('f_forphanSymbolRule(string prefix, string ticker) =>', PINE)
        self.assertIn('OANDA:XAUUSD', PINE)
        self.assertIn('OANDA:XAGUSD', PINE)
        self.assertIn('BINANCE:ETHUSDT', PINE)
        self.assertIn('BATS:COST', PINE)
        self.assertIn('? 0 : -1', PINE)
    def test_distinct_price_colors_and_separate_scale_toggles(self):
        colors=[assignment(k) for k in ['cBuy','cSell','cSL','cTP','cExit']]
        self.assertEqual(len(set(colors)),5)
        self.assertEqual(PINE.count('plot(barstate.islast and showSTScale'),1)
        self.assertEqual(PINE.count('plot(barstate.islast and showScale and pos'),3)
    def test_supertrend_precision_not_cash_tick_rounding(self):
        self.assertIn('f_stfmt(float x)',PINE)
        self.assertIn('syminfo.pricescale <= 1 ? "#"',PINE)
        self.assertIn('" · ST " + f_stfmt(confirmedST)',PINE)
    def test_shared_table_size_and_font(self):
        self.assertIn('tblWidth = input.int(0, "Độ rộng các bảng (%, 0 = tự động)"',PINE)
        guide=PINE.split('f_guide(int row, string caption, string tip) =>')[1].split('if barstate.islast')[0]
        self.assertIn('width = gWidth',guide)
        self.assertIn('height = gRowH',guide)
        self.assertIn('text_size = gSz',guide)
        self.assertIn('gWidth = guideSizing == "Dùng chung" ? tblWidth : guideWidth',PINE)
        self.assertIn('gRowH = guideSizing == "Dùng chung" ? tblRowH : guideRowH',PINE)
        self.assertIn('gSz = guideSizing == "Dùng chung" ? tSz',PINE)
    def test_guide_is_opt_in(self):
        self.assertIn('showGuide = input.bool(false',PINE)
        self.assertIn('if showGuide and guidePage',PINE)
        self.assertIn('Nhóm mã và tham số',PINE)
        self.assertIn('Đổi mã/khung: tự đối chiếu hồ sơ',PINE)
        self.assertIn('Supertrend: hướng + SL',PINE)
        self.assertIn('guide.clear(0, 0, 0, 11)',PINE)
        self.assertGreater(PINE.index('showGuide ='),PINE.index('showCredit ='))
        self.assertIn('position.middle_right : position.middle_left',PINE)

    def test_profiles_match_provider_timeframe_side_and_choices(self):
        block=PINE.split('f_profile(simple string tf) =>')[1].split('f_profileForFrame(string tf) =>')[0]
        formulas={name:re.search(r'bool '+name+r' = (.+)',block).group(1) for name in ['eligibleSide','contextOK','fastProfile','silverProfile']}
        output=block.strip().splitlines()[-1].strip()
        def profile(prefix,ticker,tf,stock=False,**changes):
            env=dict(syminfo=SimpleNamespace(prefix=prefix,ticker=ticker,session='regular'),tf=tf,
                     chart=SimpleNamespace(is_standard=True),
                     isStock=stock,side='Chỉ BUY' if stock else 'Cả hai',personalOn=True,
                     filterRef=False,ltfIn='Tắt — theo khung xem',m1Buy=False,m1Sell=False,m1Exit=False,
                     cls=2 if prefix in ('NASDAQ','BATS') and stock else 1 if prefix == 'BINANCE' else 4)
            env.update(changes)
            for name,formula in formulas.items():env[name]=expr(formula,**env)
            return expr(output,**env)
        for prefix,ticker,tf,stock,want in [('OANDA','XAUUSD','45',False,1),('OANDA','XAGUSD','45',False,2),('BINANCE','ETHUSDT','45',False,1),('BATS','COST','1D',True,1),('BATS','COST','D',True,1),('NASDAQ','COST','1D',True,0),('OANDA','XAUUSD','1',False,0),('BINANCE','BTCUSDT','45',False,4)]:
            self.assertEqual(profile(prefix,ticker,tf,stock),want)
        for changes in [dict(personalOn=False),dict(chart=SimpleNamespace(is_standard=False)),dict(filterRef=True),dict(ltfIn='5'),dict(m1Buy=True),dict(m1Exit=True),dict(side='Chỉ SELL'),dict(syminfo=SimpleNamespace(prefix='OANDA',ticker='XAUUSD',session='extended'))]:
            self.assertEqual(profile('OANDA','XAUUSD','45',**changes),0)
        self.assertIn('personalOn = input.bool(true',PINE)
        self.assertEqual(PINE.count('ta.supertrend('),1)
        self.assertIn('simple int profile = f_profile(timeframe.period)',PINE)
        self.assertEqual(PINE.count('= f_st()'),3)
        self.assertIn('f_profile(timeframe.period)',PINE)
    def test_150_options(self):
        # (3) khung thoát tự động nhỏ hơn 1 bậc
        f=re.search(r'ltfAuto = (.+)',PINE).group(1)
        for sec,want in [(300,'1'),(900,'5'),(2700,'15'),(3600,'45'),(14400,'60'),(86400,'240'),(604800,'D'),(1800,'15'),(7200,'60')]:
            self.assertEqual(expr(f,chartSec=sec),want)
        # (9) ★ 1–5
        g=PINE.split('f_stars(int s, float m, bool volOK, float px, float fast, float slow, bool refSame) =>')[1].splitlines()[1].strip()
        self.assertEqual(expr(g,s=1,m=1,volOK=True,px=10,fast=9,slow=8,refSame=True),5)
        self.assertEqual(expr(g,s=-1,m=1,volOK=False,px=10,fast=9,slow=8,refSame=False),1)
        self.assertEqual(expr(g,s=-1,m=-2,volOK=True,px=7,fast=9,slow=8,refSame=False),4)
        # (6) vào theo 1m chỉ cùng chiều ST khung xem đã đóng, không nhìn trước nến hiện tại
        block=PINE.split('if m1Entry and lowerTime.size() > 0')[1].split('bool chartSideOn')[0]
        self.assertIn('int ctx = trend[1]',block)
        self.assertIn('tc <= timenow',block)
        for leak in ['atr,','bbUp,','close,','lo20 ','hi20 ','mom,']:
            self.assertNotIn('f_target(pos, swing, best, entry, '+leak,block)
        self.assertIn('f_target(pos, swing, best, entry, atr[1], bbUp[1], bbLow[1], hh52[1], ll52[1], pivH, pivL)',block)
        self.assertIn('and chartSideOn and',PINE)
    def test_160_research_defaults(self):
        # (d) điểm RSI/WT tự tắt cho cổ phiếu VN (cls 3)
        g=re.search(r'showGood = (.+)',PINE).group(1)
        self.assertFalse(expr(g,goodIn='Tự động',cls=3))
        self.assertTrue(expr(g,goodIn='Tự động',cls=0))
        self.assertTrue(expr(g,goodIn='Bật',cls=3))
        self.assertFalse(expr(g,goodIn='Tắt',cls=1))
        # (c) bảng hệ số giờ: 24 giá trị mỗi nhóm, giờ đỉnh đúng như đo
        arrs=re.findall(r'array\.from\(([0-9., ]+)\)',PINE.split('f_volFactor(int h) =>')[1].split('int volVNShift')[0])
        self.assertEqual(len(arrs),4)
        for a in arrs:
            self.assertEqual(len(a.split(',')),24)
        self.assertIn('f_rq(15, "Giờ biến động"',PINE)
        self.assertIn('table.new(posName, 8, 22,',PINE)   # forPhan: 7 khung xu hướng, gồm cả 1W
        self.assertIn('patOn = input.bool(false',PINE)
        # (b) ★ ghi rõ là số xác nhận
        self.assertIn('★ là SỐ XÁC NHẬN, không phải xác suất',PINE)
    def test_170_options(self):
        # mục 9: khung nhỏ cùng đảo, mặc định tắt; thoát sớm chỉ ở nến đã đóng
        self.assertIn('earlyIn = input.string("Tắt", "Khung nhỏ cùng đảo ngược lệnh", options = ["Tắt", "Chỉ cảnh báo", "Thoát sớm (cả khi lỗ)"]',PINE)
        self.assertIn('if not exitEvent and barstate.isconfirmed and earlyIn == "Thoát sớm (cả khi lỗ)" and earlyHit',PINE)
        fn=PINE.split('f_smallAgainst(int p) =>')[1].split('\n\n')[0]
        self.assertIn('timeframe.in_seconds(frameNames.get(j)) < signalSec and frameDirs.get(j) != 0',fn)
        self.assertIn('n >= 2 and against == n',fn)
        # (4) SL/TP tạm: tắt mặc định, chỉ nến chưa đóng
        self.assertIn('showLive = input.bool(false',PINE)
        self.assertIn('bool liveOn = showLive and pos != 0 and not minuteMode and not barstate.isconfirmed',PINE)
        # (11) nạp tối đa chỉ khi bật lịch sử
        self.assertIn('heavyBars = showHistory ? 5000 : 2000',PINE)
        self.assertNotIn('calc_bars_count = 5000',PINE)
        # mục 10: xếp nhỏ→lớn, tham chiếu dòng riêng
        self.assertIn('frameOrder = array.sort_indices(frameSeconds, order.ascending)',PINE)
        self.assertIn('f_frameCell(1, 10, refTf, dRef, tRef, true, 5)',PINE)
        # vùng hiện tại không vượt nến cuối
        self.assertIn('f_zones(entry, pos, time, false)',PINE)
    def test_minute_mode_is_opt_in(self):
        for name in ['m1Buy','m1Sell','m1Exit']:
            self.assertIn(name+' = input.bool(false',PINE)
        self.assertIn('useMinute = m1Buy and m1Sell and m1Exit',PINE)
        self.assertIn('m1Entry = (m1Buy or m1Sell) and not useMinute and chartSec > 60',PINE)
        self.assertIn('minuteMode = useMinute and chartSec > 60',PINE)
        self.assertIn('useLtf = not useMinute and',PINE)
    def test_minute_engine_is_requested_on_one_minute(self):
        self.assertIn('"1", f_engine1m()',PINE)
        self.assertIn('if tc <= timenow',PINE)
        engine=PINE.split('f_engine1m() =>')[1].split('var float minuteST')[0]
        self.assertNotIn('barstate.isconfirmed',engine)
        self.assertIn('time_close > et',engine)
        self.assertIn('entered := p',engine)
        self.assertIn('exited := p',engine)
        self.assertIn('ta.atr(14)',engine)
        self.assertIn('ta.bb(close, 20, 2)',engine)
        self.assertIn('f_target(p, sw, b, close, a, up, dn, hh, ll, highs, lows)',engine)
    def test_ltf_panel_keeps_last_closed_direction(self):
        frame=PINE.split('f_frame(string tf, bool on) =>')[1].split('[dA, tA]')[0]
        self.assertIn('var int direction = 0',frame)
        self.assertIn('var int stamp = na',frame)
        self.assertIn('minuteLastClose := tc',PINE)
    def test_parent_engine_gated_out_in_minute_mode(self):
        self.assertIn('if canObserve and not minuteMode',PINE)
        self.assertIn('if not minuteMode and barstate.isconfirmed and flip',PINE)
        self.assertIn('Thiếu nến 1m · không tạo tín hiệu',PINE)
        self.assertIn('1m · BUY/SELL/thoát',PINE)
    def test_square_cells_and_copyright(self):
        self.assertIn('width = cellWidth, height = cellHeight',PINE)
        self.assertIn('panel.merge_cells(1, row, 7, row)',PINE)
        self.assertIn('panel.cell(0, 1, "Xu hướng"',PINE)
        self.assertIn('bgcolor = main ? color.new(cBuy',PINE)
        self.assertNotIn('f_hex(',PINE)
        self.assertIn('text_color = #d500f9',PINE)
        self.assertIn('forPhan ver '+VERSION,PINE)
        self.assertIn('Email: phucduckhanh@gmail.com',PINE)
        self.assertIn('Telegram: t.me/phucduckhanh',PINE)
        self.assertIn('Copyright © 2026 phucduckhanh All rights reserved',PINE)
        self.assertIn('zoneTime.push(time)',PINE)
        self.assertNotIn('zoneTime.push(time_close)',PINE)
        self.assertIn('credit.cell(0, 0, "forPhan ver '+VERSION+'"',PINE)
        self.assertIn('creditPos = input.string("Trên phải"',PINE)

    def test_week_sessions_actual_expression(self):
        formula=PINE.split('f_weekSession(int dow, int minuteOfDay, int start, int finish) =>')[1].split('f_daySession')[0].strip()
        weekdays=SimpleNamespace(sunday=1,monday=2,thursday=5,friday=6)
        # OANDA FX: Sunday open, six-minute daily pause, Friday close, weekend.
        for dow,minute,want in [(1,1024,False),(1,1025,True),(2,1018,True),(2,1019,False),(2,1024,False),(2,1025,True),(6,1018,True),(6,1019,False),(6,1100,False),(7,500,False)]:
            self.assertEqual(expr(formula,dow=dow,minuteOfDay=minute,start=1025,finish=1019,dayofweek=weekdays),want)
        # Metals have a longer pause; Nasdaq extended is not 24/7.
        self.assertFalse(expr(formula,dow=3,minuteOfDay=1084,start=1085,finish=1019,dayofweek=weekdays))
        self.assertTrue(expr(formula,dow=3,minuteOfDay=1085,start=1085,finish=1019,dayofweek=weekdays))
        self.assertFalse(expr(formula,dow=7,minuteOfDay=1300,start=1260,finish=1200,dayofweek=weekdays))

    def test_day_session_boundaries_actual_expression(self):
        formula=PINE.split('f_daySession(int dow, int minuteOfDay, int start, int finish) =>')[1].split('int sessionDow')[0].strip()
        weekdays=SimpleNamespace(monday=2,friday=6)
        for dow,minute,want in [(2,539,False),(2,540,True),(2,689,True),(2,690,False),(7,540,False)]:
            self.assertEqual(expr(formula,dow=dow,minuteOfDay=minute,start=540,finish=690,dayofweek=weekdays),want)

    def test_session_is_feed_specific_and_not_last_bar_market_state(self):
        self.assertIn('isBinanceSpot ? 1 : isOandaFX ? 2 : isOandaMetal ? 3',PINE)
        self.assertIn('dayofweek(timenow, sessionZone)',PINE)
        self.assertIn('chưa gồm ngày lễ',PINE)
        self.assertIn('Chưa xác minh lịch feed',PINE)
        self.assertNotIn('session.ismarket ?',PINE)
        self.assertIn('syminfo.session == "extended" ? 5 : 4',PINE)

    def test_ema_prices_follow_same_series_and_default_gap(self):
        self.assertIn('showEmaScale = input.bool(true',PINE)
        self.assertEqual(PINE.count('display = showEmaScale ? display.pane + display.price_scale : display.pane'),2)
        self.assertIn('planGap = input.int(5,',PINE)
        self.assertIn('line.new(x - 1, labelY, x - 1, price',PINE)
        self.assertNotIn('int slX =',PINE)

    def test_support_resistance_is_optional_and_closed_source(self):
        self.assertIn('showSR = input.bool(false',PINE)
        block=PINE.split('// HT/KC:')[1].split('// 6. BẢNG')[0]
        self.assertIn('if showSR\n',block)
        self.assertIn('f_sr(true), lookahead = barmerge.lookahead_on',block)
        self.assertIn('previous ? support[1] : support',block)
        self.assertIn('previous ? time_close[1] : time_close',block)
        self.assertIn('barstate.isconfirmed ? ss : ss[1]',block)
        self.assertIn('ta.pivothigh(high, 5, 5)',block)
        self.assertIn('box.new(srStamp,',block)
        self.assertNotIn('showSR',PINE[PINE.index('bool canObserve'):PINE.index('// HT/KC:')])

    def test_support_resistance_nearest_actual_guards(self):
        support_guard=re.search(r'if (level <= close[^\n]+)',PINE).group(1)
        resistance_guard=re.search(r'if (level > close[^\n]+)',PINE).group(1)
        for price,want_s,want_r in [(100,99,101),(110,107,None),(90,None,95)]:
            support=resistance=None
            for level in [105,95,99,101,107]:
                if expr(support_guard,level=level,close=price,support=support,na=lambda x:x is None): support=level
                if expr(resistance_guard,level=level,close=price,resistance=resistance,na=lambda x:x is None): resistance=level
            self.assertEqual((support,resistance),(want_s,want_r))

    def test_formula_tooltips_and_source_consistency(self):
        self.assertIn('tooltip = f_explain(key)',PINE)
        self.assertIn('tooltip = f_eval(key)',PINE)
        self.assertIn('panelFade = input.int(90',PINE)
        self.assertIn('bgcolor = cInfo',PINE)
        self.assertIn('srcATR = minuteMode ? minuteATR',PINE)
        self.assertIn('tpRemain <= nearAtr * srcATR',PINE)
        self.assertIn('infoDetail == "Đầy đủ tiêu chí"',PINE)
        self.assertIn('Công thức và tiêu chí',PINE)
        self.assertIn('Quy tắc sử dụng',PINE)

if __name__=='__main__': unittest.main()

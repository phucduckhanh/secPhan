//+------------------------------------------------------------------+
//| secPhan v1.1.0 - robot MT5                                        |
//| © 2026 phucduckhanh. Bảo lưu mọi quyền. Telegram: t.me/phucduckhanh|
//| Logic theo docs/LOGIC.md, khớp chỉ báo secPhan trên TradingView.  |
//| Công cụ hỗ trợ, KHÔNG phải lời khuyên đầu tư. Chạy demo trước.    |
//+------------------------------------------------------------------+
#property copyright "© 2026 phucduckhanh"
#property link      "https://t.me/phucduckhanh"
#define SECPHAN_VER "1.1.0"   // phải trùng số phiên bản của tradingview/secPhan.pine
#property version   "1.10"

#include <Trade/Trade.mqh>

//--- 1. Tín hiệu
input group "1. Tín hiệu (giống TradingView)"
input int    InpEmaFast     = 21;    // EMA nhanh
input int    InpEmaSlow     = 50;    // EMA chậm
input int    InpEmaTrend    = 200;   // EMA xu hướng
input bool   InpHtfAuto     = true;  // Tự chọn khung lớn
input ENUM_TIMEFRAMES InpHtfManual = PERIOD_H1; // Khung lớn (khi tắt tự chọn)
input int    InpHtfEma      = 50;    // EMA khung lớn
input bool   InpHtfStack    = true;  // Khung dưới H4: chỉ vào khi H4 và D1 cùng hướng (EMA50)
input int    InpPullback    = 5;     // Số nến tìm nhịp hồi
input int    InpRsiLen      = 14;    // Độ dài RSI
input double InpRsiBuyMin   = 45;    // RSI thấp nhất khi MUA (BÁN đối xứng)
input double InpRsiBuyMax   = 70;    // RSI cao nhất khi MUA (BÁN đối xứng)
input double InpMinBodyPct  = 50;    // Thân nến xác nhận tối thiểu (%)
input int    InpMinScore    = 60;    // Điểm setup tối thiểu (0-100)
input int    InpCooldown    = 3;     // Số nến nghỉ giữa 2 tín hiệu
input bool   InpUseDmi      = true;  // Lọc hướng DMI
input bool   InpAllowSell   = true;  // Cho phép BÁN
input bool   InpBounce      = false; // MUA bật đáy (VIX Fix + khối lượng) - mặc định tắt tới khi chạy thử demo
input double InpBounceVolX  = 1.5;   // MUA bật đáy: khối lượng tối thiểu (x TB 20 nến, 0 = không xét)

input group "2. SL và TP"
input int    InpAtrLen      = 14;    // Độ dài ATR
input int    InpSwingLen    = 10;    // Số nến tìm đỉnh/đáy đặt SL
input double InpSlBufAtr    = 0.2;   // Đệm SL ngoài đỉnh/đáy (x ATR)
input double InpSlMinAtr    = 0.7;   // SL gần nhất (x ATR)
input double InpSlMaxAtr    = 2.5;   // SL xa nhất (x ATR)
input double InpTp1R        = 1.0;   // TP1 (bội số R)
input double InpTp2R        = 1.5;   // TP2 (bội số R)
input double InpTp3R        = 2.0;   // TP3 (bội số R)
input double InpTp4R        = 3.0;   // TP4 (bội số R)
input bool   InpTrailSL     = true;  // 4 TP: dời SL (TP1 về giá vào, TP2 lên TP1)
input bool   InpExitTrail   = true;  // Chốt lời bằng SL kéo theo ATR (tắt = chia 4 TP)
input double InpTrailAtr    = 3.0;   // SL kéo: cách giá tốt nhất (x ATR)

input group "3. Quản lý vốn (tự đọc số dư)"
input double InpRiskPct     = 1.0;   // Rủi ro mỗi lệnh (% equity)
input double InpDayLossPct  = 3.0;   // Giới hạn lỗ trong ngày (% , 0 = tắt)
input double InpMaxDDPct    = 15.0;  // Dừng hẳn khi sụt từ đỉnh (% , 0 = tắt)
input bool   InpResetPeak   = false; // Đặt lại đỉnh equity (bật 1 lần rồi tắt)
input bool   InpSkipOverRisk= true;  // Bỏ qua lệnh nếu lot nhỏ nhất vượt rủi ro
input double InpMaxSpreadAtr= 0.15;  // Spread tối đa (x ATR, 0 = tắt)
input double InpMaxMarginUse= 50;    // Ký quỹ cần tối đa (% ký quỹ trống)

input group "4. Phiên và khác"
input bool   InpUseSession  = false; // Lọc giờ (giờ VN)
input int    InpSessStartH  = 14;    // Giờ bắt đầu (giờ VN)
input int    InpSessEndH    = 2;     // Giờ kết thúc (giờ VN)
input long   InpMagic       = 289001;// Mã nhận diện lệnh của robot
input bool   InpNotify      = true;  // Gửi thông báo về điện thoại (MT5 app)
input bool   InpDraw        = true;  // Vẽ SL/TP trên biểu đồ

//--- trạng thái
CTrade  trade;
int     dir = 0;            // 0 không lệnh, 1 MUA, -1 BÁN
double  entryPx = 0, risk = 0, curSL = 0, t1 = 0, t2 = 0, t3 = 0, t4 = 0;
double  bestPx = 0;          // SL kéo: giá tốt nhất từ lúc vào (MUA cao nhất, BÁN thấp nhất)
int     stage = 0;
datetime lastSigTime = 0, lastBarTime = 0, tradeOpenTime = 0;
int     dayKey = -1;
double  dayStartEq = 0;
bool    dayLocked = false, ddLocked = false;
string  gvp;                 // tiền tố GlobalVariable
string  lastStatus = "";

#define NBARS 1500

//+------------------------------------------------------------------+
string GV(string k) { return gvp + k; }
void   GVSet(string k, double v) { GlobalVariableSet(GV(k), v); }
double GVGet(string k, double d) { return GlobalVariableCheck(GV(k)) ? GlobalVariableGet(GV(k)) : d; }

// Giờ VN = giờ GMT + 7
datetime ToVN(datetime serverTime) { return serverTime - (TimeTradeServer() - TimeGMT()) + 7 * 3600; }

ENUM_TIMEFRAMES HtfTf()
{
   if(!InpHtfAuto) return InpHtfManual;
   int s = PeriodSeconds(_Period);
   if(s <= 900)   return PERIOD_H1;
   if(s <= 3600)  return PERIOD_H4;
   if(s <= 14400) return PERIOD_D1;
   if(s <= 86400) return PERIOD_W1;
   return PERIOD_MN1;
}

void SaveState()
{
   GVSet("dir", dir); GVSet("entryPx", entryPx); GVSet("risk", risk); GVSet("curSL", curSL);
   GVSet("t1", t1); GVSet("t2", t2); GVSet("t3", t3); GVSet("t4", t4);
   GVSet("stage", stage); GVSet("lastSig", (double)lastSigTime); GVSet("open", (double)tradeOpenTime);
   GVSet("best", bestPx);
}
void LoadState()
{
   dir = (int)GVGet("dir", 0); entryPx = GVGet("entryPx", 0); risk = GVGet("risk", 0); curSL = GVGet("curSL", 0);
   t1 = GVGet("t1", 0); t2 = GVGet("t2", 0); t3 = GVGet("t3", 0); t4 = GVGet("t4", 0);
   stage = (int)GVGet("stage", 0); lastSigTime = (datetime)GVGet("lastSig", 0); tradeOpenTime = (datetime)GVGet("open", 0);
   bestPx = GVGet("best", entryPx);
}

int CountMyPositions()
{
   int n = 0;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong tk = PositionGetTicket(i);
      if(tk == 0) continue;
      if(PositionGetString(POSITION_SYMBOL) == _Symbol && PositionGetInteger(POSITION_MAGIC) == InpMagic) n++;
   }
   return n;
}

//+------------------------------------------------------------------+
int OnInit()
{
   gvp = "secPhan_" + _Symbol + "_" + IntegerToString(InpMagic) + "_";
   trade.SetExpertMagicNumber(InpMagic);
   trade.SetTypeFillingBySymbol(_Symbol);
   trade.SetDeviationInPoints(30);
   LoadState();
   if(dir != 0 && CountMyPositions() == 0) { dir = 0; stage = 0; SaveState(); }
   if(InpResetPeak) GVSet("peak", AccountInfoDouble(ACCOUNT_EQUITY));
   lastBarTime = iTime(_Symbol, _Period, 0);
   EventSetTimer(30);
   UpdateRiskLocks();
   ShowStatus();
   return INIT_SUCCEEDED;
}

void OnDeinit(const int reason)
{
   EventKillTimer();
   Comment("");
   if(reason == REASON_REMOVE) ObjectsDeleteAll(0, "secPhan_");
}

void OnTimer() { UpdateRiskLocks(); ShowStatus(); }

//+------------------------------------------------------------------+
void OnTick()
{
   UpdateRiskLocks();
   ManageTrade();
   datetime t0 = iTime(_Symbol, _Period, 0);
   if(t0 != lastBarTime)
   {
      lastBarTime = t0;
      TrailOnNewBar();
      CheckSignal();
   }
   ShowStatus();
}

//+------------------------------------------------------------------+
//| Giới hạn lỗ ngày (giờ VN) và sụt vốn từ đỉnh                      |
//+------------------------------------------------------------------+
void UpdateRiskLocks()
{
   double eq = AccountInfoDouble(ACCOUNT_EQUITY);
   MqlDateTime vn; TimeToStruct(ToVN(TimeTradeServer()), vn);
   int key = vn.year * 1000 + vn.day_of_year;
   if(key != dayKey)
   {
      dayKey = key;
      double saved = GVGet("dayKey", -1);
      if((int)saved == key) dayStartEq = GVGet("dayStart", eq);
      else { dayStartEq = AccountInfoDouble(ACCOUNT_BALANCE); GVSet("dayKey", key); GVSet("dayStart", dayStartEq); }
   }
   dayLocked = InpDayLossPct > 0 && dayStartEq > 0 && eq <= dayStartEq * (1.0 - InpDayLossPct / 100.0);

   double peak = GVGet("peak", eq);
   if(eq > peak) { peak = eq; GVSet("peak", peak); }
   ddLocked = InpMaxDDPct > 0 && eq <= peak * (1.0 - InpMaxDDPct / 100.0);
}

//+------------------------------------------------------------------+
//| Chỉ báo tính tay để khớp TradingView (RMA kiểu Wilder)            |
//+------------------------------------------------------------------+
void CalcEma(const double &src[], int n, int len, double &out[])
{
   ArrayResize(out, n);
   double a = 2.0 / (len + 1);
   out[0] = src[0];
   for(int i = 1; i < n; i++) out[i] = a * src[i] + (1 - a) * out[i - 1];
}
void CalcRma(const double &src[], int n, int len, double &out[])
{
   ArrayResize(out, n);
   double s = 0;
   for(int i = 0; i < n; i++)
   {
      if(i < len - 1) { s += src[i]; out[i] = EMPTY_VALUE; continue; }
      if(i == len - 1) { s += src[i]; out[i] = s / len; continue; }
      out[i] = (src[i] + (len - 1) * out[i - 1]) / len;
   }
}

struct Sig
{
   bool   ok;
   double atr, atrAvg, emaF, emaS, emaT, rsi, diP, diM;
   double close, open, high, low, prevHigh, prevLow;
   double lowWin, highWin, swingLo, swingHi;
   bool   htfUp, htfDn;
   bool   stkUp, stkDn;   // khung dưới H4: H4 và D1 cùng hướng
   bool   bounce;      // MUA bật đáy: VIX Fix hết vùng hoảng loạn + nến tăng + khối lượng
   double volX;        // khối lượng lớn nhất (nến này / nến trước) so với TB 20 nến
};

bool BuildSig(Sig &g)
{
   g.ok = false;
   MqlRates r[];
   ArraySetAsSeries(r, false);
   int n = CopyRates(_Symbol, _Period, 1, NBARS, r);   // từ nến đã đóng gần nhất trở về trước, cũ -> mới
   if(n < InpEmaTrend + 120) return false;
   double c[], h[], l[], tr[], up[], dn[], pdm[], mdm[];
   ArrayResize(c, n); ArrayResize(h, n); ArrayResize(l, n); ArrayResize(tr, n);
   ArrayResize(up, n); ArrayResize(dn, n); ArrayResize(pdm, n); ArrayResize(mdm, n);
   for(int i = 0; i < n; i++)
   {
      c[i] = r[i].close; h[i] = r[i].high; l[i] = r[i].low;
      if(i == 0) { tr[i] = h[i] - l[i]; up[i] = 0; dn[i] = 0; pdm[i] = 0; mdm[i] = 0; continue; }
      tr[i] = MathMax(h[i] - l[i], MathMax(MathAbs(h[i] - c[i - 1]), MathAbs(l[i] - c[i - 1])));
      double ch = c[i] - c[i - 1];
      up[i] = MathMax(ch, 0); dn[i] = MathMax(-ch, 0);
      double hu = h[i] - h[i - 1], ld = l[i - 1] - l[i];
      pdm[i] = (hu > ld && hu > 0) ? hu : 0;
      mdm[i] = (ld > hu && ld > 0) ? ld : 0;
   }
   double emaF[], emaS[], emaT[], atr[], ru[], rd[], rtr[], rp[], rm[];
   CalcEma(c, n, InpEmaFast, emaF); CalcEma(c, n, InpEmaSlow, emaS); CalcEma(c, n, InpEmaTrend, emaT);
   CalcRma(tr, n, InpAtrLen, atr);
   CalcRma(up, n, InpRsiLen, ru); CalcRma(dn, n, InpRsiLen, rd);
   CalcRma(tr, n, 14, rtr); CalcRma(pdm, n, 14, rp); CalcRma(mdm, n, 14, rm);

   int k = n - 1;   // nến tín hiệu
   if(atr[k] == EMPTY_VALUE || k < 101) return false;
   double s = 0; int cnt = 0;
   for(int i = k - 99; i <= k; i++) if(atr[i] != EMPTY_VALUE) { s += atr[i]; cnt++; }
   if(cnt < 100) return false;
   g.atr = atr[k]; g.atrAvg = s / 100.0;
   g.emaF = emaF[k]; g.emaS = emaS[k]; g.emaT = emaT[k];
   g.rsi = rd[k] == 0 ? 100 : (ru[k] == 0 ? 0 : 100 - 100 / (1 + ru[k] / rd[k]));
   g.diP = rtr[k] > 0 ? 100 * rp[k] / rtr[k] : 0;
   g.diM = rtr[k] > 0 ? 100 * rm[k] / rtr[k] : 0;
   g.close = c[k]; g.open = r[k].open; g.high = h[k]; g.low = l[k];
   g.prevHigh = h[k - 1]; g.prevLow = l[k - 1];
   g.lowWin = l[k]; g.highWin = h[k];
   for(int i = k - InpPullback + 1; i <= k; i++) { g.lowWin = MathMin(g.lowWin, l[i]); g.highWin = MathMax(g.highWin, h[i]); }
   g.swingLo = l[k]; g.swingHi = h[k];
   for(int i = k - InpSwingLen + 1; i <= k; i++) { g.swingLo = MathMin(g.swingLo, l[i]); g.swingHi = MathMax(g.swingHi, h[i]); }

   // MUA bật đáy: Williams VIX Fix (22 nến), dải Bollinger 20 nến x2, hoặc 85% mức cao nhất 50 nến
   g.bounce = false; g.volX = 0;
   if(k >= 75)
   {
      double wvf[];
      ArrayResize(wvf, n);
      for(int i = 0; i < n; i++)
      {
         double hc22 = c[i];
         for(int j = MathMax(0, i - 21); j <= i; j++) hc22 = MathMax(hc22, c[j]);
         wvf[i] = (hc22 - l[i]) / hc22 * 100.0;
      }
      bool spNow = WvfSpike(wvf, k), spPrev = WvfSpike(wvf, k - 1);
      double vAvgNow = 0, vAvgPrev = 0;
      for(int j = k - 20; j <= k - 1; j++) vAvgNow += (double)r[j].tick_volume;
      for(int j = k - 21; j <= k - 2; j++) vAvgPrev += (double)r[j].tick_volume;
      vAvgNow /= 20.0; vAvgPrev /= 20.0;
      double xNow = vAvgNow > 0 ? (double)r[k].tick_volume / vAvgNow : 0;
      double xPrev = vAvgPrev > 0 ? (double)r[k - 1].tick_volume / vAvgPrev : 0;
      g.volX = MathMax(xNow, xPrev);
      g.bounce = spPrev && !spNow && c[k] > c[k - 1] && (InpBounceVolX <= 0 || g.volX >= InpBounceVolX);
   }

   // Khung lớn: nến khung lớn đã đóng trước nến tín hiệu
   ENUM_TIMEFRAMES htf = HtfTf();
   int sh = iBarShift(_Symbol, htf, r[k].time, false);
   if(sh < 0) return false;
   double hc[];
   ArraySetAsSeries(hc, false);
   int hn = CopyClose(_Symbol, htf, sh + 1, 600, hc);
   if(hn < InpHtfEma + 10) return false;
   double he[];
   CalcEma(hc, hn, InpHtfEma, he);
   g.htfUp = hc[hn - 1] > he[hn - 1];
   g.htfDn = hc[hn - 1] < he[hn - 1];
   g.stkUp = true; g.stkDn = true;
   if(InpHtfStack && PeriodSeconds(_Period) < 14400)
   {
      int a = TfTrend(PERIOD_H4, r[k].time), b = TfTrend(PERIOD_D1, r[k].time);
      g.stkUp = a == 1 && b == 1;
      g.stkDn = a == -1 && b == -1;
   }
   g.ok = true;
   return true;
}

// Hướng của khung tf: nến đã đóng trước thời điểm t so với EMA50 (1 tăng, -1 giảm, 0 chưa đủ dữ liệu)
int TfTrend(ENUM_TIMEFRAMES tf, datetime t)
{
   int sh = iBarShift(_Symbol, tf, t, false);
   if(sh < 0) return 0;
   double hc[];
   ArraySetAsSeries(hc, false);
   int hn = CopyClose(_Symbol, tf, sh + 1, 600, hc);
   if(hn < 60) return 0;
   double he[];
   CalcEma(hc, hn, 50, he);
   return hc[hn - 1] > he[hn - 1] ? 1 : hc[hn - 1] < he[hn - 1] ? -1 : 0;
}

bool WvfSpike(const double &w[], int i)
{
   double m = 0, sd = 0, hi = w[i];
   for(int j = i - 19; j <= i; j++) m += w[j];
   m /= 20.0;
   for(int j = i - 19; j <= i; j++) sd += (w[j] - m) * (w[j] - m);
   sd = MathSqrt(sd / 20.0);
   for(int j = i - 49; j <= i; j++) hi = MathMax(hi, w[j]);
   return w[i] >= m + 2 * sd || w[i] >= hi * 0.85;
}

int Score(bool htfOk, bool stackFull, bool stackPart, bool sideOk, bool deep, double bodyP, bool rsiOk, bool volOk)
{
   int s = 0;
   s += htfOk ? 25 : 0;
   s += stackFull ? 20 : (stackPart ? 10 : 0);
   s += sideOk ? 10 : 0;
   s += deep ? 10 : 5;
   s += bodyP >= 70 ? 15 : (bodyP >= InpMinBodyPct ? 10 : 0);
   s += rsiOk ? 10 : 0;
   s += volOk ? 10 : 0;
   return s;
}

bool InSession(datetime barTime)
{
   if(!InpUseSession) return true;
   MqlDateTime v; TimeToStruct(ToVN(barTime), v);
   int h = v.hour;
   return InpSessStartH <= InpSessEndH ? (h >= InpSessStartH && h < InpSessEndH) : (h >= InpSessStartH || h < InpSessEndH);
}

//+------------------------------------------------------------------+
void CheckSignal()
{
   if(dir != 0 || dayLocked || ddLocked) return;
   datetime sigTime = iTime(_Symbol, _Period, 1);
   if(!InSession(sigTime)) return;
   if(lastSigTime > 0)
   {
      int s = iBarShift(_Symbol, _Period, lastSigTime, false);
      if(s >= 0 && s - 1 <= InpCooldown) return;
   }
   Sig g;
   if(!BuildSig(g)) return;

   double rng = g.high - g.low;
   double bodyPct = rng > 0 ? MathAbs(g.close - g.open) / rng * 100 : 0;
   bool volOk = g.atr > g.atrAvg * 0.7 && g.atr < g.atrAvg * 2.0;

   bool touchBuy = g.lowWin <= g.emaF + 0.1 * g.atr, deepBuy = g.lowWin <= g.emaS;
   bool touchSell = g.highWin >= g.emaF - 0.1 * g.atr, deepSell = g.highWin >= g.emaS;
   bool trigBuy = g.close > g.open && g.close > g.emaF && g.close > g.prevHigh && bodyPct >= InpMinBodyPct;
   bool trigSell = g.close < g.open && g.close < g.emaF && g.close < g.prevLow && bodyPct >= InpMinBodyPct;
   bool rsiBuyOk = g.rsi >= InpRsiBuyMin && g.rsi <= InpRsiBuyMax;
   bool rsiSellOk = g.rsi >= 100 - InpRsiBuyMax && g.rsi <= 100 - InpRsiBuyMin;
   int scB = Score(g.htfUp, g.emaF > g.emaS && g.emaS > g.emaT, g.emaF > g.emaS, g.close > g.emaT, deepBuy, bodyPct, rsiBuyOk, volOk);
   int scS = Score(g.htfDn, g.emaF < g.emaS && g.emaS < g.emaT, g.emaF < g.emaS, g.close < g.emaT, deepSell, bodyPct, rsiSellOk, volOk);
   bool dmiB = !InpUseDmi || g.diP > g.diM;
   bool dmiS = !InpUseDmi || g.diM > g.diP;

   bool buy  = touchBuy && trigBuy && g.emaF > g.emaS && scB >= InpMinScore && dmiB && g.stkUp;
   bool sell = !buy && InpAllowSell && touchSell && trigSell && g.emaF < g.emaS && scS >= InpMinScore && dmiS && g.stkDn;
   bool bounce = !buy && !sell && InpBounce && g.bounce;
   if(!buy && !sell && !bounce) return;

   int d = buy || bounce ? 1 : -1;
   double raw = d == 1 ? g.swingLo - InpSlBufAtr * g.atr : g.swingHi + InpSlBufAtr * g.atr;
   double dist = MathMin(MathMax(MathAbs(g.close - raw), InpSlMinAtr * g.atr), InpSlMaxAtr * g.atr);
   lastSigTime = sigTime;   // tính thời gian nghỉ từ tín hiệu, kể cả khi không vào được
   SaveState();
   OpenTrade(d, g.close, dist, g.atr, d == 1 ? scB : scS, bounce ? "MUA bật đáy (KL " + DoubleToString(g.volX, 1) + "x)" : "");
}

//+------------------------------------------------------------------+
void Notify(string msg)
{
   Print(msg);
   if(InpNotify && !MQLInfoInteger(MQL_TESTER)) SendNotification(msg);
}

double NormPrice(double p) { return NormalizeDouble(p, _Digits); }

void OpenTrade(int d, double ref, double dist, double atr, int score, string sideTxt = "")
{
   string side = sideTxt != "" ? sideTxt : (d == 1 ? "MUA" : "BÁN");
   double ask = SymbolInfoDouble(_Symbol, SYMBOL_ASK), bid = SymbolInfoDouble(_Symbol, SYMBOL_BID);
   if(InpMaxSpreadAtr > 0 && ask - bid > InpMaxSpreadAtr * atr)
   { Notify("secPhan " + _Symbol + ": bỏ qua " + side + " vì spread rộng"); return; }

   double e  = ref;
   double s  = NormPrice(e - d * dist);
   double p1 = NormPrice(e + d * InpTp1R * dist), p2 = NormPrice(e + d * InpTp2R * dist);
   double p3 = NormPrice(e + d * InpTp3R * dist), p4 = NormPrice(e + d * InpTp4R * dist);
   double px = d == 1 ? ask : bid;
   // giá đã chạy qua SL hoặc TP1 trước khi vào được thì bỏ
   if((d == 1 && (px <= s || px >= p1)) || (d == -1 && (px >= s || px <= p1)))
   { Notify("secPhan " + _Symbol + ": bỏ qua " + side + ", giá đã chạy khỏi vùng vào"); return; }

   // Khối lượng theo equity
   double eq = AccountInfoDouble(ACCOUNT_EQUITY);
   double riskMoney = eq * InpRiskPct / 100.0;
   double lossPerLot = 0;
   if(!OrderCalcProfit(d == 1 ? ORDER_TYPE_BUY : ORDER_TYPE_SELL, _Symbol, 1.0, px, s, lossPerLot)) return;
   lossPerLot = MathAbs(lossPerLot);
   if(lossPerLot <= 0) return;
   double step = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP);
   double vmin = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MIN);
   double vmax = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MAX);
   double lot = MathFloor(riskMoney / lossPerLot / step) * step;
   if(lot < vmin)
   {
      if(InpSkipOverRisk)
      { Notify("secPhan " + _Symbol + ": bỏ qua " + side + ", lot nhỏ nhất lỗ " + DoubleToString(vmin * lossPerLot, 2) + " > mức rủi ro " + DoubleToString(riskMoney, 2)); return; }
      lot = vmin;
   }
   lot = MathMin(lot, vmax);

   // Ký quỹ
   double margin = 0;
   if(OrderCalcMargin(d == 1 ? ORDER_TYPE_BUY : ORDER_TYPE_SELL, _Symbol, lot, px, margin))
   {
      double free = AccountInfoDouble(ACCOUNT_MARGIN_FREE);
      if(margin > free * InpMaxMarginUse / 100.0)
      { Notify("secPhan " + _Symbol + ": bỏ qua " + side + ", ký quỹ cần " + DoubleToString(margin, 2) + " quá lớn"); return; }
   }

   if(InpExitTrail)
   {
      bool ok1 = d == 1 ? trade.Buy(lot, _Symbol, 0, s, 0, "secPhan") : trade.Sell(lot, _Symbol, 0, s, 0, "secPhan");
      if(!(ok1 && (trade.ResultRetcode() == TRADE_RETCODE_DONE || trade.ResultRetcode() == TRADE_RETCODE_PLACED)))
      { Print("secPhan: lỗi vào lệnh mã ", trade.ResultRetcode(), " ", trade.ResultRetcodeDescription()); return; }
      dir = d; entryPx = e; risk = dist; curSL = s; t1 = p1; t2 = p2; t3 = p3; t4 = p4; stage = 0; bestPx = e;
      tradeOpenTime = TimeTradeServer();
      SaveState();
      DrawLevels();
      Notify("secPhan " + _Symbol + ": " + side + " " + DoubleToString(e, _Digits) + " | SL " + DoubleToString(s, _Digits) +
             " (kéo " + DoubleToString(InpTrailAtr, 1) + " ATR) | " + DoubleToString(lot, 2) + " lot | điểm " + IntegerToString(score));
      return;
   }

   // Chia 4 phần, mỗi phần một TP
   long units = (long)MathRound(lot / step);
   long minUnits = (long)MathRound(vmin / step);
   double tps[4]; tps[0] = p1; tps[1] = p2; tps[2] = p3; tps[3] = p4;
   long part[4] = {0, 0, 0, 0};
   if(units >= 4 * minUnits)
   {
      long b = units / 4, rem = units % 4;
      for(int i = 0; i < 4; i++) part[i] = b + (i < rem ? 1 : 0);
   }
   else
   {
      long left = units;
      for(int i = 0; i < 4 && left >= minUnits; i++) { part[i] = minUnits; left -= minUnits; }
      for(int i = 0; i < 4 && left > 0; i++) if(part[i] > 0) { part[i] += left; left = 0; }
   }

   int opened = 0;
   for(int i = 0; i < 4; i++)
   {
      if(part[i] <= 0) continue;
      double v = NormalizeDouble(part[i] * step, 8);
      string cm = "secPhan TP" + IntegerToString(i + 1);
      bool ok = d == 1 ? trade.Buy(v, _Symbol, 0, s, tps[i], cm) : trade.Sell(v, _Symbol, 0, s, tps[i], cm);
      if(ok && (trade.ResultRetcode() == TRADE_RETCODE_DONE || trade.ResultRetcode() == TRADE_RETCODE_PLACED)) opened++;
      else Print("secPhan: lỗi vào lệnh phần ", i + 1, " mã ", trade.ResultRetcode(), " ", trade.ResultRetcodeDescription());
   }
   if(opened == 0) return;

   dir = d; entryPx = e; risk = dist; curSL = s; t1 = p1; t2 = p2; t3 = p3; t4 = p4; stage = 0; bestPx = e;
   tradeOpenTime = TimeTradeServer();
   SaveState();
   DrawLevels();
   Notify("secPhan " + _Symbol + ": " + side + " " + DoubleToString(e, _Digits) + " | SL " + DoubleToString(s, _Digits) +
          " | TP1 " + DoubleToString(p1, _Digits) + " | TP4 " + DoubleToString(p4, _Digits) +
          " | " + DoubleToString(lot, 2) + " lot | điểm " + IntegerToString(score));
}

//+------------------------------------------------------------------+
void MoveSL(double newSl)
{
   newSl = NormPrice(newSl);
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong tk = PositionGetTicket(i);
      if(tk == 0) continue;
      if(PositionGetString(POSITION_SYMBOL) != _Symbol || PositionGetInteger(POSITION_MAGIC) != InpMagic) continue;
      double cur = PositionGetDouble(POSITION_SL);
      bool better = dir == 1 ? newSl > cur + _Point / 2 : (cur == 0 || newSl < cur - _Point / 2);
      if(better) trade.PositionModify(tk, newSl, PositionGetDouble(POSITION_TP));
   }
   curSL = newSl;
}

void ManageTrade()
{
   if(dir == 0) return;
   if(CountMyPositions() == 0)
   {
      Notify("secPhan " + _Symbol + ": lệnh đã đóng" + (InpExitTrail ? " (SL kéo " + DoubleToString(curSL, _Digits) + ")" : " (đã chạm TP" + IntegerToString(stage) + ")"));
      dir = 0; stage = 0; SaveState(); DeleteLevels();
      return;
   }
   double px = dir == 1 ? SymbolInfoDouble(_Symbol, SYMBOL_BID) : SymbolInfoDouble(_Symbol, SYMBOL_ASK);
   int ns = stage;
   if(ns < 1 && (dir == 1 ? px >= t1 : px <= t1)) ns = 1;
   if(ns < 2 && (dir == 1 ? px >= t2 : px <= t2)) ns = 2;
   if(ns < 3 && (dir == 1 ? px >= t3 : px <= t3)) ns = 3;
   if(ns > stage)
   {
      stage = ns;
      if(InpTrailSL && !InpExitTrail)
      {
         if(stage == 1) MoveSL(entryPx);
         else MoveSL(t1);
      }
      SaveState();
      DrawLevels();
      Notify("secPhan " + _Symbol + ": chạm TP" + IntegerToString(stage) + (InpExitTrail ? " (tham khảo), SL kéo " : ", SL dời về ") + DoubleToString(curSL, _Digits));
   }
}

//+------------------------------------------------------------------+
//| SL kéo theo ATR: mỗi nến đóng, SL = giá tốt nhất từ lúc vào trừ   |
//| InpTrailAtr x ATR (RMA 14, như ta.atr của TradingView); chỉ kéo  |
//| theo hướng có lợi.                                                |
//+------------------------------------------------------------------+
void TrailOnNewBar()
{
   if(dir == 0 || !InpExitTrail) return;
   if(CountMyPositions() == 0) return;
   MqlRates r[];
   ArraySetAsSeries(r, false);
   int n = CopyRates(_Symbol, _Period, 1, 500, r);   // cũ -> mới, phần tử cuối = nến vừa đóng
   if(n < InpAtrLen + 2) return;
   double tr[];
   ArrayResize(tr, n);
   for(int i = 0; i < n; i++)
      tr[i] = i == 0 ? r[i].high - r[i].low : MathMax(r[i].high - r[i].low, MathMax(MathAbs(r[i].high - r[i - 1].close), MathAbs(r[i].low - r[i - 1].close)));
   double atr[];
   CalcRma(tr, n, InpAtrLen, atr);
   int k = n - 1;
   if(atr[k] == EMPTY_VALUE) return;
   if(r[k].time < tradeOpenTime - PeriodSeconds(_Period)) return;   // nến vừa đóng phải thuộc thời gian giữ lệnh
   bestPx = dir == 1 ? MathMax(bestPx, r[k].high) : MathMin(bestPx, r[k].low);
   double ns = bestPx - dir * InpTrailAtr * atr[k];
   if(dir == 1 ? ns > curSL + _Point / 2 : ns < curSL - _Point / 2)
   {
      MoveSL(ns);
      DrawLevels();
   }
   SaveState();
}

//+------------------------------------------------------------------+
void HLine(string name, double price, color c, ENUM_LINE_STYLE st)
{
   if(ObjectFind(0, name) < 0) ObjectCreate(0, name, OBJ_HLINE, 0, 0, price);
   ObjectSetDouble(0, name, OBJPROP_PRICE, price);
   ObjectSetInteger(0, name, OBJPROP_COLOR, c);
   ObjectSetInteger(0, name, OBJPROP_STYLE, st);
   ObjectSetString(0, name, OBJPROP_TEXT, StringSubstr(name, 8) + " " + DoubleToString(price, _Digits));
}
void DrawLevels()
{
   if(!InpDraw || dir == 0) return;
   HLine("secPhan_VAO", entryPx, clrDodgerBlue, STYLE_SOLID);
   HLine("secPhan_SL", curSL, clrRed, STYLE_SOLID);
   HLine("secPhan_TP1", t1, clrSeaGreen, stage >= 1 ? STYLE_DOT : STYLE_SOLID);
   HLine("secPhan_TP2", t2, clrSeaGreen, stage >= 2 ? STYLE_DOT : STYLE_SOLID);
   HLine("secPhan_TP3", t3, clrSeaGreen, stage >= 3 ? STYLE_DOT : STYLE_SOLID);
   HLine("secPhan_TP4", t4, clrSeaGreen, STYLE_SOLID);
}
void DeleteLevels() { ObjectsDeleteAll(0, "secPhan_"); }

void ShowStatus()
{
   if(MQLInfoInteger(MQL_TESTER) && !MQLInfoInteger(MQL_VISUAL_MODE)) return;
   double eq = AccountInfoDouble(ACCOUNT_EQUITY);
   double dayPct = dayStartEq > 0 ? (eq / dayStartEq - 1) * 100 : 0;
   string st = ddLocked ? "DỪNG HẲN (sụt vốn quá " + DoubleToString(InpMaxDDPct, 1) + "%)" :
               dayLocked ? "DỪNG HÔM NAY (chạm lỗ ngày)" :
               dir == 0 ? "CHỜ TÍN HIỆU" : (dir == 1 ? "ĐANG MUA" : "ĐANG BÁN") + (stage > 0 ? " · đã TP" + IntegerToString(stage) : "");
   string s = "secPhan v" + SECPHAN_VER + " · " + st +
              "\nHôm nay: " + DoubleToString(dayPct, 2) + "% (dừng ở -" + DoubleToString(InpDayLossPct, 1) + "%)" +
              "\nRủi ro mỗi lệnh: " + DoubleToString(InpRiskPct, 2) + "% equity" +
              (dir != 0 ? "\nVào " + DoubleToString(entryPx, _Digits) + " · SL " + DoubleToString(curSL, _Digits) + (InpExitTrail ? " (kéo " + DoubleToString(InpTrailAtr, 1) + " ATR)" : " · TP4 " + DoubleToString(t4, _Digits)) : "");
   if(s != lastStatus) { Comment(s); lastStatus = s; }
}
//+------------------------------------------------------------------+

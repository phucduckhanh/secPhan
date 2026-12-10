//+------------------------------------------------------------------+
//| secPhan v3.2.1 - robot MT5                                        |
//| © 2026 phucduckhanh. Bảo lưu mọi quyền. Telegram: t.me/phucduckhanh|
//| Logic theo docs/LOGIC.md (v3.x), khớp chỉ báo secPhan TradingView.|
//| Công cụ hỗ trợ, KHÔNG phải lời khuyên đầu tư. Chạy demo trước.    |
//+------------------------------------------------------------------+
#property copyright "© 2026 phucduckhanh"
#property link      "https://t.me/phucduckhanh"
#define SECPHAN_VER "3.2.1"   // phải trùng số phiên bản của tradingview/secPhan.pine
#property version   "3.21"
#property description "Lướt trong phiên: Supertrend khung 45' (dựng từ nến M15 theo giờ UTC), lọc quy chiếu Supertrend(10,3) 3 giờ (crypto 4 giờ, ETH không lọc)."
#property description "Thoát khi Supertrend đổi chiều hoặc chạm SL. Tổng rủi ro 3% vốn hiện có chia BTC 50 / ETH 30 / vàng 20 cho các mã đang có lệnh. Không giới hạn lỗ ngày."

#include <Trade/Trade.mqh>

enum ENUM_ASSET { ASSET_AUTO = 0,   // Tự nhận
                  ASSET_METAL = 1,  // Vàng/bạc
                  ASSET_CRYPTO = 2, // Crypto
                  ASSET_STOCK = 3,  // Cổ phiếu
                  ASSET_INDEX = 4,  // Chỉ số
                  ASSET_OTHER = 5 };// Ngoại tệ/khác
enum ENUM_MODE  { MODE_AUTO = 0,    // Tự động theo mã (vàng, crypto, ngoại tệ lướt; cổ phiếu, chỉ số nến ngày)
                  MODE_INTRA = 1,   // Lướt trong phiên
                  MODE_DAILY = 2,   // Nến ngày
                  MODE_CHART = 3 }; // Theo khung biểu đồ (dưới Ngày thì lướt)
enum ENUM_LOWTF { LOW_CHART = 0,    // Theo biểu đồ (M15/M30/H1 thì đúng khung đó, khác thì 45')
                  LOW_15 = 15,      // 15 phút
                  LOW_30 = 30,      // 30 phút
                  LOW_45 = 45,      // 45 phút
                  LOW_60 = 60 };    // 1 giờ
enum ENUM_REF   { REF_AUTO = 0,     // Tự động theo mã (crypto 4 giờ, ETH không lọc, khác 3 giờ)
                  REF_NONE = 1,     // Không lọc
                  REF_60 = 60,      // 1 giờ
                  REF_90 = 90,      // 90 phút
                  REF_120 = 120,    // 2 giờ
                  REF_180 = 180,    // 3 giờ
                  REF_240 = 240 };  // 4 giờ
enum ENUM_SIDE  { SIDE_AUTO = 0,    // Tự động (cổ phiếu, chỉ số: chỉ MUA)
                  SIDE_BOTH = 1,    // Cả hai
                  SIDE_BUY = 2,     // Chỉ MUA
                  SIDE_SELL = 3 };  // Chỉ BÁN
enum ENUM_TZ    { TZ_AUTO = 0,      // Tự nhận (GMT+2/+3 theo giờ hè Mỹ nếu máy chủ như Pepperstone)
                  TZ_NY = 1,        // GMT+2, giờ hè Mỹ GMT+3 (Pepperstone, IC Markets)
                  TZ_FIXED = 2 };   // Cố định bằng độ lệch hiện tại

input group "1. Khung"
input ENUM_MODE  InpMode  = MODE_AUTO;   // Chế độ
input ENUM_LOWTF InpLowTf = LOW_45;      // Khung lướt (mặc định 45', khung biểu đồ nào cũng được)
input ENUM_REF   InpRef   = REF_AUTO;    // Khung quy chiếu
input ENUM_TZ    InpTz    = TZ_AUTO;     // Giờ máy chủ (để dựng nến 45' theo mốc UTC như kiểm thử)

input group "2. Tín hiệu"
input ENUM_ASSET InpAsset   = ASSET_AUTO; // Loại mã
input bool   InpAutoPar  = true;   // Tham số theo dòng mã (như TradingView)
input int    InpStLen    = 10;     // Supertrend: độ dài ATR
input double InpStFactor = 3.0;    // Supertrend: hệ số (khi tắt tự động)
input double InpSlAtr    = 3.0;    // SL x ATR 14 khung lướt (khi tắt tự động)
input ENUM_SIDE InpSide  = SIDE_AUTO; // Chiều lệnh

input group "3. Quản lý vốn (tổng rủi ro chia theo tỷ trọng)"
input double InpTotalRisk = 3.0;   // Tổng rủi ro của rổ (% vốn hiện có)
input double InpWBtc      = 50;    // Tỷ trọng BTC
input double InpWEth      = 30;    // Tỷ trọng ETH
input double InpWXau      = 20;    // Tỷ trọng vàng
input double InpWOther    = 20;    // Tỷ trọng mã khác
input bool   InpRebalance = true;  // Chia lại khối lượng lệnh đang mở khi số mã có lệnh đổi
input double InpRebalTol  = 25;    // Chỉ chia lại khi lệch quá (%)
input double InpMinLotX   = 2.0;   // Lô nhỏ nhất rủi ro quá bao nhiêu lần mức thì bỏ lệnh
input double InpMaxMarginPct = 50; // Tổng ký quỹ tối đa (% vốn)
input double InpMaxSpreadAtr = 0.25; // Spread tối đa (x ATR, 0 = tắt)

input group "4. Thông báo về điện thoại"
input bool   InpNotify    = true;  // Gửi thông báo (MT5 app, cần MetaQuotes ID)
input double InpStartCap  = 0;     // Vốn gốc để báo động (0 = vốn lúc bật robot lần đầu)
input double InpAlertLowPct = 50;  // Báo khi vốn còn dưới (% vốn gốc)
input double InpAlertDdPct  = 50;  // Báo khi vốn tụt từ đỉnh (%)
input bool   InpHeartbeat = true;  // Báo "vẫn đang chạy" mỗi giờ
input bool   InpCtrNotify = true;  // Báo tín hiệu ngược quy chiếu (để vào tay, robot không vào)

input group "5. Khác"
input long   InpMagic   = 289002;  // Mã nhận diện lệnh (giống nhau trên mọi biểu đồ để chia vốn chung)
input bool   InpTrade   = true;    // Cho phép đặt lệnh (tắt = chỉ báo tín hiệu)

//--- tham số thực dùng
ENUM_ASSET gAsset;
bool   gIntra, gIs15, gIsEth, gUseRef;
int    gLowMin, gRefMin, gSide;     // gSide: 0 cả hai, 1 chỉ MUA, -1 chỉ BÁN
double gFac, gSlX, gW;
bool   gTzNy; long gTzFixed;
CTrade trade;
datetime lastM15 = 0, lastDecKey = 0;
string gvp, gva, lastMsg = "";

#define NM15 6000
#define ND1  1500

string GV(string k) { return gvp + k; }
void   GVSet(string k, double v) { GlobalVariableSet(GV(k), v); }
double GVGet(string k, double d) { return GlobalVariableCheck(GV(k)) ? GlobalVariableGet(GV(k)) : d; }
double GAGet(string k, double d) { return GlobalVariableCheck(gva + k) ? GlobalVariableGet(gva + k) : d; }
void   GASet(string k, double v) { GlobalVariableSet(gva + k, v); }

//+------------------------------------------------------------------+
//| Nhận loại mã, tham số                                             |
//+------------------------------------------------------------------+
bool Has(string s, string k) { return StringFind(s, k) >= 0; }
ENUM_ASSET DetectAsset(string sym)
{
   if(InpAsset != ASSET_AUTO && sym == _Symbol) return InpAsset;
   string n = sym, p = SymbolInfoString(sym, SYMBOL_PATH);
   StringToUpper(n); StringToUpper(p);
   if(Has(n, "XAU") || Has(n, "XAG") || Has(n, "GOLD") || Has(n, "SILVER") || Has(p, "METAL")) return ASSET_METAL;
   if(Has(p, "CRYPTO") || StringFind(n, "BTC") == 0 || StringFind(n, "ETH") == 0 || StringFind(n, "SOL") == 0 ||
      StringFind(n, "XRP") == 0 || StringFind(n, "LTC") == 0 || StringFind(n, "ADA") == 0 || StringFind(n, "DOGE") == 0) return ASSET_CRYPTO;
   if(Has(p, "INDIC") || Has(p, "INDEX") || Has(n, "NAS100") || Has(n, "US500") || Has(n, "US30") || Has(n, "GER40") || Has(n, "UK100") || Has(n, "JPN225")) return ASSET_INDEX;
   if(Has(p, "SHARE") || Has(p, "STOCK") || Has(p, "EQUIT") || Has(n, ".US") || Has(n, ".NAS") || Has(n, ".NYSE")) return ASSET_STOCK;
   return ASSET_OTHER;
}
// Tỷ trọng chia vốn của một mã
double WeightOf(string sym)
{
   string n = sym; StringToUpper(n);
   if(StringFind(n, "BTC") == 0) return InpWBtc;
   if(StringFind(n, "ETH") == 0) return InpWEth;
   if(Has(n, "XAU") || Has(n, "GOLD")) return InpWXau;
   return InpWOther;
}
string AssetName(ENUM_ASSET a)
{
   return a == ASSET_METAL ? "Vàng/bạc" : a == ASSET_CRYPTO ? (gIsEth ? "ETH" : "Crypto") : a == ASSET_STOCK ? "Cổ phiếu" : a == ASSET_INDEX ? "Chỉ số" : "Ngoại tệ/khác";
}
string MinName(int m) { return m < 60 ? IntegerToString(m) + "'" : m % 60 == 0 ? IntegerToString(m / 60) + " giờ" : IntegerToString(m) + "'"; }

void SetParams()
{
   gAsset = DetectAsset(_Symbol);
   string n = _Symbol; StringToUpper(n);
   gIsEth = gAsset == ASSET_CRYPTO && StringFind(n, "ETH") == 0;
   bool stockLike = gAsset == ASSET_STOCK || gAsset == ASSET_INDEX;
   bool crypto = gAsset == ASSET_CRYPTO;
   int chartSec = PeriodSeconds(_Period);
   gIntra = InpMode == MODE_INTRA || (InpMode == MODE_AUTO && !stockLike) || (InpMode == MODE_CHART && chartSec < 86400);
   gLowMin = InpLowTf != LOW_CHART ? (int)InpLowTf : chartSec == 900 ? 15 : chartSec == 1800 ? 30 : chartSec == 3600 ? 60 : 45;
   gIs15 = gIntra && gLowMin == 15;
   bool noRef = InpRef == REF_NONE || (InpRef == REF_AUTO && gIsEth && !gIs15);
   gRefMin = InpRef >= REF_60 ? (int)InpRef : gIs15 ? (crypto ? 60 : 90) : crypto ? 240 : 180;
   gUseRef = gIntra && !noRef && gRefMin > gLowMin;
   gFac = !InpAutoPar ? InpStFactor : gIs15 ? 4.0 : gIntra ? (crypto ? 2.0 : 3.0) : (stockLike ? 3.5 : crypto ? 2.5 : 3.0);
   gSlX = !InpAutoPar ? InpSlAtr : gIs15 ? 2.0 : gIntra ? ((crypto || stockLike) ? 2.0 : 3.0) : ((gAsset == ASSET_METAL || gAsset == ASSET_OTHER) ? 3.0 : 2.0);
   gSide = InpSide == SIDE_BUY ? 1 : InpSide == SIDE_SELL ? -1 : InpSide == SIDE_BOTH ? 0 : (stockLike ? 1 : 0);
   gW = WeightOf(_Symbol);
   // giờ máy chủ
   long cur = (long)MathRound((double)(TimeTradeServer() - TimeGMT()) / 900.0) * 900;
   gTzFixed = cur;
   gTzNy = InpTz == TZ_NY || (InpTz == TZ_AUTO && (cur == 7200 || cur == 10800));
}

//+------------------------------------------------------------------+
//| Giờ máy chủ -> UTC (để mốc nến 45' theo đầu ngày UTC)             |
//+------------------------------------------------------------------+
// Giờ hè Mỹ: từ Chủ nhật thứ hai của tháng 3 tới Chủ nhật đầu tháng 11 (xấp xỉ theo ngày)
bool UsDst(datetime t)
{
   MqlDateTime d; TimeToStruct(t, d);
   if(d.mon < 3 || d.mon > 11) return false;
   if(d.mon > 3 && d.mon < 11) return true;
   MqlDateTime f = d; f.day = 1; f.hour = 0; f.min = 0; f.sec = 0;
   MqlDateTime f2; TimeToStruct(StructToTime(f), f2);
   int firstSun = 1 + (7 - f2.day_of_week) % 7;
   if(d.mon == 3) return d.day >= firstSun + 7;
   return d.day < firstSun;   // tháng 11
}
long ServerOffset(datetime t) { return gTzNy ? (UsDst(t) ? 10800 : 7200) : gTzFixed; }
datetime ToUtc(datetime t) { return (datetime)((long)t - ServerOffset(t)); }

//+------------------------------------------------------------------+
//| Chỉ báo kiểu TradingView                                          |
//+------------------------------------------------------------------+
// ATR = RMA(True Range, n), khởi đầu bằng SMA n giá trị đầu (như ta.atr)
void CalcAtr(const MqlRates &r[], int n, int len, double &atr[])
{
   ArrayResize(atr, n);
   double s = 0;
   for(int i = 0; i < n; i++)
   {
      double tr = i == 0 ? r[i].high - r[i].low :
                  MathMax(r[i].high - r[i].low, MathMax(MathAbs(r[i].high - r[i - 1].close), MathAbs(r[i].low - r[i - 1].close)));
      if(i < len) { s += tr; atr[i] = i == len - 1 ? s / len : EMPTY_VALUE; }
      else atr[i] = (atr[i - 1] * (len - 1) + tr) / len;
   }
}
// Supertrend như ta.supertrend(factor, len): dir -1 = TĂNG, +1 = GIẢM
void CalcSupertrend(const MqlRates &r[], int n, double factor, int len, int &dir[], double &line[])
{
   double atr[]; CalcAtr(r, n, len, atr);
   ArrayResize(dir, n); ArrayResize(line, n);
   double prevUp = 0, prevLo = 0, prevSt = 0;
   for(int i = 0; i < n; i++)
   {
      double src = (r[i].high + r[i].low) / 2;
      if(atr[i] == EMPTY_VALUE) { dir[i] = 1; line[i] = 0; continue; }
      double up = src + factor * atr[i], lo = src - factor * atr[i];
      double pc = i > 0 ? r[i - 1].close : r[i].close;
      lo = (lo > prevLo || pc < prevLo) ? lo : prevLo;
      up = (up < prevUp || pc > prevUp) ? up : prevUp;
      int d;
      if(i == 0 || atr[i - 1] == EMPTY_VALUE) d = 1;
      else if(prevSt == prevUp) d = r[i].close > up ? -1 : 1;
      else d = r[i].close < lo ? 1 : -1;
      dir[i] = d; line[i] = d == -1 ? lo : up;
      prevUp = up; prevLo = lo; prevSt = line[i];
   }
}

// Gộp nến M15 (cũ -> mới, phần tử cuối là nến đang chạy) thành nến pMin phút theo mốc UTC.
// Kết quả chỉ gồm nến ĐÃ ĐÓNG; out[].time = giờ UTC mở nến.
int BuildBars(const MqlRates &m[], int nm, int pMin, MqlRates &out[])
{
   ArrayResize(out, nm);
   long P = pMin * 60;
   int k = -1; long curKey = -1;
   for(int i = 0; i < nm; i++)
   {
      long u = (long)ToUtc(m[i].time);
      long key = u - (u % P);
      if(key != curKey)
      {
         k++; curKey = key;
         out[k].time = (datetime)key; out[k].open = m[i].open; out[k].high = m[i].high; out[k].low = m[i].low; out[k].close = m[i].close;
         out[k].tick_volume = m[i].tick_volume; out[k].real_volume = m[i].real_volume; out[k].spread = m[i].spread;
      }
      else
      {
         out[k].high = MathMax(out[k].high, m[i].high); out[k].low = MathMin(out[k].low, m[i].low); out[k].close = m[i].close;
         out[k].tick_volume += m[i].tick_volume; out[k].real_volume += m[i].real_volume;
      }
   }
   // nến cuối chứa nến M15 đang chạy: chưa đóng, bỏ
   int n = k;   // số nến đã đóng = k (bỏ phần tử k)
   ArrayResize(out, MathMax(n, 0));
   return n;
}

//+------------------------------------------------------------------+
//| Vị thế (gom mọi lệnh của robot trên một mã)                       |
//+------------------------------------------------------------------+
// Hướng vị thế của robot trên mã sym: 1/-1/0; trả tổng khối lượng, SL, và rủi ro theo giá vào (tiền)
int GroupInfo(string sym, double &vol, double &sl, double &riskMoney)
{
   int d = 0; vol = 0; sl = 0; riskMoney = 0;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong tk = PositionGetTicket(i);
      if(tk == 0 || PositionGetString(POSITION_SYMBOL) != sym || PositionGetInteger(POSITION_MAGIC) != InpMagic) continue;
      d = PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY ? 1 : -1;
      double v = PositionGetDouble(POSITION_VOLUME), op = PositionGetDouble(POSITION_PRICE_OPEN), s = PositionGetDouble(POSITION_SL);
      vol += v; sl = s;
      if(s > 0) riskMoney += v * PerLot(sym, MathAbs(op - s));
   }
   return d;
}
// Tiền lỗ của 1 lot khi giá đi riskPx
double PerLot(string sym, double riskPx)
{
   double tv = SymbolInfoDouble(sym, SYMBOL_TRADE_TICK_VALUE_LOSS);
   if(tv <= 0) tv = SymbolInfoDouble(sym, SYMBOL_TRADE_TICK_VALUE);
   double ts = SymbolInfoDouble(sym, SYMBOL_TRADE_TICK_SIZE);
   if(tv <= 0 || ts <= 0) return 0;
   return riskPx / ts * tv;
}
// Các mã đang có lệnh của robot (mọi biểu đồ, cùng Magic); trả số mã và tổng tỷ trọng (không tính mã ex)
int OpenSymbols(string ex, double &wSum, string &list)
{
   string seen[]; int n = 0; wSum = 0; list = "";
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong tk = PositionGetTicket(i);
      if(tk == 0 || PositionGetInteger(POSITION_MAGIC) != InpMagic) continue;
      string s = PositionGetString(POSITION_SYMBOL);
      bool dup = false;
      for(int j = 0; j < n; j++) if(seen[j] == s) { dup = true; break; }
      if(dup) continue;
      ArrayResize(seen, n + 1); seen[n++] = s;
      list += (list == "" ? "" : ", ") + s + (PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY ? " MUA" : " BÁN");
      if(s != ex) wSum += WeightOf(s);
   }
   return n;
}
// % rủi ro của mã này = tổng rủi ro × tỷ trọng mã / tổng tỷ trọng các mã đang có lệnh (kể cả mã này)
double SharePct()
{
   double wo; string l;
   OpenSymbols(_Symbol, wo, l);
   double tot = gW + wo;
   return tot > 0 ? InpTotalRisk * gW / tot : InpTotalRisk;
}

//+------------------------------------------------------------------+
//| Cỡ lệnh                                                           |
//+------------------------------------------------------------------+
double RoundLot(double lot)
{
   double vstep = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP);
   if(vstep <= 0) return 0;
   return NormalizeDouble(MathFloor(lot / vstep + 1e-9) * vstep, 8);
}
// Trả về lot; st: 0 đúng mức, 1 dùng lô nhỏ nhất (vượt mức), 2 bỏ
double CalcLot(double riskPx, double pct, int &st, double &riskMoney)
{
   st = 0; riskMoney = 0;
   double money = AccountInfoDouble(ACCOUNT_EQUITY) * pct / 100;
   double perLot = PerLot(_Symbol, riskPx);
   double vmin = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MIN), vmax = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MAX);
   if(perLot <= 0) { st = 2; return 0; }
   double lot = RoundLot(money / perLot);
   if(lot < vmin)
   {
      if(vmin * perLot <= InpMinLotX * money) { lot = vmin; st = 1; }
      else { st = 2; riskMoney = vmin * perLot; return 0; }
   }
   lot = MathMin(lot, vmax);
   riskMoney = lot * perLot;
   return lot;
}

void Say(string msg, bool push = true)
{
   Print(msg);
   if(push && InpNotify && !MQLInfoInteger(MQL_TESTER)) SendNotification(msg);
   lastMsg = TimeToString(TimeCurrent(), TIME_DATE | TIME_MINUTES) + "  " + msg;
}
string Px(double p) { return DoubleToString(p, _Digits); }

//+------------------------------------------------------------------+
//| Vào / thoát                                                       |
//+------------------------------------------------------------------+
bool MarginOk(int d, double lot, double px)
{
   double mg = 0;
   if(!OrderCalcMargin(d == 1 ? ORDER_TYPE_BUY : ORDER_TYPE_SELL, _Symbol, lot, px, mg)) return true;
   double eq = AccountInfoDouble(ACCOUNT_EQUITY);
   return AccountInfoDouble(ACCOUNT_MARGIN) + mg <= InpMaxMarginPct / 100 * eq && mg <= AccountInfoDouble(ACCOUNT_MARGIN_FREE);
}
bool OpenTrade(int d, double atr)
{
   string side = d == 1 ? "MUA" : "BÁN";
   if(!InpTrade) { Say("secPhan " + _Symbol + ": " + side + " (chỉ báo, không đặt lệnh)"); return false; }
   double spread = SymbolInfoDouble(_Symbol, SYMBOL_ASK) - SymbolInfoDouble(_Symbol, SYMBOL_BID);
   if(InpMaxSpreadAtr > 0 && spread > InpMaxSpreadAtr * atr) { Say("secPhan " + _Symbol + ": bỏ " + side + " vì spread lớn " + Px(spread)); return false; }
   double riskPx = gSlX * atr, pct = SharePct();
   int st; double rm;
   double lot = CalcLot(riskPx, pct, st, rm);
   if(st == 2) { Say("secPhan " + _Symbol + ": bỏ " + side + ", lô nhỏ nhất rủi ro " + DoubleToString(rm, 2) + " quá " + DoubleToString(InpMinLotX, 1) + " lần mức"); return false; }
   double px = d == 1 ? SymbolInfoDouble(_Symbol, SYMBOL_ASK) : SymbolInfoDouble(_Symbol, SYMBOL_BID);
   if(!MarginOk(d, lot, px)) { Say("secPhan " + _Symbol + ": bỏ " + side + " vì không đủ ký quỹ"); return false; }
   double sl = NormalizeDouble(px - d * riskPx, _Digits);
   string cmt = "secPhan " + SECPHAN_VER;
   bool ok = d == 1 ? trade.Buy(lot, _Symbol, 0, sl, 0, cmt) : trade.Sell(lot, _Symbol, 0, sl, 0, cmt);
   if(!ok) { Say("secPhan " + _Symbol + ": lỗi đặt lệnh " + IntegerToString(trade.ResultRetcode()) + " " + trade.ResultRetcodeDescription()); return false; }
   double fill = trade.ResultPrice() > 0 ? trade.ResultPrice() : px;
   GVSet("entry", fill); GVSet("risk", riskPx);
   double eq = AccountInfoDouble(ACCOUNT_EQUITY);
   Say("secPhan " + _Symbol + ": " + side + " " + DoubleToString(lot, 2) + " lot " + Px(fill) + " · SL " + Px(sl) +
       " · rủi ro " + DoubleToString(100 * rm / eq, 1) + "%" + (st == 1 ? " (lô nhỏ nhất)" : ""));
   return true;
}
void CloseGroup(string why)
{
   double entry = GVGet("entry", 0), risk = GVGet("risk", 0), profit = 0, px = 0; int d = 0; bool any = false;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong tk = PositionGetTicket(i);
      if(tk == 0 || PositionGetString(POSITION_SYMBOL) != _Symbol || PositionGetInteger(POSITION_MAGIC) != InpMagic) continue;
      profit += PositionGetDouble(POSITION_PROFIT) + PositionGetDouble(POSITION_SWAP);
      px = PositionGetDouble(POSITION_PRICE_CURRENT); d = PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY ? 1 : -1;
      if(!trade.PositionClose(tk)) Say("secPhan " + _Symbol + ": lỗi đóng lệnh " + IntegerToString(trade.ResultRetcode()));
      any = true;
   }
   if(!any) return;
   double r = risk > 0 ? (px - entry) * d / risk : 0;
   Say("secPhan " + _Symbol + ": đóng " + (r >= 0 ? "+" : "") + DoubleToString(r, 2) + "R (" + DoubleToString(profit, 2) + ") · " + why);
}

//+------------------------------------------------------------------+
//| Chia lại khối lượng khi số mã có lệnh đổi                         |
//+------------------------------------------------------------------+
void Rebalance()
{
   if(!InpTrade || !InpRebalance) return;
   double vol, sl, cur;
   int d = GroupInfo(_Symbol, vol, sl, cur);
   if(d == 0 || sl <= 0 || cur <= 0) return;
   double target = AccountInfoDouble(ACCOUNT_EQUITY) * SharePct() / 100;
   if(MathAbs(cur - target) <= InpRebalTol / 100 * target) return;
   double vmin = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MIN);
   if(cur > target)
   {
      // giảm: đóng bớt theo tỷ lệ, giữ ít nhất lô nhỏ nhất
      double cut = RoundLot(vol * (cur - target) / cur);
      if(cut < vmin || vol - cut < vmin) return;
      for(int i = PositionsTotal() - 1; i >= 0 && cut >= vmin; i--)
      {
         ulong tk = PositionGetTicket(i);
         if(tk == 0 || PositionGetString(POSITION_SYMBOL) != _Symbol || PositionGetInteger(POSITION_MAGIC) != InpMagic) continue;
         double v = PositionGetDouble(POSITION_VOLUME);
         double c = MathMin(cut, v);
         if(v - c < vmin && c < v) c = RoundLot(v - vmin);
         if(c < vmin) continue;
         bool ok = c >= v ? trade.PositionClose(tk) : trade.PositionClosePartial(tk, c);
         if(ok) cut -= c;
      }
      double v2, s2, c2; GroupInfo(_Symbol, v2, s2, c2);
      Say("secPhan " + _Symbol + ": chia lại vốn, giảm còn " + DoubleToString(v2, 2) + " lot (rủi ro " + DoubleToString(100 * c2 / AccountInfoDouble(ACCOUNT_EQUITY), 1) + "%)", false);
   }
   else
   {
      // tăng: thêm lệnh cùng chiều, cùng SL; rủi ro phần thêm tính từ giá hiện tại tới SL
      double px = d == 1 ? SymbolInfoDouble(_Symbol, SYMBOL_ASK) : SymbolInfoDouble(_Symbol, SYMBOL_BID);
      if((px - sl) * d <= 0) return;
      double per = PerLot(_Symbol, MathAbs(px - sl));
      if(per <= 0) return;
      double add = RoundLot((target - cur) / per);
      if(add < vmin || !MarginOk(d, add, px)) return;
      string cmt = "secPhan " + SECPHAN_VER + " +";
      bool ok = d == 1 ? trade.Buy(add, _Symbol, 0, sl, 0, cmt) : trade.Sell(add, _Symbol, 0, sl, 0, cmt);
      if(ok) Say("secPhan " + _Symbol + ": chia lại vốn, thêm " + DoubleToString(add, 2) + " lot cùng SL " + Px(sl), false);
   }
}

//+------------------------------------------------------------------+
//| Nến khung lướt vừa đóng                                           |
//+------------------------------------------------------------------+
int RefDirAt(const MqlRates &m[], int nm, datetime decOpenUtc)
{
   // hướng Supertrend(10,3) của nến quy chiếu ĐÃ ĐÓNG trước nến quy chiếu chứa giờ mở nến lướt (như TradingView d[1])
   MqlRates rb[]; int nr = BuildBars(m, nm, gRefMin, rb);
   if(nr < 30) return 0;
   int d[]; double l[]; CalcSupertrend(rb, nr, 3.0, 10, d, l);
   long P = gRefMin * 60;
   datetime key = (datetime)((long)decOpenUtc - ((long)decOpenUtc % P));
   for(int i = nr - 1; i >= 1; i--) if(rb[i].time == key) return d[i - 1];
   // nến quy chiếu chứa giờ mở nến lướt chưa đóng: lấy nến đã đóng cuối cùng có giờ mở < key
   for(int i = nr - 1; i >= 0; i--) if(rb[i].time < key) return d[i];
   return 0;
}
void OnDecisionBar(const MqlRates &b[], int n, const MqlRates &m[], int nm)
{
   if(n < 60) { Print("secPhan: chưa đủ nến ", MinName(gLowMin)); return; }
   int sd[]; double sline[]; CalcSupertrend(b, n, gFac, InpStLen, sd, sline);
   double atr[]; CalcAtr(b, n, 14, atr);
   int k = n - 1;
   bool flipUp = sd[k] < 0 && sd[k - 1] > 0;
   bool flipDn = sd[k] > 0 && sd[k - 1] < 0;
   double vol, sl, cur;
   int pos = GroupInfo(_Symbol, vol, sl, cur);
   if(pos == 1 && flipDn) { CloseGroup("Supertrend " + MinName(gLowMin) + " đổi chiều"); pos = 0; }
   if(pos == -1 && flipUp) { CloseGroup("Supertrend " + MinName(gLowMin) + " đổi chiều"); pos = 0; }
   if(!(flipUp || flipDn)) return;
   int dRef = gUseRef ? RefDirAt(m, nm, b[k].time) : 0;
   bool refBuy = !gUseRef || dRef == -1, refSell = !gUseRef || dRef == 1;
   if(flipUp && gSide != -1)
   {
      if(refBuy) { if(pos == 0) OpenTrade(1, atr[k]); }
      else if(InpCtrNotify) Say("secPhan [ngược QC, vào tay]: MUA " + _Symbol + " " + Px(b[k].close) + " · SL " + Px(b[k].close - gSlX * atr[k]));
   }
   if(flipDn && gSide != 1)
   {
      if(refSell) { if(pos == 0) OpenTrade(-1, atr[k]); }
      else if(InpCtrNotify) Say("secPhan [ngược QC, vào tay]: BÁN " + _Symbol + " " + Px(b[k].close) + " · SL " + Px(b[k].close + gSlX * atr[k]));
   }
}

//+------------------------------------------------------------------+
//| Báo động vốn, báo đang chạy (một biểu đồ gửi, dùng GlobalVariable) |
//+------------------------------------------------------------------+
void AccountWatch()
{
   double eq = AccountInfoDouble(ACCOUNT_EQUITY);
   if(eq <= 0) return;
   if(!GlobalVariableCheck(gva + "start")) GASet("start", InpStartCap > 0 ? InpStartCap : eq);
   double start = InpStartCap > 0 ? InpStartCap : GAGet("start", eq);
   double peak = MathMax(GAGet("peak", eq), eq); GASet("peak", peak);
   // vốn dưới X% vốn gốc
   bool low = InpAlertLowPct > 0 && eq < start * InpAlertLowPct / 100;
   double fl = GAGet("fLow", 0);
   if(low && fl == 0 && GlobalVariableSetOnCondition(gva + "fLow", 1, 0))
      Say("secPhan ⚠ vốn " + DoubleToString(eq, 0) + " dưới " + DoubleToString(InpAlertLowPct, 0) + "% vốn gốc " + DoubleToString(start, 0) + ". Robot vẫn chạy.");
   if(!low && fl == 1 && eq > start * (InpAlertLowPct + 5) / 100) GASet("fLow", 0);
   // tụt X% từ đỉnh
   double dd = 100 * (peak - eq) / peak;
   bool ddHit = InpAlertDdPct > 0 && dd >= InpAlertDdPct;
   double fd = GAGet("fDd", 0);
   if(ddHit && fd == 0 && GlobalVariableSetOnCondition(gva + "fDd", 1, 0))
      Say("secPhan ⚠ vốn " + DoubleToString(eq, 0) + " tụt " + DoubleToString(dd, 0) + "% từ đỉnh " + DoubleToString(peak, 0) + ". Robot vẫn chạy.");
   if(!ddHit && fd == 1 && dd < InpAlertDdPct - 5) GASet("fDd", 0);
   // báo đang chạy mỗi giờ (giờ Việt Nam)
   if(InpHeartbeat)
   {
      double hk = (double)((long)TimeGMT() / 3600);
      double last = GAGet("hb", 0);
      if(hk > last && GlobalVariableSetOnCondition(gva + "hb", hk, last))
      {
         if(last > 0)
         {
            double w; string l; int ns = OpenSymbols("", w, l);
            MqlDateTime vn; TimeToStruct(TimeGMT() + 7 * 3600, vn);
            Say("secPhan ✓ " + StringFormat("%02d:00", vn.hour) + " · vốn " + DoubleToString(eq, 0) + " · " + IntegerToString(ns) + " mã có lệnh" + (ns > 0 ? " (" + l + ")" : ""));
         }
      }
   }
}

void ShowStatus()
{
   double vol, sl, cur; int pos = GroupInfo(_Symbol, vol, sl, cur);
   double eq = AccountInfoDouble(ACCOUNT_EQUITY);
   string s = "secPhan v" + SECPHAN_VER + " · © @phucduckhanh\n" +
              AssetName(gAsset) + " · " + (gIntra ? "lướt " + MinName(gLowMin) + (gUseRef ? " · QC " + MinName(gRefMin) : " · không lọc QC") : "nến ngày") +
              " · ST " + IntegerToString(InpStLen) + "/" + DoubleToString(gFac, 1) + " · SL " + DoubleToString(gSlX, 1) + " ATR" + (gSide == 1 ? " · chỉ MUA" : gSide == -1 ? " · chỉ BÁN" : "") + "\n" +
              "Rủi ro mã này " + DoubleToString(SharePct(), 2) + "% (tổng " + DoubleToString(InpTotalRisk, 1) + "%)" + (InpTrade ? "" : " · CHỈ BÁO") + "\n" +
              "Lệnh: " + (pos == 0 ? "chưa có" : (pos == 1 ? "MUA " : "BÁN ") + DoubleToString(vol, 2) + " lot · SL " + Px(sl) + " · rủi ro " + DoubleToString(eq > 0 ? 100 * cur / eq : 0, 1) + "%") + "\n" + lastMsg;
   Comment(s);
}

//+------------------------------------------------------------------+
int OnInit()
{
   SetParams();
   gvp = "secPhan_" + _Symbol + "_" + IntegerToString(InpMagic) + "_";
   gva = "secPhan_acc_" + IntegerToString(InpMagic) + "_";
   trade.SetExpertMagicNumber(InpMagic);
   trade.SetTypeFillingBySymbol(_Symbol);
   trade.SetDeviationInPoints(50);
   lastM15 = 0; lastDecKey = 0;
   Print("secPhan v", SECPHAN_VER, " ", _Symbol, " ", AssetName(gAsset), gIntra ? " lướt " + MinName(gLowMin) : " nến ngày",
         gUseRef ? " QC " + MinName(gRefMin) : " không lọc QC", " hệ số ", gFac, " SL ", gSlX, " ATR, giờ máy chủ ",
         gTzNy ? "GMT+2/+3 (giờ hè Mỹ)" : "GMT" + (gTzFixed >= 0 ? "+" : "") + DoubleToString(gTzFixed / 3600.0, 2));
   EventSetTimer(15);
   Check(true);
   ShowStatus();
   return INIT_SUCCEEDED;
}
void OnDeinit(const int reason) { EventKillTimer(); Comment(""); }

// first = true: chỉ ghi nhận nến đã đóng trước khi bật robot, không vào lệnh theo nến cũ
void Check(bool first = false)
{
   if(gIntra)
   {
      datetime t0 = iTime(_Symbol, PERIOD_M15, 0);
      if(t0 == 0 || t0 == lastM15) return;
      MqlRates m[]; ArraySetAsSeries(m, false);
      int nm = CopyRates(_Symbol, PERIOD_M15, 0, NM15, m);
      if(nm < 500) return;
      lastM15 = t0;
      MqlRates b[]; int n = BuildBars(m, nm, gLowMin, b);
      if(n < 2) return;
      if(b[n - 1].time == lastDecKey) return;
      bool fresh = lastDecKey != 0;
      lastDecKey = b[n - 1].time;
      if(first || !fresh) return;
      OnDecisionBar(b, n, m, nm);
      Rebalance();
   }
   else
   {
      datetime t0 = iTime(_Symbol, PERIOD_D1, 0);
      if(t0 == 0 || t0 == lastM15) return;
      MqlRates r[]; ArraySetAsSeries(r, false);
      int n = CopyRates(_Symbol, PERIOD_D1, 1, ND1, r);
      if(n < 60) return;
      bool fresh = lastM15 != 0;
      lastM15 = t0;
      if(first || !fresh) return;
      MqlRates none[];
      OnDecisionBar(r, n, none, 0);
      Rebalance();
   }
}
void OnTick()  { Check(); }
void OnTimer()
{
   Check();
   static datetime lastMin = 0;
   datetime tm = TimeCurrent() - TimeCurrent() % 60;
   if(tm != lastMin) { lastMin = tm; Rebalance(); AccountWatch(); }
   ShowStatus();
}
//+------------------------------------------------------------------+

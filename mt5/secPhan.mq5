//+------------------------------------------------------------------+
//| secPhan v2.4.0 - robot MT5                                        |
//| © 2026 phucduckhanh. Bảo lưu mọi quyền. Telegram: t.me/phucduckhanh|
//| Logic theo docs/LOGIC.md (v2.x), khớp chỉ báo secPhan TradingView.|
//| Công cụ hỗ trợ, KHÔNG phải lời khuyên đầu tư. Chạy demo trước.    |
//+------------------------------------------------------------------+
#property copyright "© 2026 phucduckhanh"
#property link      "https://t.me/phucduckhanh"
#define SECPHAN_VER "2.4.0"   // phải trùng số phiên bản của tradingview/secPhan.pine
#property version   "2.40"
#property description "Supertrend khung quyết định theo xu hướng khung lớn, thoát khi Supertrend đổi chiều, SL bảo hiểm theo ATR."
#property description "Quản lý vốn: % vốn hiện có mỗi lệnh, tối đa N lệnh mở trên mọi mã, dừng vào lệnh mới khi lỗ ngày."

#include <Trade/Trade.mqh>

enum ENUM_ASSET { ASSET_AUTO = 0,   // Tự nhận
                  ASSET_METAL = 1,  // Vàng/bạc
                  ASSET_CRYPTO = 2, // Crypto
                  ASSET_STOCK = 3,  // Cổ phiếu
                  ASSET_INDEX = 4,  // Chỉ số
                  ASSET_OTHER = 5 };// Ngoại tệ/khác
enum ENUM_PAIR  { PAIR_AUTO = 0,    // Tự động theo mã
                  PAIR_SHORT = 1,   // Ngắn: Ngày -> 1 giờ
                  PAIR_LONG = 2,    // Dài: Tuần -> Ngày
                  PAIR_CUSTOM = 3 };// Tự chọn
enum ENUM_SIDE  { SIDE_AUTO = 0,    // Tự động (cổ phiếu, chỉ số: chỉ MUA)
                  SIDE_BOTH = 1,    // Cả hai
                  SIDE_BUY = 2,     // Chỉ MUA
                  SIDE_SELL = 3 };  // Chỉ BÁN
enum ENUM_CTR   { CTR_AUTO = 0,     // Tự động (crypto khung 4 giờ)
                  CTR_ON = 1,       // Bật
                  CTR_OFF = 2 };    // Tắt

input group "1. Mã và cặp khung"
input ENUM_ASSET      InpAsset    = ASSET_AUTO;  // Loại mã
input ENUM_PAIR       InpPair     = PAIR_AUTO;   // Cặp khung xu hướng -> quyết định
input ENUM_TIMEFRAMES InpTrendTf  = PERIOD_D1;   // Khung xu hướng (khi tự chọn)
input ENUM_TIMEFRAMES InpDecTf    = PERIOD_H1;   // Khung quyết định (khi tự chọn)

input group "2. Tín hiệu"
input bool   InpAutoPar  = true;   // Tham số tối ưu theo mã (như TradingView)
input int    InpStLen    = 10;     // Supertrend: độ dài ATR
input double InpStFactor = 3.0;    // Supertrend: hệ số (khi tắt tối ưu)
input bool   InpUseTrend = true;   // Chỉ vào lệnh theo xu hướng khung lớn (khi tắt tối ưu)
input int    InpEmaLen   = 50;     // EMA khung xu hướng (khi tắt tối ưu)
input double InpSlAtr    = 3.0;    // SL (x ATR 14 khung quyết định, khi tắt tối ưu)
input ENUM_SIDE InpSide  = SIDE_AUTO; // Chiều lệnh
input ENUM_CTR  InpCtr   = CTR_AUTO;  // Lệnh ngược xu hướng ngày khi Supertrend ngày đã đổi chiều

input group "3. Quản lý vốn (tài khoản ký quỹ)"
input double InpRiskPct   = 1.0;   // Rủi ro mỗi lệnh (% vốn hiện có, khuyên 1, không quá 1,5)
input int    InpMaxOpen   = 12;    // Tối đa số lệnh mở cùng lúc trên MỌI mã (cùng mã nhận diện)
input double InpMinLotX   = 2.0;   // Lô nhỏ nhất rủi ro quá bao nhiêu lần mức đặt thì bỏ lệnh
input double InpDayLossPct= 3.0;   // Lỗ trong ngày (%) thì dừng vào lệnh mới tới hôm sau (0 = tắt)
input double InpMaxMarginPct = 50; // Tổng ký quỹ tối đa (% vốn)
input double InpMaxSpreadAtr = 0.25; // Spread tối đa (x ATR, 0 = tắt)

input group "4. Khác"
input long   InpMagic   = 289002;  // Mã nhận diện lệnh (giống nhau trên mọi biểu đồ để đếm chung)
input bool   InpNotify  = true;    // Gửi thông báo về điện thoại (MT5 app)
input bool   InpTrade   = true;    // Cho phép đặt lệnh (tắt = chỉ báo tín hiệu)

//--- tham số thực dùng
ENUM_ASSET      gAsset;
ENUM_TIMEFRAMES gTrendTf, gDecTf;
double gFac, gSlX; int gEmaN; bool gTrendOn, gCtrOn; int gSide; // gSide: 0 cả hai, 1 chỉ MUA, -1 chỉ BÁN
CTrade trade;
datetime lastDecBar = 0;
string gvp, gva, lastMsg = "";

#define NBARS 1500

string GV(string k) { return gvp + k; }
void   GVSet(string k, double v) { GlobalVariableSet(GV(k), v); }
double GVGet(string k, double d) { return GlobalVariableCheck(GV(k)) ? GlobalVariableGet(GV(k)) : d; }

//+------------------------------------------------------------------+
//| Nhận loại mã                                                      |
//+------------------------------------------------------------------+
bool Has(string s, string k) { return StringFind(s, k) >= 0; }
ENUM_ASSET DetectAsset()
{
   if(InpAsset != ASSET_AUTO) return InpAsset;
   string n = _Symbol, p = SymbolInfoString(_Symbol, SYMBOL_PATH);
   StringToUpper(n); StringToUpper(p);
   if(Has(n, "XAU") || Has(n, "XAG") || Has(n, "GOLD") || Has(n, "SILVER") || Has(p, "METAL")) return ASSET_METAL;
   if(Has(p, "CRYPTO") || StringFind(n, "BTC") == 0 || StringFind(n, "ETH") == 0 || StringFind(n, "SOL") == 0 ||
      StringFind(n, "XRP") == 0 || StringFind(n, "LTC") == 0 || StringFind(n, "ADA") == 0 || StringFind(n, "DOGE") == 0) return ASSET_CRYPTO;
   if(Has(p, "INDIC") || Has(p, "INDEX") || Has(n, "NAS100") || Has(n, "US500") || Has(n, "US30") || Has(n, "GER40") || Has(n, "UK100") || Has(n, "JPN225")) return ASSET_INDEX;
   if(Has(p, "SHARE") || Has(p, "STOCK") || Has(p, "EQUIT") || Has(n, ".US") || Has(n, ".NAS") || Has(n, ".NYSE")) return ASSET_STOCK;
   return ASSET_OTHER;
}
string AssetName(ENUM_ASSET a)
{
   return a == ASSET_METAL ? "Vàng/bạc" : a == ASSET_CRYPTO ? "Crypto" : a == ASSET_STOCK ? "Cổ phiếu" : a == ASSET_INDEX ? "Chỉ số" : "Ngoại tệ/khác";
}
string TfName(ENUM_TIMEFRAMES t)
{
   int s = PeriodSeconds(t);
   return s == 900 ? "15 phút" : s == 3600 ? "1 giờ" : s == 14400 ? "4 giờ" : s == 86400 ? "Ngày" : s == 604800 ? "Tuần" : EnumToString(t);
}

void SetParams()
{
   gAsset = DetectAsset();
   bool stockLike = gAsset == ASSET_STOCK || gAsset == ASSET_INDEX;
   bool longMode = InpPair == PAIR_LONG || (InpPair == PAIR_AUTO && stockLike);
   gTrendTf = InpPair == PAIR_CUSTOM ? InpTrendTf : longMode ? PERIOD_W1 : PERIOD_D1;
   gDecTf   = InpPair == PAIR_CUSTOM ? InpDecTf   : longMode ? PERIOD_D1 : PERIOD_H1;
   int decSec = PeriodSeconds(gDecTf);
   bool pMetal = InpAutoPar && gAsset == ASSET_METAL;
   bool pCr1h  = InpAutoPar && gAsset == ASSET_CRYPTO && decSec == 3600;
   bool pCr4h  = InpAutoPar && gAsset == ASSET_CRYPTO && decSec == 14400;
   bool pStk   = InpAutoPar && stockLike && decSec == 86400;
   gFac  = pCr1h ? 2.0 : pCr4h ? 2.5 : pStk ? 3.5 : InpStFactor;
   gEmaN = pMetal ? 100 : InpEmaLen;
   gSlX  = (pCr4h || pStk) ? 2.0 : InpSlAtr;
   gTrendOn = (pCr4h || pStk) ? false : InpUseTrend;
   gCtrOn = gTrendTf == PERIOD_D1 && (InpCtr == CTR_ON || (InpCtr == CTR_AUTO && gAsset == ASSET_CRYPTO && decSec == 14400));
   gSide = InpSide == SIDE_BUY ? 1 : InpSide == SIDE_SELL ? -1 : InpSide == SIDE_BOTH ? 0 : (stockLike ? 1 : 0);
}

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
// EMA như ta.ema (khởi đầu bằng SMA)
void CalcEma(const MqlRates &r[], int n, int len, double &e[])
{
   ArrayResize(e, n);
   double a = 2.0 / (len + 1), s = 0;
   for(int i = 0; i < n; i++)
   {
      if(i < len) { s += r[i].close; e[i] = i == len - 1 ? s / len : EMPTY_VALUE; }
      else e[i] = a * r[i].close + (1 - a) * e[i - 1];
   }
}

// Lấy nến đã đóng của một khung, cũ -> mới; phần tử cuối = nến vừa đóng (shift 1)
int GetRates(ENUM_TIMEFRAMES tf, MqlRates &r[])
{
   ArraySetAsSeries(r, false);
   int n = CopyRates(_Symbol, tf, 1, NBARS, r);
   return n;
}

// Xu hướng khung lớn ĐÃ ĐÓNG trước nến khung lớn chứa thời điểm t: +1 trên EMA, -1 dưới, 0 chưa đủ dữ liệu
int TrendAt(datetime t, ENUM_TIMEFRAMES tf, int emaN)
{
   MqlRates r[]; ArraySetAsSeries(r, false);
   int n = CopyRates(_Symbol, tf, 0, NBARS, r);
   if(n < emaN + 2) return 0;
   double e[]; CalcEma(r, n, emaN, e);
   int k = -1;
   for(int i = n - 1; i >= 0; i--) if(r[i].time <= t) { k = i; break; }
   if(k < 1 || e[k - 1] == EMPTY_VALUE) return 0;
   return r[k - 1].close > e[k - 1] ? 1 : r[k - 1].close < e[k - 1] ? -1 : 0;
}
// Hướng Supertrend ngày (nến ngày đã đóng trước ngày chứa t): -1 tăng, +1 giảm
int DailyStDirAt(datetime t)
{
   MqlRates r[]; ArraySetAsSeries(r, false);
   int n = CopyRates(_Symbol, PERIOD_D1, 0, NBARS, r);
   if(n < 30) return 0;
   int d[]; double l[]; CalcSupertrend(r, n, gFac, InpStLen, d, l);
   int k = -1;
   for(int i = n - 1; i >= 0; i--) if(r[i].time <= t) { k = i; break; }
   if(k < 1) return 0;
   return d[k - 1];
}

//+------------------------------------------------------------------+
//| Vị thế                                                            |
//+------------------------------------------------------------------+
int CountOpenAll()
{
   int n = 0;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong tk = PositionGetTicket(i);
      if(tk != 0 && PositionGetInteger(POSITION_MAGIC) == InpMagic) n++;
   }
   return n;
}
// Vị thế của robot trên mã này: trả về hướng (1/-1/0) và ticket
int MyPosition(ulong &ticket)
{
   ticket = 0;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong tk = PositionGetTicket(i);
      if(tk == 0) continue;
      if(PositionGetString(POSITION_SYMBOL) == _Symbol && PositionGetInteger(POSITION_MAGIC) == InpMagic)
      {
         ticket = tk;
         return PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY ? 1 : -1;
      }
   }
   return 0;
}
double MarginUsedAll() { return AccountInfoDouble(ACCOUNT_MARGIN); }

//+------------------------------------------------------------------+
//| Giới hạn lỗ ngày (dùng chung cho mọi biểu đồ qua GlobalVariable)  |
//+------------------------------------------------------------------+
bool DayLocked()
{
   double eq = AccountInfoDouble(ACCOUNT_EQUITY);
   MqlDateTime dt; TimeToStruct(TimeCurrent(), dt);
   double key = dt.year * 10000 + dt.mon * 100 + dt.day;
   string kk = gva + "dayKey", ke = gva + "dayEq";
   if(!GlobalVariableCheck(kk) || GlobalVariableGet(kk) != key)
   {
      GlobalVariableSet(kk, key); GlobalVariableSet(ke, eq);
   }
   double start = GlobalVariableGet(ke);
   if(InpDayLossPct <= 0 || start <= 0) return false;
   return (eq - start) / start * 100 <= -InpDayLossPct;
}

//+------------------------------------------------------------------+
//| Cỡ lệnh                                                           |
//+------------------------------------------------------------------+
// Trả về lot; st: 0 đúng mức, 1 dùng lô nhỏ nhất (vượt mức), 2 bỏ
double CalcLot(double riskPx, int &st, double &riskMoney)
{
   st = 0; riskMoney = 0;
   double eq = AccountInfoDouble(ACCOUNT_EQUITY);
   double money = eq * InpRiskPct / 100;
   double tv = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_VALUE_LOSS);
   if(tv <= 0) tv = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_VALUE);
   double ts = SymbolInfoDouble(_Symbol, SYMBOL_TRADE_TICK_SIZE);
   double vmin = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MIN), vmax = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MAX), vstep = SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_STEP);
   if(tv <= 0 || ts <= 0 || vstep <= 0 || riskPx <= 0) { st = 2; return 0; }
   double perLot = riskPx / ts * tv;
   double lot = MathFloor(money / perLot / vstep) * vstep;
   if(lot < vmin)
   {
      if(vmin * perLot <= InpMinLotX * money) { lot = vmin; st = 1; }
      else { st = 2; riskMoney = vmin * perLot; return 0; }
   }
   lot = MathMin(lot, vmax);
   riskMoney = lot * perLot;
   return NormalizeDouble(lot, 8);
}

void Say(string msg)
{
   Print(msg);
   if(InpNotify && !MQLInfoInteger(MQL_TESTER)) SendNotification(msg);
   lastMsg = TimeToString(TimeCurrent(), TIME_DATE | TIME_MINUTES) + "  " + msg;
}

//+------------------------------------------------------------------+
//| Vào / thoát                                                       |
//+------------------------------------------------------------------+
bool OpenTrade(int d, double atr, string why)
{
   if(!InpTrade) { Say("secPhan " + _Symbol + ": tín hiệu " + (d == 1 ? "MUA" : "BÁN") + " (chỉ báo, không đặt lệnh) · " + why); return false; }
   if(DayLocked()) { Say("secPhan " + _Symbol + ": bỏ " + (d == 1 ? "MUA" : "BÁN") + " vì đã lỗ " + DoubleToString(InpDayLossPct, 1) + "% trong ngày"); return false; }
   if(CountOpenAll() >= InpMaxOpen) { Say("secPhan " + _Symbol + ": bỏ " + (d == 1 ? "MUA" : "BÁN") + " vì đã đủ " + IntegerToString(InpMaxOpen) + " lệnh mở"); return false; }
   double spread = SymbolInfoDouble(_Symbol, SYMBOL_ASK) - SymbolInfoDouble(_Symbol, SYMBOL_BID);
   if(InpMaxSpreadAtr > 0 && spread > InpMaxSpreadAtr * atr) { Say("secPhan " + _Symbol + ": bỏ lệnh vì spread lớn (" + DoubleToString(spread, _Digits) + ")"); return false; }
   double riskPx = gSlX * atr;
   int st; double rm;
   double lot = CalcLot(riskPx, st, rm);
   if(st == 2) { Say("secPhan " + _Symbol + ": bỏ lệnh vì lô nhỏ nhất rủi ro " + DoubleToString(rm, 2) + " > " + DoubleToString(InpMinLotX, 1) + " lần mức đặt"); return false; }
   double px = d == 1 ? SymbolInfoDouble(_Symbol, SYMBOL_ASK) : SymbolInfoDouble(_Symbol, SYMBOL_BID);
   double sl = NormalizeDouble(px - d * riskPx, _Digits);
   double mg = 0;
   if(OrderCalcMargin(d == 1 ? ORDER_TYPE_BUY : ORDER_TYPE_SELL, _Symbol, lot, px, mg))
   {
      double eq = AccountInfoDouble(ACCOUNT_EQUITY);
      if(MarginUsedAll() + mg > InpMaxMarginPct / 100 * eq || mg > AccountInfoDouble(ACCOUNT_MARGIN_FREE))
      { Say("secPhan " + _Symbol + ": bỏ lệnh vì không đủ ký quỹ (cần " + DoubleToString(mg, 2) + ")"); return false; }
   }
   string cmt = "secPhan " + SECPHAN_VER;
   bool ok = d == 1 ? trade.Buy(lot, _Symbol, 0, sl, 0, cmt) : trade.Sell(lot, _Symbol, 0, sl, 0, cmt);
   if(!ok) { Say("secPhan " + _Symbol + ": lỗi đặt lệnh " + IntegerToString(trade.ResultRetcode()) + " " + trade.ResultRetcodeDescription()); return false; }
   double fill = trade.ResultPrice() > 0 ? trade.ResultPrice() : px;
   GVSet("entry", fill); GVSet("risk", riskPx);
   double eq = AccountInfoDouble(ACCOUNT_EQUITY);
   Say("secPhan " + _Symbol + ": " + (d == 1 ? "MUA " : "BÁN ") + DoubleToString(lot, 2) + " lot giá " + DoubleToString(fill, _Digits) +
       " | SL " + DoubleToString(sl, _Digits) + " | rủi ro " + DoubleToString(rm, 2) + " (" + DoubleToString(100 * rm / eq, 1) + "%)" + (st == 1 ? " lô nhỏ nhất" : "") + " · " + why);
   return true;
}
void CloseTrade(ulong ticket, string why)
{
   if(!InpTrade) return;
   double entry = GVGet("entry", 0), risk = GVGet("risk", 0);
   if(!PositionSelectByTicket(ticket)) return;
   double profit = PositionGetDouble(POSITION_PROFIT) + PositionGetDouble(POSITION_SWAP);
   double px = PositionGetDouble(POSITION_PRICE_CURRENT); long typ = PositionGetInteger(POSITION_TYPE);
   if(trade.PositionClose(ticket))
   {
      double r = risk > 0 ? (px - entry) * (typ == POSITION_TYPE_BUY ? 1 : -1) / risk : 0;
      Say("secPhan " + _Symbol + ": đóng lệnh " + (r >= 0 ? "+" : "") + DoubleToString(r, 2) + "R (" + DoubleToString(profit, 2) + ") · " + why);
   }
   else Say("secPhan " + _Symbol + ": lỗi đóng lệnh " + IntegerToString(trade.ResultRetcode()));
}

//+------------------------------------------------------------------+
//| Xử lý khi nến khung quyết định vừa đóng                           |
//+------------------------------------------------------------------+
void OnDecisionBar()
{
   MqlRates r[];
   int n = GetRates(gDecTf, r);
   if(n < 100) { Print("secPhan: chưa đủ nến ", TfName(gDecTf)); return; }
   int sd[]; double sl[]; CalcSupertrend(r, n, gFac, InpStLen, sd, sl);
   double atr[]; CalcAtr(r, n, 14, atr);
   int k = n - 1;                        // nến vừa đóng
   bool flipUp = sd[k] < 0 && sd[k - 1] > 0;
   bool flipDn = sd[k] > 0 && sd[k - 1] < 0;
   datetime t = r[k].time;
   ulong tk; int pos = MyPosition(tk);
   // thoát khi Supertrend đổi chiều ngược lệnh
   if(pos == 1 && flipDn) { CloseTrade(tk, "Supertrend " + TfName(gDecTf) + " đổi chiều"); pos = 0; }
   if(pos == -1 && flipUp) { CloseTrade(tk, "Supertrend " + TfName(gDecTf) + " đổi chiều"); pos = 0; }
   if(pos != 0 || !(flipUp || flipDn)) return;
   int tr = gTrendOn ? TrendAt(t, gTrendTf, gEmaN) : 0;
   bool tUp = tr == 1, tDn = tr == -1;
   int dst = gCtrOn ? DailyStDirAt(t) : 0;
   bool ctrBuy = gCtrOn && tDn && dst < 0, ctrSell = gCtrOn && tUp && dst > 0;
   bool okBuy  = gSide != -1 && (!gTrendOn || tUp || ctrBuy);
   bool okSell = gSide != 1 && (!gTrendOn || tDn || ctrSell);
   if(flipUp && okBuy)  OpenTrade(1, atr[k], "Supertrend " + TfName(gDecTf) + " chuyển TĂNG" + (ctrBuy ? " (lệnh ngược xu hướng ngày)" : ""));
   if(flipDn && okSell) OpenTrade(-1, atr[k], "Supertrend " + TfName(gDecTf) + " chuyển GIẢM" + (ctrSell ? " (lệnh ngược xu hướng ngày)" : ""));
}

void ShowStatus()
{
   ulong tk; int pos = MyPosition(tk);
   string s = "secPhan v" + SECPHAN_VER + " · © @phucduckhanh\n" +
              AssetName(gAsset) + " · " + TfName(gTrendTf) + " -> " + TfName(gDecTf) +
              " · Supertrend " + IntegerToString(InpStLen) + "/" + DoubleToString(gFac, 1) + " · SL " + DoubleToString(gSlX, 1) + " ATR · lọc " +
              (gTrendOn ? "EMA" + IntegerToString(gEmaN) + " " + TfName(gTrendTf) : "không") + (gSide == 1 ? " · chỉ MUA" : gSide == -1 ? " · chỉ BÁN" : "") + "\n" +
              "Rủi ro " + DoubleToString(InpRiskPct, 2) + "%/lệnh · lệnh mở " + IntegerToString(CountOpenAll()) + "/" + IntegerToString(InpMaxOpen) +
              (DayLocked() ? " · DỪNG: đã lỗ " + DoubleToString(InpDayLossPct, 1) + "% hôm nay" : "") + (InpTrade ? "" : " · CHỈ BÁO, không đặt lệnh") + "\n" +
              "Lệnh mã này: " + (pos == 1 ? "MUA" : pos == -1 ? "BÁN" : "chưa có") + "\n" + lastMsg;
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
   lastDecBar = iTime(_Symbol, gDecTf, 0);   // không vào lệnh theo nến đã đóng trước khi bật robot
   Print("secPhan v", SECPHAN_VER, " ", _Symbol, " ", AssetName(gAsset), " ", TfName(gTrendTf), " -> ", TfName(gDecTf),
         " hệ số ", gFac, " SL ", gSlX, " ATR, lọc ", gTrendOn ? "EMA" + IntegerToString(gEmaN) : "không");
   EventSetTimer(15);
   ShowStatus();
   return INIT_SUCCEEDED;
}
void OnDeinit(const int reason) { EventKillTimer(); Comment(""); }
void Check()
{
   datetime t0 = iTime(_Symbol, gDecTf, 0);
   if(t0 != 0 && t0 != lastDecBar)
   {
      lastDecBar = t0;
      OnDecisionBar();
   }
}
void OnTick()  { Check(); }
void OnTimer() { Check(); ShowStatus(); }
//+------------------------------------------------------------------+

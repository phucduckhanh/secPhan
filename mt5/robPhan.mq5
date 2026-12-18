//+------------------------------------------------------------------+
//| robPhan v1.0.0 - robot MT5 theo tín hiệu secPhan 2.1.0             |
//| © 2026 phucduckhanh. Bảo lưu mọi quyền. Telegram: t.me/phucduckhanh|
//| Logic: docs/LOGIC.md nhánh robPhan; tín hiệu theo secPhan 2.1.0    |
//| (docs/LOGIC.md nhánh main). Công cụ hỗ trợ, KHÔNG phải lời khuyên  |
//| đầu tư. Chạy demo trước.                                           |
//+------------------------------------------------------------------+
#property copyright "© 2026 phucduckhanh"
#property link      "https://t.me/phucduckhanh"
#define ROBPHAN_VER "1.0.0"   // số bản robPhan (A.B.C như secPhan); tín hiệu theo secPhan 2.1.0
#property version   "1.00"
#property description "Tín hiệu như secPhan 2.1.0: Supertrend khung giao dịch đảo chiều ở nến đã đóng, tham số theo mã/loại × khung (Cá nhân hoá); khung tham chiếu mặc định chỉ xem."
#property description "Thoát khi Supertrend đổi chiều ở nến đóng hoặc chạm SL bảo hiểm k×ATR. Tổng rủi ro 3% vốn chia theo tỷ trọng mã đang có lệnh."

#include <Trade/Trade.mqh>

enum ENUM_ASSET { ASSET_AUTO = 0,   // Tự nhận
                  ASSET_OTHER = 1,  // Ngoại tệ/CFD/khác
                  ASSET_METAL = 2,  // Vàng/bạc
                  ASSET_CRYPTO = 3, // Crypto
                  ASSET_USIDX = 4,  // Cổ phiếu Mỹ + Chỉ số
                  ASSET_VN = 5 };   // Cổ phiếu Việt Nam (sau cùng)
enum ENUM_TF    { TF_15 = 15,       // 15 phút
                  TF_30 = 30,       // 30 phút
                  TF_45 = 45,       // 45 phút (mặc định)
                  TF_60 = 60,       // 1 giờ
                  TF_240 = 240,     // 4 giờ
                  TF_D1 = 1440 };   // Ngày (nến D1 của sàn)
enum ENUM_SIDE  { SIDE_AUTO = 0,    // Tự động (cổ phiếu Mỹ, CP VN: chỉ MUA; chỉ số, mã khác: hai chiều)
                  SIDE_BOTH = 1,    // Cả hai
                  SIDE_BUY = 2,     // Chỉ MUA
                  SIDE_SELL = 3 };  // Chỉ BÁN
enum ENUM_TZ    { TZ_AUTO = 0,      // Tự nhận (GMT+2/+3 theo giờ hè Mỹ nếu máy chủ như Pepperstone)
                  TZ_NY = 1,        // GMT+2, giờ hè Mỹ GMT+3 (Pepperstone, IC Markets)
                  TZ_FIXED = 2 };   // Cố định bằng độ lệch hiện tại

input group "1. Tín hiệu (theo secPhan 2.1.0)"
input ENUM_TF    InpTf       = TF_45;      // Khung giao dịch (dưới Ngày: dựng từ nến M15 theo mốc giờ UTC)
input ENUM_ASSET InpAsset    = ASSET_AUTO; // Loại mã
input bool   InpPersonal     = true;       // Cá nhân hoá: Supertrend theo mã/loại × khung như secPhan
input bool   InpSymProfile   = true;       // Dùng hồ sơ theo mã (XAUUSD/ETH 45' 14/2, XAGUSD 45' 7/3; đo trên OANDA/Binance)
input int    InpStLen        = 10;         // Supertrend: độ dài ATR (khi không có hồ sơ)
input double InpStFactor     = 3.0;        // Supertrend: hệ số (khi không có hồ sơ)
input bool   InpRefFilter    = false;      // Lọc vào theo khung tham chiếu (secPhan mặc định chỉ xem; bật thì Cá nhân hoá tắt như secPhan)
input ENUM_SIDE InpSide      = SIDE_AUTO;  // Chiều lệnh
input ENUM_TZ    InpTz       = TZ_AUTO;    // Giờ máy chủ (để dựng nến theo mốc UTC như TradingView)

input group "2. SL bảo hiểm đặt trên sàn"
input bool   InpSlAuto    = true;  // SL tự động: vàng/bạc, ngoại tệ 3 ATR; mã khác 2 ATR (như robot 1.0.0)
input double InpSlAtr     = 2.5;   // SL × ATR14 khung giao dịch (khi tắt tự động)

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
input bool   InpCtrNotify = true;  // Khi bật lọc: báo tín hiệu ngược tham chiếu (để vào tay, robot không vào)

input group "5. Khác"
input long   InpMagic   = 289002;  // Mã nhận diện lệnh (giống nhau trên mọi biểu đồ để chia vốn chung)
input bool   InpTrade   = true;    // Cho phép đặt lệnh (tắt = chỉ báo tín hiệu)
input bool   InpJournal = true;    // Ghi nhật ký lệnh (Common/Files: robPhan-nhatky-<tài khoản>.csv) để đối chiếu với TradingView

//--- tham số thực dùng
ENUM_ASSET gAsset;
bool   gIntra, gUseRef;
int    gLowMin, gRefMin, gSide, gStLen, gProfile;   // gSide: 0 cả hai, 1 chỉ MUA, -1 chỉ BÁN
double gFac, gSlX, gW;
string gParWhy;
bool   gTzNy; long gTzFixed;
CTrade trade;
datetime lastM15 = 0, lastDecKey = 0;
string gvp, gva, lastMsg = "";
// lệnh đóng chưa xong: thử lại mỗi phút; đảo chiều chờ đóng xong mới vào (trong cùng nến giao dịch)
bool   gPendClose = false; string gPendWhy = "";
int    gPendOpen = 0; double gPendAtr = 0; datetime gPendKey = 0;

#define NM15 6000
#define ND1  1500

string GV(string k) { return gvp + k; }
void   GVSet(string k, double v) { GlobalVariableSet(GV(k), v); }
double GVGet(string k, double d) { return GlobalVariableCheck(GV(k)) ? GlobalVariableGet(GV(k)) : d; }
double GAGet(string k, double d) { return GlobalVariableCheck(gva + k) ? GlobalVariableGet(gva + k) : d; }
void   GASet(string k, double v) { GlobalVariableSet(gva + k, v); }
// GlobalVariableSetOnCondition chỉ chạy khi biến đã tồn tại: tạo sẵn (giá trị 0) nếu chưa có
void   GAEnsure(string k) { if(!GlobalVariableCheck(gva + k)) GlobalVariableSet(gva + k, 0); }

//+------------------------------------------------------------------+
//| Nhận loại mã: 5 loại như secPhan, theo thứ tự đã thống nhất       |
//| Ngoại tệ/CFD → Vàng/bạc → Crypto → Mỹ + Chỉ số → CP Việt Nam      |
//+------------------------------------------------------------------+
bool Has(string s, string k) { return StringFind(s, k) >= 0; }
bool IsStockSym(string sym)
{
   string n = sym, p = SymbolInfoString(sym, SYMBOL_PATH);
   StringToUpper(n); StringToUpper(p);
   return Has(p, "SHARE") || Has(p, "STOCK") || Has(p, "EQUIT") || Has(n, ".US") || Has(n, ".NAS") || Has(n, ".NYSE");
}
bool IsVnIndex(string sym) { string n = sym; StringToUpper(n); return Has(n, "VNINDEX") || Has(n, "VN30"); }
ENUM_ASSET DetectAsset(string sym)
{
   if(InpAsset != ASSET_AUTO && sym == _Symbol) return InpAsset;
   string n = sym, p = SymbolInfoString(sym, SYMBOL_PATH);
   StringToUpper(n); StringToUpper(p);
   if(SymbolInfoString(sym, SYMBOL_CURRENCY_PROFIT) == "VND" || Has(p, "VIETNAM") || IsVnIndex(sym)) return ASSET_VN;
   if(Has(n, "XAU") || Has(n, "XAG") || Has(n, "GOLD") || Has(n, "SILVER") || Has(p, "METAL")) return ASSET_METAL;
   if(Has(p, "CRYPTO") || StringFind(n, "BTC") == 0 || StringFind(n, "ETH") == 0 || StringFind(n, "SOL") == 0 ||
      StringFind(n, "XRP") == 0 || StringFind(n, "LTC") == 0 || StringFind(n, "ADA") == 0 || StringFind(n, "DOGE") == 0 || StringFind(n, "BNB") == 0) return ASSET_CRYPTO;
   if(Has(n, "NAS100") || Has(n, "US500") || Has(n, "US30") || Has(n, "US2000") || Has(n, "SPX") || Has(n, "NDX")) return ASSET_USIDX;
   if(IsStockSym(sym) && SymbolInfoString(sym, SYMBOL_CURRENCY_PROFIT) == "USD") return ASSET_USIDX;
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
   return a == ASSET_OTHER ? "Ngoại tệ/CFD/khác" : a == ASSET_METAL ? "Vàng/bạc" : a == ASSET_CRYPTO ? "Crypto" : a == ASSET_USIDX ? "Mỹ + Chỉ số" : "Cổ phiếu VN";
}
string MinName(int m) { return m >= 1440 ? "Ngày" : m < 60 ? IntegerToString(m) + "'" : m % 60 == 0 ? IntegerToString(m / 60) + " giờ" : IntegerToString(m) + "'"; }

//+------------------------------------------------------------------+
//| Tham số Supertrend như secPhan 2.1.0 (f_profile, f_pN, f_pF)      |
//| 1 = 14/2 (XAUUSD 45', ETH 45'), 2 = 7/3 (XAGUSD 45'),             |
//| 3 = 20/5 (Mỹ + Chỉ số 4 giờ), 4 = 10/2,5 (Crypto 45'), 0 = tay    |
//+------------------------------------------------------------------+
int ProfileOf(string sym, ENUM_ASSET a, int tfMin)
{
   if(!InpPersonal || InpRefFilter) return 0;   // secPhan: bật lọc tham chiếu thì không dùng hồ sơ
   // secPhan: cổ phiếu chỉ nhận hồ sơ khi chiều chỉ MUA, mã khác khi hai chiều
   bool stock = IsStockSym(sym);
   if(stock ? gSide != 1 : gSide != 0) return 0;
   string n = sym; StringToUpper(n);
   if(InpSymProfile && tfMin == 45)
   {
      if(StringFind(n, "XAUUSD") == 0 || StringFind(n, "ETHUSD") == 0) return 1;
      if(StringFind(n, "XAGUSD") == 0) return 2;
   }
   if(a == ASSET_USIDX && tfMin == 240) return 3;
   if(a == ASSET_CRYPTO && tfMin == 45) return 4;
   return 0;
}
int    ProfLen(int p) { return p == 1 ? 14 : p == 2 ? 7 : p == 3 ? 20 : p == 4 ? 10 : InpStLen; }
double ProfFac(int p) { return p == 1 ? 2.0 : p == 2 ? 3.0 : p == 3 ? 5.0 : p == 4 ? 2.5 : InpStFactor; }

void SetParams()
{
   gAsset = DetectAsset(_Symbol);
   bool stock = IsStockSym(_Symbol);
   gLowMin = (int)InpTf;
   gIntra = gLowMin < 1440;
   gSide = InpSide == SIDE_BUY ? 1 : InpSide == SIDE_SELL ? -1 : InpSide == SIDE_BOTH ? 0 : ((stock || gAsset == ASSET_VN) && !IsVnIndex(_Symbol) ? 1 : 0);
   gProfile = ProfileOf(_Symbol, gAsset, gLowMin);
   gStLen = ProfLen(gProfile); gFac = ProfFac(gProfile);
   gParWhy = gProfile == 1 || gProfile == 2 ? "hồ sơ theo mã" : gProfile >= 3 ? "theo loại × khung (đợt 9)" : InpPersonal && !InpRefFilter ? "cơ sở, chưa có hồ sơ" : "tham số tay";
   // khung tham chiếu như secPhan: khung > 1 giờ dùng Ngày; Crypto 4 giờ; Mỹ + Chỉ số, CP VN Ngày; còn lại 3 giờ
   gRefMin = gLowMin > 60 ? 1440 : gAsset == ASSET_CRYPTO ? 240 : (gAsset == ASSET_USIDX || gAsset == ASSET_VN) ? 1440 : 180;
   gUseRef = InpRefFilter && gIntra && gRefMin > gLowMin;
   gSlX = !InpSlAuto ? InpSlAtr : (gAsset == ASSET_METAL || gAsset == ASSET_OTHER) ? 3.0 : 2.0;
   gW = WeightOf(_Symbol);
   // giờ máy chủ
   long cur = (long)MathRound((double)(TimeTradeServer() - TimeGMT()) / 900.0) * 900;
   gTzFixed = cur;
   // Strategy Tester: TimeGMT() = giờ máy chủ mô phỏng nên độ lệch tự nhận ra 0 -> mặc định coi dữ liệu như Pepperstone (GMT+2/+3)
   bool tester = (bool)MQLInfoInteger(MQL_TESTER);
   gTzNy = InpTz == TZ_NY || (InpTz == TZ_AUTO && (tester || cur == 7200 || cur == 10800));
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
// Tổng tiền rủi ro (giá vào -> SL) của các lệnh robot trên mọi mã, trừ mã ex
double RiskMoneyOthers(string ex)
{
   double s = 0;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong tk = PositionGetTicket(i);
      if(tk == 0 || PositionGetInteger(POSITION_MAGIC) != InpMagic) continue;
      string sym = PositionGetString(POSITION_SYMBOL);
      if(sym == ex) continue;
      double sl = PositionGetDouble(POSITION_SL);
      if(sl > 0) s += PositionGetDouble(POSITION_VOLUME) * PerLot(sym, MathAbs(PositionGetDouble(POSITION_PRICE_OPEN) - sl));
   }
   return s;
}
// % còn trống trong tổng rủi ro (trần cứng): tổng % - % các mã khác đang chiếm
double FreePct()
{
   double eq = AccountInfoDouble(ACCOUNT_EQUITY);
   return eq > 0 ? MathMax(0, InpTotalRisk - 100 * RiskMoneyOthers(_Symbol) / eq) : 0;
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
// Nhật ký CSV chung mọi biểu đồ (thư mục Common\Files), mỗi dòng một sự kiện
void Journal(string ev, string detail)
{
   if(!InpJournal || MQLInfoInteger(MQL_TESTER)) return;
   string fn = "robPhan-nhatky-" + IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN)) + ".csv";
   bool isNew = !FileIsExist(fn, FILE_COMMON);
   int h = FileOpen(fn, FILE_READ | FILE_WRITE | FILE_CSV | FILE_ANSI | FILE_COMMON | FILE_SHARE_READ | FILE_SHARE_WRITE, ';');
   if(h == INVALID_HANDLE) return;
   FileSeek(h, 0, SEEK_END);
   if(isNew) FileWrite(h, "gio_UTC", "ma", "su_kien", "chi_tiet", "phien_ban");
   FileWrite(h, TimeToString(TimeGMT(), TIME_DATE | TIME_SECONDS), _Symbol, ev, detail, ROBPHAN_VER);
   FileClose(h);
}
// Lệnh gửi đi đã thực hiện chưa (không chỉ dựa vào true/false của CTrade)
bool TradeDone()
{
   uint rc = trade.ResultRetcode();
   return rc == TRADE_RETCODE_DONE || rc == TRADE_RETCODE_DONE_PARTIAL || rc == TRADE_RETCODE_PLACED;
}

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
bool OpenTrade(int d, double atr, double sigPx = 0)
{
   string side = d == 1 ? "MUA" : "BÁN";
   if(!InpTrade) { Say("robPhan " + _Symbol + ": " + side + " (chỉ báo, không đặt lệnh)"); return false; }
   double spread = SymbolInfoDouble(_Symbol, SYMBOL_ASK) - SymbolInfoDouble(_Symbol, SYMBOL_BID);
   if(InpMaxSpreadAtr > 0 && spread > InpMaxSpreadAtr * atr) { Say("robPhan " + _Symbol + ": bỏ " + side + " vì spread lớn " + Px(spread)); Journal("BO_SPREAD", side + " spread " + Px(spread)); return false; }
   // trần cứng: không vượt tổng rủi ro dù các mã khác chưa kịp chia lại
   double riskPx = gSlX * atr, pct = MathMin(SharePct(), FreePct());
   if(pct <= 0) { Say("robPhan " + _Symbol + ": bỏ " + side + " vì các mã khác đã dùng hết tổng rủi ro " + DoubleToString(InpTotalRisk, 1) + "%"); return false; }
   int st; double rm;
   double lot = CalcLot(riskPx, pct, st, rm);
   if(st == 2) { Say("robPhan " + _Symbol + ": bỏ " + side + ", lô nhỏ nhất rủi ro " + DoubleToString(rm, 2) + " quá " + DoubleToString(InpMinLotX, 1) + " lần mức"); return false; }
   double px = d == 1 ? SymbolInfoDouble(_Symbol, SYMBOL_ASK) : SymbolInfoDouble(_Symbol, SYMBOL_BID);
   if(!MarginOk(d, lot, px)) { Say("robPhan " + _Symbol + ": bỏ " + side + " vì không đủ ký quỹ"); return false; }
   double sl = NormalizeDouble(px - d * riskPx, _Digits);
   string cmt = "robPhan " + ROBPHAN_VER;
   bool ok = d == 1 ? trade.Buy(lot, _Symbol, 0, sl, 0, cmt) : trade.Sell(lot, _Symbol, 0, sl, 0, cmt);
   if(!ok || !TradeDone()) { Say("robPhan " + _Symbol + ": lỗi đặt lệnh " + IntegerToString(trade.ResultRetcode()) + " " + trade.ResultRetcodeDescription()); Journal("LOI_VAO", side + " retcode " + IntegerToString(trade.ResultRetcode())); return false; }
   double fill = trade.ResultPrice() > 0 ? trade.ResultPrice() : px;
   Journal("VAO", side + " lot " + DoubleToString(trade.ResultVolume() > 0 ? trade.ResultVolume() : lot, 2) + " gia_tin_hieu " + Px(sigPx) + " gia_gui " + Px(px) + " gia_khop " + Px(fill) +
           " truot " + Px((fill - px) * d) + " spread " + Px(spread) + " SL " + Px(sl) + " rui_ro_% " + DoubleToString(100 * rm / AccountInfoDouble(ACCOUNT_EQUITY), 2));
   GVSet("entry", fill); GVSet("risk", riskPx);
   double eq = AccountInfoDouble(ACCOUNT_EQUITY);
   Say("robPhan " + _Symbol + ": " + side + " " + DoubleToString(lot, 2) + " lot " + Px(fill) + " · SL " + Px(sl) +
       " · rủi ro " + DoubleToString(100 * rm / eq, 1) + "%" + (st == 1 ? " (lô nhỏ nhất)" : ""));
   return true;
}
// true khi trên mã này không còn lệnh của robot
bool CloseGroup(string why)
{
   double entry = GVGet("entry", 0), risk = GVGet("risk", 0), profit = 0, px = 0; int d = 0; bool any = false;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong tk = PositionGetTicket(i);
      if(tk == 0 || PositionGetString(POSITION_SYMBOL) != _Symbol || PositionGetInteger(POSITION_MAGIC) != InpMagic) continue;
      profit += PositionGetDouble(POSITION_PROFIT) + PositionGetDouble(POSITION_SWAP);
      px = PositionGetDouble(POSITION_PRICE_CURRENT); d = PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY ? 1 : -1;
      if(!trade.PositionClose(tk) || !TradeDone()) Say("robPhan " + _Symbol + ": lỗi đóng lệnh " + IntegerToString(trade.ResultRetcode()) + " " + trade.ResultRetcodeDescription() + " (thử lại mỗi phút)");
      any = true;
   }
   if(!any) { gPendClose = false; return true; }
   double v0, s0, c0;
   bool flat = GroupInfo(_Symbol, v0, s0, c0) == 0;
   gPendClose = !flat; gPendWhy = why;
   if(!flat) { Journal("LOI_DONG", why); return false; }
   double r = risk > 0 ? (px - entry) * d / risk : 0;
   Say("robPhan " + _Symbol + ": đóng " + (r >= 0 ? "+" : "") + DoubleToString(r, 2) + "R (" + DoubleToString(profit, 2) + ") · " + why);
   return true;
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
         if(ok && TradeDone()) cut -= c;
      }
      double v2, s2, c2; GroupInfo(_Symbol, v2, s2, c2);
      Say("robPhan " + _Symbol + ": chia lại vốn, giảm còn " + DoubleToString(v2, 2) + " lot (rủi ro " + DoubleToString(100 * c2 / AccountInfoDouble(ACCOUNT_EQUITY), 1) + "%)", false);
   }
   else
   {
      // tăng: thêm lệnh cùng chiều, cùng SL; rủi ro phần thêm tính từ giá hiện tại tới SL
      double px = d == 1 ? SymbolInfoDouble(_Symbol, SYMBOL_ASK) : SymbolInfoDouble(_Symbol, SYMBOL_BID);
      if((px - sl) * d <= 0) return;
      double per = PerLot(_Symbol, MathAbs(px - sl));
      if(per <= 0) return;
      // cùng điều kiện như lệnh mở: spread, trần tổng rủi ro, lô tối đa, ký quỹ
      double eq = AccountInfoDouble(ACCOUNT_EQUITY);
      double room = MathMin(target, eq * FreePct() / 100) - cur;
      if(room <= 0) return;
      MqlRates rr[]; double a14 = 0;
      // ATR khung lướt ước từ ATR M15 (lướt) hoặc ATR ngày (nến ngày)
      ENUM_TIMEFRAMES tf = gIntra ? PERIOD_M15 : PERIOD_D1;
      if(CopyRates(_Symbol, tf, 1, 60, rr) == 60) { double at[]; CalcAtr(rr, 60, 14, at); a14 = at[59] * (gIntra ? MathSqrt(gLowMin / 15.0) : 1.0); }
      double spread = SymbolInfoDouble(_Symbol, SYMBOL_ASK) - SymbolInfoDouble(_Symbol, SYMBOL_BID);
      if(InpMaxSpreadAtr > 0 && a14 > 0 && spread > InpMaxSpreadAtr * a14) return;
      double add = RoundLot(room / per);
      add = MathMin(add, RoundLot(SymbolInfoDouble(_Symbol, SYMBOL_VOLUME_MAX) - vol));
      if(add < vmin || !MarginOk(d, add, px)) return;
      string cmt = "robPhan " + ROBPHAN_VER + " +";
      bool ok = d == 1 ? trade.Buy(add, _Symbol, 0, sl, 0, cmt) : trade.Sell(add, _Symbol, 0, sl, 0, cmt);
      if(ok && TradeDone()) { Say("robPhan " + _Symbol + ": chia lại vốn, thêm " + DoubleToString(add, 2) + " lot cùng SL " + Px(sl), false); Journal("THEM", DoubleToString(add, 2) + " lot gia " + Px(trade.ResultPrice()) + " SL " + Px(sl)); }
   }
}

//+------------------------------------------------------------------+
//| Nến khung giao dịch vừa đóng                                      |
//+------------------------------------------------------------------+
// Hướng Supertrend(10,3) của nến tham chiếu ĐÃ ĐÓNG trước nến tham chiếu chứa giờ mở nến giao dịch (như TradingView [1])
int RefDirAt(const MqlRates &m[], int nm, datetime decOpenUtc)
{
   MqlRates rb[]; int nr = 0;
   if(gRefMin >= 1440)
   {
      ArraySetAsSeries(rb, false);
      nr = CopyRates(_Symbol, PERIOD_D1, 1, 300, rb);   // nến ngày của sàn đã đóng
      if(nr < 30) return 0;
      int d[]; double l[]; CalcSupertrend(rb, nr, 3.0, 10, d, l);
      return d[nr - 1];
   }
   nr = BuildBars(m, nm, gRefMin, rb);
   if(nr < 30) return 0;
   int d[]; double l[]; CalcSupertrend(rb, nr, 3.0, 10, d, l);
   long P = gRefMin * 60;
   datetime key = (datetime)((long)decOpenUtc - ((long)decOpenUtc % P));
   for(int i = nr - 1; i >= 1; i--) if(rb[i].time == key) return d[i - 1];
   for(int i = nr - 1; i >= 0; i--) if(rb[i].time < key) return d[i];
   return 0;
}
void OnDecisionBar(const MqlRates &b[], int n, const MqlRates &m[], int nm)
{
   if(n < 60) { Print("robPhan: chưa đủ nến ", MinName(gLowMin)); return; }
   int sd[]; double sline[]; CalcSupertrend(b, n, gFac, gStLen, sd, sline);
   double atr[]; CalcAtr(b, n, 14, atr);
   int k = n - 1;
   bool flipUp = sd[k] < 0 && sd[k - 1] > 0;
   bool flipDn = sd[k] > 0 && sd[k - 1] < 0;
   double vol, sl, cur;
   int pos = GroupInfo(_Symbol, vol, sl, cur);
   gPendOpen = 0;
   if((pos == 1 && flipDn) || (pos == -1 && flipUp))
   {
      // chỉ coi là hết lệnh khi đã đóng thật; chưa đóng được thì giữ trạng thái, thử lại mỗi phút
      if(CloseGroup("Supertrend " + MinName(gLowMin) + " đổi chiều")) pos = 0;
   }
   // cổ phiếu chỉ MUA: Supertrend đảo xuống chỉ là THOÁT (đã xử lý ở trên)
   if(!(flipUp || flipDn)) return;
   int dRef = gUseRef ? RefDirAt(m, nm, b[k].time) : 0;
   bool refBuy = !gUseRef || dRef == -1, refSell = !gUseRef || dRef == 1;
   if(flipUp && gSide != -1)
   {
      if(refBuy) { if(pos == 0) OpenTrade(1, atr[k], b[k].close); else if(gPendClose) { gPendOpen = 1; gPendAtr = atr[k]; gPendKey = b[k].time; } }
      else if(InpCtrNotify) Say("robPhan [ngược tham chiếu, vào tay]: MUA " + _Symbol + " " + Px(b[k].close) + " · SL " + Px(b[k].close - gSlX * atr[k]));
   }
   if(flipDn && gSide != 1)
   {
      if(refSell) { if(pos == 0) OpenTrade(-1, atr[k], b[k].close); else if(gPendClose) { gPendOpen = -1; gPendAtr = atr[k]; gPendKey = b[k].time; } }
      else if(InpCtrNotify) Say("robPhan [ngược tham chiếu, vào tay]: BÁN " + _Symbol + " " + Px(b[k].close) + " · SL " + Px(b[k].close + gSlX * atr[k]));
   }
}

//+------------------------------------------------------------------+
//| Báo động vốn, báo đang chạy (một biểu đồ gửi, dùng GlobalVariable) |
//+------------------------------------------------------------------+
void AccountWatch()
{
   double eq = AccountInfoDouble(ACCOUNT_EQUITY);
   if(eq <= 0) return;
   GAEnsure("hb"); GAEnsure("fLow"); GAEnsure("fDd");
   if(!GlobalVariableCheck(gva + "start")) GASet("start", InpStartCap > 0 ? InpStartCap : eq);
   double start = InpStartCap > 0 ? InpStartCap : GAGet("start", eq);
   double peak = MathMax(GAGet("peak", eq), eq); GASet("peak", peak);
   // vốn dưới X% vốn gốc
   bool low = InpAlertLowPct > 0 && eq < start * InpAlertLowPct / 100;
   double fl = GAGet("fLow", 0);
   if(low && fl == 0 && GlobalVariableSetOnCondition(gva + "fLow", 1, 0))
      Say("robPhan ⚠ vốn " + DoubleToString(eq, 0) + " dưới " + DoubleToString(InpAlertLowPct, 0) + "% vốn gốc " + DoubleToString(start, 0) + ". Robot vẫn chạy.");
   if(!low && fl == 1 && eq > start * (InpAlertLowPct + 5) / 100) GASet("fLow", 0);
   // tụt X% từ đỉnh
   double dd = 100 * (peak - eq) / peak;
   bool ddHit = InpAlertDdPct > 0 && dd >= InpAlertDdPct;
   double fd = GAGet("fDd", 0);
   if(ddHit && fd == 0 && GlobalVariableSetOnCondition(gva + "fDd", 1, 0))
      Say("robPhan ⚠ vốn " + DoubleToString(eq, 0) + " tụt " + DoubleToString(dd, 0) + "% từ đỉnh " + DoubleToString(peak, 0) + ". Robot vẫn chạy.");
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
            Say("robPhan ✓ " + StringFormat("%02d:00", vn.hour) + " · vốn " + DoubleToString(eq, 0) + " · " + IntegerToString(ns) + " mã có lệnh" + (ns > 0 ? " (" + l + ")" : ""));
         }
      }
   }
}

void ShowStatus()
{
   double vol, sl, cur; int pos = GroupInfo(_Symbol, vol, sl, cur);
   double eq = AccountInfoDouble(ACCOUNT_EQUITY);
   string s = "robPhan v" + ROBPHAN_VER + " (theo secPhan 2.1.0) · © @phucduckhanh\n" +
              AssetName(gAsset) + " · khung " + MinName(gLowMin) + " · Supertrend " + IntegerToString(gStLen) + "/" + DoubleToString(gFac, 1) + " (" + gParWhy + ")" +
              (gUseRef ? " · lọc tham chiếu " + MinName(gRefMin) : " · không lọc tham chiếu") +
              " · SL " + DoubleToString(gSlX, 1) + " ATR" + (gSide == 1 ? " · chỉ MUA" : gSide == -1 ? " · chỉ BÁN" : "") + "\n" +
              "Rủi ro mã này " + DoubleToString(SharePct(), 2) + "% (tổng " + DoubleToString(InpTotalRisk, 1) + "%)" + (InpTrade ? "" : " · CHỈ BÁO") + "\n" +
              "Lệnh: " + (pos == 0 ? "chưa có" : (pos == 1 ? "MUA " : "BÁN ") + DoubleToString(vol, 2) + " lot · SL " + Px(sl) + " · rủi ro " + DoubleToString(eq > 0 ? 100 * cur / eq : 0, 1) + "%") + "\n" + lastMsg;
   Comment(s);
}

//+------------------------------------------------------------------+
int OnInit()
{
   SetParams();
   // khoá trạng thái gắn số tài khoản: đổi tài khoản trên cùng MT5 không dùng chung vốn gốc/đỉnh vốn
   string acc = IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN));
   gvp = "robPhan_" + acc + "_" + _Symbol + "_" + IntegerToString(InpMagic) + "_";
   gva = "robPhan_acc_" + acc + "_" + IntegerToString(InpMagic) + "_";
   // robot gom nhiều lệnh/mã và đóng bớt từng phần: chỉ hỗ trợ tài khoản hedging (Pepperstone MT5 mặc định là hedging)
   if(InpTrade && AccountInfoInteger(ACCOUNT_MARGIN_MODE) != ACCOUNT_MARGIN_MODE_RETAIL_HEDGING)
   {
      Say("robPhan: tài khoản này không phải kiểu hedging, robot không chạy. Dùng tài khoản MT5 hedging hoặc tắt \"Cho phép đặt lệnh\".");
      return INIT_FAILED;
   }
   GAEnsure("hb"); GAEnsure("fLow"); GAEnsure("fDd");
   trade.SetExpertMagicNumber(InpMagic);
   trade.SetTypeFillingBySymbol(_Symbol);
   trade.SetDeviationInPoints(50);
   lastM15 = 0; lastDecKey = 0;
   Print("robPhan v", ROBPHAN_VER, " ", _Symbol, " ", AssetName(gAsset), " khung ", MinName(gLowMin),
         " Supertrend ", gStLen, "/", gFac, " (", gParWhy, ")", gUseRef ? " lọc tham chiếu " + MinName(gRefMin) : " không lọc tham chiếu",
         " SL ", gSlX, " ATR, giờ máy chủ ", gTzNy ? "GMT+2/+3 (giờ hè Mỹ)" : "GMT" + (gTzFixed >= 0 ? "+" : "") + DoubleToString(gTzFixed / 3600.0, 2));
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
// Nhật ký mọi giao dịch khớp của robot trên mã này (cả lệnh chạm SL do sàn đóng): giá, khối lượng, phí, swap, lời/lỗ
void OnTradeTransaction(const MqlTradeTransaction &tr, const MqlTradeRequest &rq, const MqlTradeResult &rs)
{
   if(tr.type != TRADE_TRANSACTION_DEAL_ADD || tr.symbol != _Symbol) return;
   if(!HistoryDealSelect(tr.deal) || HistoryDealGetInteger(tr.deal, DEAL_MAGIC) != InpMagic) return;
   long en = HistoryDealGetInteger(tr.deal, DEAL_ENTRY), rsn = HistoryDealGetInteger(tr.deal, DEAL_REASON);
   string why = rsn == DEAL_REASON_SL ? "SL" : rsn == DEAL_REASON_TP ? "TP" : rsn == DEAL_REASON_EXPERT ? "robot" : rsn == DEAL_REASON_SO ? "stop-out" : "tay";
   Journal(en == DEAL_ENTRY_IN ? "KHOP_VAO" : "KHOP_RA",
           (HistoryDealGetInteger(tr.deal, DEAL_TYPE) == DEAL_TYPE_BUY ? "mua" : "ban") + " lot " + DoubleToString(HistoryDealGetDouble(tr.deal, DEAL_VOLUME), 2) +
           " gia " + Px(HistoryDealGetDouble(tr.deal, DEAL_PRICE)) + " phi " + DoubleToString(HistoryDealGetDouble(tr.deal, DEAL_COMMISSION) + HistoryDealGetDouble(tr.deal, DEAL_FEE), 2) +
           " swap " + DoubleToString(HistoryDealGetDouble(tr.deal, DEAL_SWAP), 2) + " loi_lo " + DoubleToString(HistoryDealGetDouble(tr.deal, DEAL_PROFIT), 2) + " ly_do " + why);
}
void OnTimer()
{
   Check();
   static datetime lastMin = 0;
   datetime tm = TimeCurrent() - TimeCurrent() % 60;
   if(tm != lastMin)
   {
      lastMin = tm;
      if(gPendClose && CloseGroup(gPendWhy + " (đóng lại)") && gPendOpen != 0)
      {
         // đóng xong vẫn trong nến lướt của tín hiệu thì vào chiều mới
         if(TimeGMT() - (long)gPendKey < 2 * gLowMin * 60) OpenTrade(gPendOpen, gPendAtr);
         gPendOpen = 0;
      }
      Rebalance(); AccountWatch();
   }
   ShowStatus();
}
//+------------------------------------------------------------------+

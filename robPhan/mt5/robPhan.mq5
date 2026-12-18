// © 2026 @phucduckhanh. Bảo lưu mọi quyền.
// Research prototype. Compile and validate in MetaEditor before use.
#property copyright "© 2026 @phucduckhanh"
#property version "1.00"
#property strict
#include <Trade/Trade.mqh>

input bool EnableDemoOrders = false;
input string BrokerSymbols = "XAUUSD,XAGUSD,BTCUSD,ETHUSD,SOLUSD,EURUSD,GBPUSD,USDJPY,US500,USTEC,AAPL,NVDA";
input bool ConfirmBrokerSymbols = false;
input int ServerUtcOffsetMinutes = 0;
input bool ConfirmServerUtcOffset = false;
input double CapitalLimit = 0.0; // 0 uses current account equity
input double RiskPercent = 1.0;
input double MaxOpenRiskPercent = 4.0;
input double MaxMarginPercent = 20.0;
input double MaxDrawdownPercent = 30.0;
input int AtrLength = 10;
input double AtrFactor = 3.0;
input ulong Magic = 1801202601;
input int DeviationPoints = 20;

CTrade trade;
string symbols[];
datetime processed[];
datetime lastM15[];
double peak = 0;
string peakKey;

// Build complete UTC-aligned 45-minute bars from closed server-time M15.
int Build45(const MqlRates &src[], MqlRates &out[])
{
   ArrayResize(out, 0);
   int count = ArraySize(src), n = 0, parts = 0;
   long bucket = -1, offset = (long)ServerUtcOffsetMinutes * 60;
   MqlRates current;
   ZeroMemory(current);
   for(int i=0; i<count; i++)
   {
      long utc = (long)src[i].time - offset;
      if(utc < 0) continue;
      long start = (utc / 2700) * 2700;
      if(start != bucket)
      {
         if(parts == 3)
         {
            ArrayResize(out, n+1);
            out[n++] = current;
         }
         bucket = start;
         parts = 0;
         if(utc != start) continue;
         current = src[i];
         current.time = (datetime)(start + offset);
         parts = 1;
      }
      else
      {
         if(parts == 0 || parts >= 3 || utc != start + parts*900) { parts = 0; continue; }
         current.high = MathMax(current.high, src[i].high);
         current.low = MathMin(current.low, src[i].low);
         current.close = src[i].close;
         current.tick_volume += src[i].tick_volume;
         current.real_volume += src[i].real_volume;
         parts++;
      }
   }
   if(parts == 3)
   {
      ArrayResize(out, n+1);
      out[n++] = current;
   }
   return n;
}

// Wilder ATR and Supertrend. Returns direction of the last two closed bars.
bool Directions(const MqlRates &bars[], int &prev, int &last, double &line)
{
   int n = ArraySize(bars);
   if(n < AtrLength + 50) return false;
   double atr=0, upper=0, lower=0, prevClose=0;
   int dir=-1;
   prev=0; last=0;
   for(int i=0; i<n; i++)
   {
      double tr = bars[i].high - bars[i].low;
      if(i>0) tr = MathMax(tr, MathMax(MathAbs(bars[i].high-prevClose), MathAbs(bars[i].low-prevClose)));
      if(i<AtrLength) atr += tr;
      else atr = (atr*(AtrLength-1)+tr)/AtrLength;
      if(i < AtrLength-1) { prevClose=bars[i].close; continue; }
      if(i == AtrLength-1) atr /= AtrLength;
      double mid=(bars[i].high+bars[i].low)/2.0;
      double bu=mid+AtrFactor*atr, bl=mid-AtrFactor*atr;
      int old=dir;
      if(i == AtrLength-1) { upper=bu; lower=bl; }
      else
      {
         upper = (bu<upper || prevClose>upper) ? bu : upper;
         lower = (bl>lower || prevClose<lower) ? bl : lower;
         if(dir == -1 && bars[i].close>upper) dir=1;
         else if(dir == 1 && bars[i].close<lower) dir=-1;
      }
      prev=old; last=dir; line=dir==1 ? lower : upper;
      prevClose=bars[i].close;
   }
   return prev != 0 && last != 0 && MathIsValidNumber(line);
}

double Drawdown()
{
   double equity = AccountInfoDouble(ACCOUNT_EQUITY);
   if(equity > peak)
   {
      peak = equity;
      GlobalVariableSet(peakKey, peak);
   }
   return peak>0 ? MathMax(0.0, (peak-equity)/peak*100.0) : 100.0;
}

// Include all account positions. Unknown stop risk blocks new orders.
double OpenRisk()
{
   double total=0;
   for(int i=PositionsTotal()-1; i>=0; i--)
   {
      ulong ticket=PositionGetTicket(i);
      if(ticket==0) return DBL_MAX;
      string s=PositionGetString(POSITION_SYMBOL);
      double sl=PositionGetDouble(POSITION_SL), vol=PositionGetDouble(POSITION_VOLUME);
      ENUM_POSITION_TYPE pt=(ENUM_POSITION_TYPE)PositionGetInteger(POSITION_TYPE);
      MqlTick tick;
      if(sl<=0 || !SymbolInfoTick(s,tick)) return DBL_MAX;
      bool buy=pt==POSITION_TYPE_BUY;
      double px=buy ? tick.bid : tick.ask, pnl=0;
      if(!OrderCalcProfit(buy ? ORDER_TYPE_BUY : ORDER_TYPE_SELL,s,vol,px,sl,pnl)) return DBL_MAX;
      total += MathMax(0.0,-pnl);
   }
   return total;
}

double SizeFor(string s, ENUM_ORDER_TYPE side, double price, double sl, double budget)
{
   double minVol=SymbolInfoDouble(s,SYMBOL_VOLUME_MIN);
   double maxVol=SymbolInfoDouble(s,SYMBOL_VOLUME_MAX);
   double step=SymbolInfoDouble(s,SYMBOL_VOLUME_STEP);
   double pnl=0;
   if(minVol<=0 || maxVol<minVol || step<=0 || budget<=0 ||
      !OrderCalcProfit(side,s,minVol,price,sl,pnl) || pnl>=0) return 0;
   double raw=budget/(-pnl)*minVol;
   double vol=MathFloor(MathMin(raw,maxVol)/step+1e-9)*step;
   if(vol<minVol-1e-9) return 0;
   double check=0;
   if(!OrderCalcProfit(side,s,vol,price,sl,check) || -check>budget+0.01) return 0;
   return NormalizeDouble(vol,8);
}

// Tighten the broker stop only on a completed 45-minute bar.
void Trail(string s, int dir, double line)
{
   MqlTick tick;
   if(!SymbolInfoTick(s,tick)) return;
   double size=SymbolInfoDouble(s,SYMBOL_TRADE_TICK_SIZE);
   double minimum=SymbolInfoInteger(s,SYMBOL_TRADE_STOPS_LEVEL)*SymbolInfoDouble(s,SYMBOL_POINT);
   double freeze=SymbolInfoInteger(s,SYMBOL_TRADE_FREEZE_LEVEL)*SymbolInfoDouble(s,SYMBOL_POINT);
   if(size<=0) return;
   for(int i=PositionsTotal()-1;i>=0;i--)
   {
      ulong ticket=PositionGetTicket(i);
      if(ticket==0 || PositionGetString(POSITION_SYMBOL)!=s ||
         (ulong)PositionGetInteger(POSITION_MAGIC)!=Magic) continue;
      bool buy=PositionGetInteger(POSITION_TYPE)==POSITION_TYPE_BUY;
      if(buy!=(dir==1)) continue;
      double old=PositionGetDouble(POSITION_SL), tp=PositionGetDouble(POSITION_TP);
      double sl=(buy ? MathFloor(line/size) : MathCeil(line/size))*size;
      double distance=MathMax(minimum,freeze);
      bool improves=buy ? (sl<tick.bid-distance && (old==0 || sl>old+size/2))
                        : (sl>tick.ask+distance && (old==0 || sl<old-size/2));
      if(improves && (!trade.PositionModify(ticket,sl,tp) || trade.ResultRetcode()!=TRADE_RETCODE_DONE))
         Print("Trailing stop failed ",s," ",trade.ResultRetcodeDescription());
   }
}

void Process(string s, int slot)
{
   datetime currentM15=iTime(s,PERIOD_M15,0);
   if(currentM15==0 || currentM15==lastM15[slot]) return;
   MqlRates src[], bars[];
   ArraySetAsSeries(src,false);
   int copied=CopyRates(s,PERIOD_M15,1,1800,src);
   if(copied<300) return;
   int n=Build45(src,bars);
   if(n<AtrLength+50) return;
   lastM15[slot]=currentM15;
   datetime end=bars[n-1].time+2700;
   if(end==processed[slot]) return;
   // Never trade an old signal after startup, a weekend or a data gap.
   bool first=processed[slot]==0;
   processed[slot]=end;
   if(first || TimeCurrent()<end || TimeCurrent()-end>=900) return;
   int prev=0, dir=0;
   double line=0;
   if(!Directions(bars,prev,dir,line)) return;
   if(prev!=dir) Print("robPhan signal ",s," ",dir," close=",TimeToString(end)," ST=",line);
   if(!EnableDemoOrders || !ConfirmBrokerSymbols || !ConfirmServerUtcOffset ||
      AccountInfoInteger(ACCOUNT_TRADE_MODE)!=ACCOUNT_TRADE_MODE_DEMO) return;
   if(!TerminalInfoInteger(TERMINAL_TRADE_ALLOWED) || !MQLInfoInteger(MQL_TRADE_ALLOWED)) return;
   Trail(s,dir,line);
   if(prev==dir) return;
   // Avoid modifying another strategy's position, including netting accounts.
   for(int i=PositionsTotal()-1; i>=0; i--)
   {
      ulong ticket=PositionGetTicket(i);
      if(ticket==0 || PositionGetString(POSITION_SYMBOL)!=s) continue;
      if((ulong)PositionGetInteger(POSITION_MAGIC)!=Magic) return;
      bool isBuy=PositionGetInteger(POSITION_TYPE)==POSITION_TYPE_BUY;
      if(isBuy==(dir==1)) return;
      trade.SetTypeFillingBySymbol(s);
      if(!trade.PositionClose(ticket) || trade.ResultRetcode()!=TRADE_RETCODE_DONE)
      { Print("Close failed ",s," ",trade.ResultRetcodeDescription()); return; }
   }
   double dd=Drawdown();
   if(dd>=MaxDrawdownPercent) return;
   double equity=AccountInfoDouble(ACCOUNT_EQUITY);
   double risk=RiskPercent * (dd>=MaxDrawdownPercent*0.833333 ? 0.5 : 1.0);
   double capital=CapitalLimit>0 ? MathMin(equity,CapitalLimit) : equity;
   double budget=MathMin(capital*risk/100, capital*MaxOpenRiskPercent/100-OpenRisk());
   if(budget<=0) return;
   MqlTick tick;
   if(!SymbolInfoTick(s,tick) || tick.time>TimeCurrent() || TimeCurrent()-tick.time>60) return;
   bool buy=dir==1;
   double price=buy ? tick.ask : tick.bid;
   double tickSize=SymbolInfoDouble(s,SYMBOL_TRADE_TICK_SIZE);
   if(tickSize<=0) return;
   double sl=(buy ? MathFloor(line/tickSize) : MathCeil(line/tickSize))*tickSize;
   double minStop=SymbolInfoInteger(s,SYMBOL_TRADE_STOPS_LEVEL)*SymbolInfoDouble(s,SYMBOL_POINT);
   if((buy && (sl>=tick.bid-minStop || sl>=price)) ||
      (!buy && (sl<=tick.ask+minStop || sl<=price))) return;
   ENUM_ORDER_TYPE side=buy ? ORDER_TYPE_BUY : ORDER_TYPE_SELL;
   double volume=SizeFor(s,side,price,sl,budget);
   if(volume<=0) { Print("Minimum lot exceeds risk or invalid: ",s); return; }
   double margin=0;
   if(!OrderCalcMargin(side,s,volume,price,margin) ||
      AccountInfoDouble(ACCOUNT_MARGIN)+margin>equity*MaxMarginPercent/100) return;
   trade.SetTypeFillingBySymbol(s);
   bool sent=buy ? trade.Buy(volume,s,0,sl,0,"robPhan demo") : trade.Sell(volume,s,0,sl,0,"robPhan demo");
   Print("Order ",s," accepted=",sent," retcode=",trade.ResultRetcode()," ",trade.ResultRetcodeDescription());
}

int OnInit()
{
   if(CapitalLimit<0 || AtrLength<2 || AtrLength>100 || AtrFactor<=0 || RiskPercent<=0 || RiskPercent>2 ||
      MaxOpenRiskPercent<=0 || MaxOpenRiskPercent>4 || MaxMarginPercent<=0 ||
      MaxMarginPercent>100 || MaxDrawdownPercent<=0 || MaxDrawdownPercent>30 ||
      ServerUtcOffsetMinutes%15!=0 || MathAbs(ServerUtcOffsetMinutes)>840) return INIT_PARAMETERS_INCORRECT;
   int n=StringSplit(BrokerSymbols,',',symbols);
   if(n<=0) return INIT_PARAMETERS_INCORRECT;
   ArrayResize(processed,n);
   ArrayResize(lastM15,n);
   ArrayInitialize(processed,0);
   ArrayInitialize(lastM15,0);
   for(int i=0;i<n;i++)
   {
      StringTrimLeft(symbols[i]); StringTrimRight(symbols[i]);
      if(symbols[i]=="") return INIT_PARAMETERS_INCORRECT;
      if(!SymbolSelect(symbols[i],true)) Print("Unavailable symbol: ",symbols[i]);
      for(int j=0;j<i;j++) if(symbols[i]==symbols[j]) return INIT_PARAMETERS_INCORRECT;
   }
   peakKey="robPhan."+IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN))+"."+IntegerToString((long)Magic);
   peak=AccountInfoDouble(ACCOUNT_EQUITY);
   if(GlobalVariableCheck(peakKey)) peak=MathMax(peak,GlobalVariableGet(peakKey));
   GlobalVariableSet(peakKey,peak);
   trade.SetExpertMagicNumber(Magic);
   trade.SetDeviationInPoints(DeviationPoints);
   if(!EventSetTimer(10)) return INIT_FAILED;
   return INIT_SUCCEEDED;
}
void OnTimer()
{
   Drawdown();
   for(int i=0;i<ArraySize(symbols);i++)
      if(SymbolSelect(symbols[i],true)) Process(symbols[i],i);
}
void OnDeinit(const int reason) { EventKillTimer(); }

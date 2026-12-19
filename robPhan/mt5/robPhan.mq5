// © 2026 @phucduckhanh. Bảo lưu mọi quyền.
// robPhan 1.0.3: M15 with M1 confirmation. Demo-only.
#property copyright "© 2026 @phucduckhanh"
#property version "1.03"
#define ROBPHAN_VERSION "1.0.3"
#property strict
#include <Trade/Trade.mqh>

input bool EnableDemoOrders = false;
input bool UseM1Confirm = true; // Wait one closed M1 bar after a fresh M15 flip.
// Exact broker names in the same order as the 12 canonical instruments.
input string BrokerSymbols = "XAUUSD,XAGUSD,BTCUSD,ETHUSD,SOLUSD,EURUSD,GBPUSD,USDJPY,US500,USTEC,AAPL,NVDA";
// Empty enables all 12. Otherwise names also define simultaneous-signal priority.
input string EnabledCanonicalSymbols = "";
// Optional independently validated broker profiles, e.g. "XAUUSD=14/2;ETHUSDT=14/2".
// Keys are canonical names, not broker names. Empty uses base ATR inputs.
input string SignalProfiles = "";
input bool ConfirmBrokerSymbols = false;
input int MaxAccountLeverage = 100; // 1:100 ceiling; symbol margin is calculated by MT5.
input double CapitalLimit = 0.0; // 0 uses current account equity
input double RiskPercent = 0.5;
input double MaxOpenRiskPercent = 1.0;
input int MaxRobotPositions = 2; // Demo pilot, at most one position per configured symbol.
input double MaxGroupRiskPercent = 0.5; // Shared exposure within each configured group.
input int MaxPositionsPerGroup = 1;
input double RiskCostPerLot = 0.0; // Estimated round-trip costs in account currency per lot.
input double MaxMarginPercent = 20.0;
input double MaxDrawdownPercent = 30.0;
input int AtrLength = 10;
input double AtrFactor = 3.0;
input bool TrailBrokerStop = false; // Optional intrabar protection changes close-only parity.
input ulong Magic = 1801202601;
input int DeviationPoints = 20;

CTrade trade;
string symbols[];
string canonical[12]={"XAUUSD","XAGUSD","BTCUSDT","ETHUSDT","SOLUSDT","EURUSD",
                      "GBPUSD","USDJPY","SPX500USD","NAS100USD","AAPL","NVDA"};
int profileN[12];
double profileF[12];
int riskGroup[12]={0,0,1,1,1,2,2,2,3,3,3,3}; // Metals, crypto, FX USD, US equities.
bool enabled[12];
int scanOrder[12], scanCount;
datetime processed[];
datetime lastM15[];
datetime pendingTime[];
int pendingDir[];
double pendingLine[];
double peak = 0;
string peakKey;

bool PositiveDecimal(string value)
{
   int dots=0, digits=0;
   for(int i=0;i<StringLen(value);i++)
   {
      ushort c=StringGetCharacter(value,i);
      if(c=='.') { if(++dots>1) return false; }
      else if(c>='0' && c<='9') digits++;
      else return false;
   }
   return digits>0;
}

// Wilder ATR and Supertrend. Returns direction of the last two closed bars.
bool Directions(const MqlRates &bars[], int length, double factor, int &prev, int &last, double &line)
{
   int n = ArraySize(bars);
   if(n < length + 50) return false;
   double atr=0, upper=0, lower=0, prevClose=0;
   int dir=-1;
   prev=0; last=0;
   for(int i=0; i<n; i++)
   {
      double tr = bars[i].high - bars[i].low;
      if(i>0) tr = MathMax(tr, MathMax(MathAbs(bars[i].high-prevClose), MathAbs(bars[i].low-prevClose)));
      if(i<length) atr += tr;
      else atr = (atr*(length-1)+tr)/length;
      if(i < length-1) { prevClose=bars[i].close; continue; }
      if(i == length-1) atr /= length;
      double mid=(bars[i].high+bars[i].low)/2.0;
      double bu=mid+factor*atr, bl=mid-factor*atr;
      int old=dir;
      if(i == length-1) { upper=bu; lower=bl; }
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
double OpenRisk(int group=-1)
{
   double total=0;
   for(int i=PositionsTotal()-1; i>=0; i--)
   {
      ulong ticket=PositionGetTicket(i);
      if(ticket==0) return DBL_MAX;
      string s=PositionGetString(POSITION_SYMBOL);
      if(group>=0)
      {
         int slot=-1;
         for(int j=0;j<ArraySize(symbols);j++) if(symbols[j]==s) slot=j;
         if(slot<0 || riskGroup[slot]!=group) continue;
      }
      double sl=PositionGetDouble(POSITION_SL), vol=PositionGetDouble(POSITION_VOLUME);
      ENUM_POSITION_TYPE pt=(ENUM_POSITION_TYPE)PositionGetInteger(POSITION_TYPE);
      MqlTick tick;
      if(sl<=0 || !SymbolInfoTick(s,tick)) return DBL_MAX;
      bool buy=pt==POSITION_TYPE_BUY;
      double px=buy ? tick.bid : tick.ask, pnl=0;
      if(!OrderCalcProfit(buy ? ORDER_TYPE_BUY : ORDER_TYPE_SELL,s,vol,px,sl,pnl)) return DBL_MAX;
      total += MathMax(0.0,-pnl) + vol*RiskCostPerLot;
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
   double lossPerMin=-pnl+minVol*RiskCostPerLot;
   if(lossPerMin<=0) return 0;
   double raw=budget/lossPerMin*minVol;
   double vol=MathFloor(MathMin(raw,maxVol)/step+1e-9)*step;
   if(vol<minVol-1e-9) return 0;
   double check=0;
   if(!OrderCalcProfit(side,s,vol,price,sl,check) ||
      -check+vol*RiskCostPerLot>budget+0.01) return 0;
   return NormalizeDouble(vol,8);
}

int RobotPositionCount()
{
   int count=0;
   for(int i=PositionsTotal()-1;i>=0;i--)
   {
      if(PositionGetTicket(i)==0) return 2147483647;
      if((ulong)PositionGetInteger(POSITION_MAGIC)==Magic) count++;
   }
   return count;
}

int GroupPositionCount(int group)
{
   int count=0;
   for(int i=PositionsTotal()-1;i>=0;i--)
   {
      if(PositionGetTicket(i)==0) return 2147483647;
      string s=PositionGetString(POSITION_SYMBOL);
      for(int j=0;j<ArraySize(symbols);j++)
         if(symbols[j]==s && riskGroup[j]==group) { count++; break; }
   }
   return count;
}

// Reduce volume to the broker's step when the margin budget is tighter.
double FitMargin(string s, ENUM_ORDER_TYPE side, double volume, double price, double sl, double budget, double marginBudget)
{
   double margin=0;
   if(volume<=0 || marginBudget<=0 || !OrderCalcMargin(side,s,volume,price,margin) || margin<=0) return 0;
   if(margin>marginBudget)
   {
      double step=SymbolInfoDouble(s,SYMBOL_VOLUME_STEP);
      double minimum=SymbolInfoDouble(s,SYMBOL_VOLUME_MIN);
      if(step<=0 || minimum<=0) return 0;
      volume=NormalizeDouble(MathFloor(volume*marginBudget/margin/step)*step,8);
      if(volume<minimum || !OrderCalcMargin(side,s,volume,price,margin) || margin>marginBudget) return 0;
   }
   double loss=0;
   if(!OrderCalcProfit(side,s,volume,price,sl,loss) || loss>=0 ||
      -loss+volume*RiskCostPerLot>budget+0.01) return 0;
   return volume;
}

// Tighten the broker stop only on a completed M15 bar.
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

// Recheck permissions and positions at the actual entry time.
void OpenPosition(string s, int slot, int dir, double line)
{
   if(!EnableDemoOrders || !ConfirmBrokerSymbols ||
      AccountInfoInteger(ACCOUNT_TRADE_MODE)!=ACCOUNT_TRADE_MODE_DEMO ||
      !TerminalInfoInteger(TERMINAL_TRADE_ALLOWED) || !MQLInfoInteger(MQL_TRADE_ALLOWED)) return;
   for(int i=PositionsTotal()-1;i>=0;i--)
   {
      if(PositionGetTicket(i)==0) return;
      if(PositionGetString(POSITION_SYMBOL)==s) return;
   }
   long leverage=AccountInfoInteger(ACCOUNT_LEVERAGE);
   if(leverage<1 || leverage>MaxAccountLeverage) return;
   double dd=Drawdown();
   if(dd>=MaxDrawdownPercent) return;
   double equity=AccountInfoDouble(ACCOUNT_EQUITY);
   double risk=RiskPercent * (dd>=MaxDrawdownPercent*0.833333 ? 0.5 : 1.0);
   double capital=CapitalLimit>0 ? MathMin(equity,CapitalLimit) : equity;
   double budget=MathMin(capital*risk/100, capital*MaxOpenRiskPercent/100-OpenRisk());
   budget=MathMin(budget,capital*MaxGroupRiskPercent/100-OpenRisk(riskGroup[slot]));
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
   if(RobotPositionCount()>=MaxRobotPositions) return;
   if(GroupPositionCount(riskGroup[slot])>=MaxPositionsPerGroup) return;
   double marginBudget=MathMin(AccountInfoDouble(ACCOUNT_MARGIN_FREE),
      equity*MaxMarginPercent/100-AccountInfoDouble(ACCOUNT_MARGIN));
   volume=FitMargin(s,side,volume,price,sl,budget,marginBudget);
   if(volume<=0) { Print("Margin or risk budget too small: ",s); return; }
   trade.SetTypeFillingBySymbol(s);
   bool sent=buy ? trade.Buy(volume,s,0,sl,0,"robPhan demo") : trade.Sell(volume,s,0,sl,0,"robPhan demo");
   Print("Order ",s," accepted=",sent," retcode=",trade.ResultRetcode()," ",trade.ResultRetcodeDescription());
}

// A single completed M1 candle must agree with the M15 direction.
void CheckPending(string s, int slot)
{
   datetime signal=pendingTime[slot];
   if(signal==0) return;
   datetime now=TimeCurrent();
   if(iTime(s,PERIOD_M15,0)!=signal || now>=signal+120)
   {
      pendingTime[slot]=0;
      return;
   }
   if(now<signal+60) return;
   datetime closed=iTime(s,PERIOD_M1,1);
   if(closed!=signal) return; // Wait for the first post-signal M1 bar to close.
   pendingTime[slot]=0;
   MqlRates micro[];
   ArraySetAsSeries(micro,false);
   int n=CopyRates(s,PERIOD_M1,1,600,micro);
   int prev=0, dir=0;
   double line=0;
   if(n<profileN[slot]+50 || !Directions(micro,profileN[slot],profileF[slot],prev,dir,line)) return;
   if(dir==pendingDir[slot]) OpenPosition(s,slot,dir,pendingLine[slot]);
   else Print("M1 confirmation skipped ",s);
}

void Process(string s, int slot)
{
   CheckPending(s,slot);
   datetime currentM15=iTime(s,PERIOD_M15,0);
   if(currentM15==0 || currentM15==lastM15[slot]) return;
   MqlRates bars[];
   ArraySetAsSeries(bars,false);
   int n=CopyRates(s,PERIOD_M15,1,600,bars);
   if(n<profileN[slot]+50) return;
   lastM15[slot]=currentM15;
   datetime end=bars[n-1].time+PeriodSeconds(PERIOD_M15);
   if(end==processed[slot]) return;
   // Never trade an old signal after startup, a weekend or a data gap.
   bool first=processed[slot]==0;
   processed[slot]=end;
   if(first || TimeCurrent()<end || TimeCurrent()-end>=900) return;
   int prev=0, dir=0;
   double line=0;
   if(!Directions(bars,profileN[slot],profileF[slot],prev,dir,line)) return;
   if(prev!=dir) Print("robPhan signal ",s," ",dir," close=",TimeToString(end)," ST=",line);
   if(!EnableDemoOrders || !ConfirmBrokerSymbols ||
      AccountInfoInteger(ACCOUNT_TRADE_MODE)!=ACCOUNT_TRADE_MODE_DEMO) return;
   if(!TerminalInfoInteger(TERMINAL_TRADE_ALLOWED) || !MQLInfoInteger(MQL_TRADE_ALLOWED)) return;
   // forPhan exits on a confirmed Supertrend change. Broker SL remains an
   // intrabar emergency stop, which can close earlier than the Pine event.
   if(TrailBrokerStop) Trail(s,dir,line);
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
   // Only open on a fresh confirmed flip, never re-enter after a stop.
   if(prev==dir) return;
   if(UseM1Confirm)
   {
      pendingTime[slot]=end;
      pendingDir[slot]=dir;
      pendingLine[slot]=line;
      return;
   }
   OpenPosition(s,slot,dir,line);
}

// Visible on the dedicated chart even when the filename is changed.
void ShowStatus()
{
   bool demo=AccountInfoInteger(ACCOUNT_TRADE_MODE)==ACCOUNT_TRADE_MODE_DEMO;
   bool allowed=demo && EnableDemoOrders && ConfirmBrokerSymbols &&
      TerminalInfoInteger(TERMINAL_TRADE_ALLOWED) && MQLInfoInteger(MQL_TRADE_ALLOWED);
   string mode=UseM1Confirm ? "M15 + M1" : "M15";
   Comment("robPhan v",ROBPHAN_VERSION," | ",mode,"\n",
      allowed ? "Demo: cho phep gui lenh" : "Khoa gui lenh",
      " | Ma theo doi: ",IntegerToString(scanCount));
}

int OnInit()
{
   if(MaxRobotPositions<1 || MaxRobotPositions>12 || MaxPositionsPerGroup<1 || MaxPositionsPerGroup>12 ||
      RiskCostPerLot<0 || MaxAccountLeverage<1 || CapitalLimit<0 || AtrLength<2 || AtrLength>100 || AtrFactor<=0 || RiskPercent<=0 || RiskPercent>2 ||
      MaxOpenRiskPercent<=0 || MaxOpenRiskPercent>4 || MaxGroupRiskPercent<=0 ||
      MaxGroupRiskPercent>2 || MaxMarginPercent<=0 ||
      MaxMarginPercent>100 || MaxDrawdownPercent<=0 || MaxDrawdownPercent>30) return INIT_PARAMETERS_INCORRECT;
   int n=StringSplit(BrokerSymbols,',',symbols);
   if(n!=12) return INIT_PARAMETERS_INCORRECT;
   scanCount=0;
   for(int i=0;i<12;i++)
   {
      profileN[i]=AtrLength; profileF[i]=AtrFactor;
      enabled[i]=StringLen(EnabledCanonicalSymbols)==0;
      if(enabled[i]) scanOrder[scanCount++]=i;
   }
   if(StringLen(EnabledCanonicalSymbols)>0)
   {
      string selected[];
      int count=StringSplit(EnabledCanonicalSymbols,',',selected);
      for(int j=0;j<count;j++)
      {
         StringTrimLeft(selected[j]); StringTrimRight(selected[j]);
         int slot=-1;
         for(int i=0;i<12;i++) if(canonical[i]==selected[j]) slot=i;
         if(slot<0 || enabled[slot]) return INIT_PARAMETERS_INCORRECT;
         enabled[slot]=true;
         scanOrder[scanCount++]=slot;
      }
   }
   if(StringLen(SignalProfiles)>0)
   {
      string items[];
      int count=StringSplit(SignalProfiles,';',items);
      bool seen[12]; ArrayInitialize(seen,false);
      for(int j=0;j<count;j++)
      {
         string pair[], values[];
         if(StringSplit(items[j],'=',pair)!=2 || StringSplit(pair[1],'/',values)!=2)
            return INIT_PARAMETERS_INCORRECT;
         StringTrimLeft(pair[0]); StringTrimRight(pair[0]);
         int slot=-1;
         for(int i=0;i<12;i++) if(canonical[i]==pair[0]) slot=i;
         if(slot<0 || seen[slot]) return INIT_PARAMETERS_INCORRECT;
         if(!PositiveDecimal(values[0]) || !PositiveDecimal(values[1]))
            return INIT_PARAMETERS_INCORRECT;
         int length=(int)StringToInteger(values[0]);
         double factor=StringToDouble(values[1]);
         if(length<2 || length>100 || factor<0.5 || factor>20 ||
            !MathIsValidNumber(factor) || IntegerToString(length)!=values[0])
            return INIT_PARAMETERS_INCORRECT;
         profileN[slot]=length; profileF[slot]=factor; seen[slot]=true;
      }
   }
   ArrayResize(processed,n);
   ArrayResize(lastM15,n);
   ArrayResize(pendingTime,n);
   ArrayResize(pendingDir,n);
   ArrayResize(pendingLine,n);
   ArrayInitialize(pendingTime,0);
   ArrayInitialize(pendingDir,0);
   ArrayInitialize(pendingLine,0);
   ArrayInitialize(processed,0);
   ArrayInitialize(lastM15,0);
   for(int i=0;i<n;i++)
   {
      StringTrimLeft(symbols[i]); StringTrimRight(symbols[i]);
      if(symbols[i]=="") return INIT_PARAMETERS_INCORRECT;
      if(enabled[i] && !SymbolSelect(symbols[i],true)) Print("Unavailable symbol: ",symbols[i]);
      for(int j=0;j<i;j++) if(symbols[i]==symbols[j]) return INIT_PARAMETERS_INCORRECT;
   }
   long leverage=AccountInfoInteger(ACCOUNT_LEVERAGE);
   Print("robPhan account leverage 1:",leverage," ceiling 1:",MaxAccountLeverage);
   if(leverage<1 || leverage>MaxAccountLeverage)
      Print("New entries blocked until account leverage is within configured ceiling");
   peakKey="robPhan."+IntegerToString(AccountInfoInteger(ACCOUNT_LOGIN))+"."+IntegerToString((long)Magic);
   peak=AccountInfoDouble(ACCOUNT_EQUITY);
   if(GlobalVariableCheck(peakKey)) peak=MathMax(peak,GlobalVariableGet(peakKey));
   GlobalVariableSet(peakKey,peak);
   trade.SetExpertMagicNumber(Magic);
   trade.SetDeviationInPoints(DeviationPoints);
   if(!EventSetTimer(10)) return INIT_FAILED;
   ShowStatus();
   return INIT_SUCCEEDED;
}
void OnTimer()
{
   ShowStatus();
   Drawdown();
   for(int j=0;j<scanCount;j++)
   {
      int i=scanOrder[j];
      if(SymbolSelect(symbols[i],true)) Process(symbols[i],i);
   }
}
void OnDeinit(const int reason) { EventKillTimer(); Comment(""); }

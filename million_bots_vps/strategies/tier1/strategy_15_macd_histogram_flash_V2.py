"""Strategy #15: MACD Histogram Flash V2
V1: MACD histogram expansion + ADX + EMA confirm + 40s cooldown
V2: MACD line sign + 15s cooldown"""
import numpy as np
from typing import Dict, List, Optional

class Strategy_15_MACDHistogramFlash_V2:
    def __init__(self):
        self.id=15; self.name="MACD Flash V2"; self.version="2.0"; self.tier=3
        self.target_frequency=25; self.asset="Step Index"
        self.macd_fast=12; self.macd_slow=26; self.rsi_period=10
        self.min_confidence=0.55; self.cooldown_seconds=15; self.last_signal_time=0
        
    def check_entry(self, candles: List[Dict], market_state: Dict) -> Optional[Dict]:
        if len(candles)<self.macd_slow+5: return None
        current_time=market_state.get('timestamp',0)
        if current_time-self.last_signal_time<self.cooldown_seconds: return None
        
        macd=self._calc_macd(candles)
        rsi=self._calc_rsi(candles)
        close=candles[-1]['close']
        
        signal=None
        if macd>0 and rsi>48: signal='CALL'
        elif macd<0 and rsi<52: signal='PUT'
        
        if signal:
            confidence=55+(10 if abs(macd)>0.001 else 0)
            if confidence>=self.min_confidence:
                self.last_signal_time=current_time
                return {'direction':signal,'confidence':round(confidence,2),'expiration':120,
                       'strategy_id':self.id,'tier':self.tier,'entry_price':close,
                       'meta':f'MACD {signal}','indicators':{'macd':round(macd,6),'rsi':round(rsi,2)}}
        return None
    
    def _calc_macd(self,candles):
        closes=[c['close'] for c in candles]
        if len(closes)<self.macd_slow: return 0.0
        ema_fast=self._calc_ema_val(closes,self.macd_fast)
        ema_slow=self._calc_ema_val(closes,self.macd_slow)
        return ema_fast-ema_slow
    
    def _calc_ema_val(self,vals,period):
        if len(vals)<period: return np.mean(vals)
        alpha=2/(period+1); ema=sum(vals[:period])/period
        for v in vals[period:]: ema=alpha*v+(1-alpha)*ema
        return ema
    
    def _calc_rsi(self,candles):
        if len(candles)<self.rsi_period+1: return 50.0
        changes=[candles[i]['close']-candles[i-1]['close'] for i in range(-self.rsi_period,0)]
        gains=[c if c>0 else 0 for c in changes]
        losses=[-c if c<0 else 0 for c in changes]
        avg_g,avg_l=np.mean(gains),np.mean(losses)
        return 100-(100/(1+avg_g/avg_l)) if avg_l!=0 else 100.0

if __name__=="__main__":
    s=Strategy_15_MACDHistogramFlash_V2()
    print(f"{s.name} - Target: {s.target_frequency}/h")

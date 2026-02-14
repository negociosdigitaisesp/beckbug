"""Strategy #14: Keltner Scalp Pro V2
V1: KC breakout + Candle strength + Streak limit + 30s cooldown
V2: KC proximity + 15s cooldown"""
import numpy as np
from typing import Dict, List, Optional

class Strategy_14_KeltnerScalpPro_V2:
    def __init__(self):
        self.id=14; self.name="Keltner Scalp V2"; self.version="2.0"; self.tier=3
        self.target_frequency=25; self.asset="V25"
        self.ema_period=20; self.atr_period=14; self.kc_mult=1.5
        self.min_confidence=0.55; self.cooldown_seconds=15; self.last_signal_time=0
        
    def check_entry(self, candles: List[Dict], market_state: Dict) -> Optional[Dict]:
        if len(candles)<self.ema_period+10: return None
        current_time=market_state.get('timestamp',0)
        if current_time-self.last_signal_time<self.cooldown_seconds: return None
        
        ema=self._calc_ema(candles); atr=self._calc_atr(candles)
        upper=ema+(self.kc_mult*atr); lower=ema-(self.kc_mult*atr)
        close=candles[-1]['close']
        
        signal=None
        if close>upper: signal='CALL'
        elif close<lower: signal='PUT'
        
        if signal:
            confidence=55+(10 if abs(close-ema)/ema>0.008 else 0)
            if confidence>=self.min_confidence:
                self.last_signal_time=current_time
                return {'direction':signal,'confidence':round(confidence,2),'expiration':60,
                       'strategy_id':self.id,'tier':self.tier,'entry_price':close,
                       'meta':f'KC {signal}','indicators':{'upper':round(upper,5),'lower':round(lower,5)}}
        return None
    
    def _calc_ema(self,candles):
        closes=[c['close'] for c in candles]
        if len(closes)<self.ema_period: return np.mean(closes)
        alpha=2/(self.ema_period+1); ema=sum(closes[:self.ema_period])/self.ema_period
        for p in closes[self.ema_period:]: ema=alpha*p+(1-alpha)*ema
        return ema
    
    def _calc_atr(self,candles):
        if len(candles)<self.atr_period+1: return 0.0
        tr_vals=[]
        for i in range(-self.atr_period,0):
            h,l,pc=candles[i]['high'],candles[i]['low'],candles[i-1]['close']
            tr_vals.append(max(h-l,abs(h-pc),abs(l-pc)))
        return np.mean(tr_vals)

if __name__=="__main__":
    s=Strategy_14_KeltnerScalpPro_V2()
    print(f"{s.name} - Target: {s.target_frequency}/h")

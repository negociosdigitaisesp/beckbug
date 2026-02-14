"""Strategy #12: Stoch Fast Cross V2
V1: Stoch cross + RSI confirm + ADX + 40s cooldown
V2: Stoch <30/>70 + 15s cooldown"""
import numpy as np
from typing import Dict, List, Optional, Tuple

class Strategy_12_StochFastCross_V2:
    def __init__(self):
        self.id=12; self.name="Stoch Fast V2"; self.version="2.0"; self.tier=3
        self.target_frequency=25; self.asset="Crash1000"
        self.stoch_period=8
        self.min_confidence=0.55; self.cooldown_seconds=15; self.last_signal_time=0
        
    def check_entry(self, candles: List[Dict], market_state: Dict) -> Optional[Dict]:
        if len(candles)<self.stoch_period+5: return None
        current_time=market_state.get('timestamp',0)
        if current_time-self.last_signal_time<self.cooldown_seconds: return None
        
        stoch_k,_=self._calc_stoch(candles)
        close=candles[-1]['close']
        
        signal=None
        if stoch_k<30: signal='CALL'
        elif stoch_k>70: signal='PUT'
        
        if signal:
            confidence=55+(10 if (signal=='CALL' and stoch_k<20) or (signal=='PUT' and stoch_k>80) else 0)
            if confidence>=self.min_confidence:
                self.last_signal_time=current_time
                return {'direction':signal,'confidence':round(confidence,2),'expiration':60,
                       'strategy_id':self.id,'tier':self.tier,'entry_price':close,
                       'meta':f'Stoch {signal}','indicators':{'stoch_k':round(stoch_k,2)}}
        return None
    
    def _calc_stoch(self,candles) -> Tuple[float,float]:
        if len(candles)<self.stoch_period: return 50.0,50.0
        recent=candles[-self.stoch_period:]
        close=candles[-1]['close']
        low,high=min(c['low'] for c in recent),max(c['high'] for c in recent)
        k=100*(close-low)/(high-low) if high!=low else 50.0
        return k,k

if __name__=="__main__":
    s=Strategy_12_StochFastCross_V2()
    print(f"{s.name} - Target: {s.target_frequency}/h")

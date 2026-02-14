"""Strategy #11: Bollinger Squeeze Scalp V2
V1: BB squeeze + Breakout + Volume + ATR expansion + 50s cooldown
V2: Simple BB breakout + 15s cooldown"""
import numpy as np
from typing import Dict, List, Optional

class Strategy_11_BollingerSqueezeScalp_V2:
    def __init__(self):
        self.id=11; self.name="BB Squeeze V2"; self.version="2.0"; self.tier=3
        self.target_frequency=25; self.asset="V75"
        self.bb_period=20; self.bb_std=2.0
        self.min_confidence=0.55; self.cooldown_seconds=15; self.last_signal_time=0
        
    def check_entry(self, candles: List[Dict], market_state: Dict) -> Optional[Dict]:
        if len(candles)<self.bb_period+5: return None
        current_time=market_state.get('timestamp',0)
        if current_time-self.last_signal_time<self.cooldown_seconds: return None
        
        closes=[c['close'] for c in candles[-self.bb_period:]]
        ma=np.mean(closes); std=np.std(closes)
        upper=ma+(std*self.bb_std); lower=ma-(std*self.bb_std)
        close=candles[-1]['close']
        
        signal=None
        if close>upper: signal='CALL'
        elif close<lower: signal='PUT'
        
        if signal:
            confidence=55+(8 if abs(close-ma)/ma>0.005 else 0)
            if confidence>=self.min_confidence:
                self.last_signal_time=current_time
                return {'direction':signal,'confidence':round(confidence,2),'expiration':60,
                       'strategy_id':self.id,'tier':self.tier,'entry_price':close,
                       'meta':f'BB {signal}','indicators':{'upper':round(upper,5),'lower':round(lower,5)}}
        return None

if __name__=="__main__":
    s=Strategy_11_BollingerSqueezeScalp_V2()
    print(f"{s.name} - Target: {s.target_frequency}/h")

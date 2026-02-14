"""Strategy #13: RSI-ADX Rapid Fire V2
V1: RSI extreme + ADX>25 + EMA confirm + 35s cooldown
V2: RSI <40/>60 + 15s cooldown"""
import numpy as np
from typing import Dict, List, Optional

class Strategy_13_RSIADXRapidFire_V2:
    def __init__(self):
        self.id=13; self.name="RSI Rapid V2"; self.version="2.0"; self.tier=3
        self.target_frequency=28; self.asset="Boom1000"
        self.rsi_period=8
        self.min_confidence=0.55; self.cooldown_seconds=15; self.last_signal_time=0
        
    def check_entry(self, candles: List[Dict], market_state: Dict) -> Optional[Dict]:
        if len(candles)<self.rsi_period+5: return None
        current_time=market_state.get('timestamp',0)
        if current_time-self.last_signal_time<self.cooldown_seconds: return None
        
        rsi=self._calc_rsi(candles)
        close=candles[-1]['close']
        
        signal=None
        if rsi<40: signal='CALL'
        elif rsi>60: signal='PUT'
        
        if signal:
            confidence=55+(12 if (signal=='CALL' and rsi<30) or (signal=='PUT' and rsi>70) else 0)
            if confidence>=self.min_confidence:
                self.last_signal_time=current_time
                return {'direction':signal,'confidence':round(confidence,2),'expiration':60,
                       'strategy_id':self.id,'tier':self.tier,'entry_price':close,
                       'meta':f'RSI {signal}','indicators':{'rsi':round(rsi,2)}}
        return None
    
    def _calc_rsi(self,candles):
        if len(candles)<self.rsi_period+1: return 50.0
        changes=[candles[i]['close']-candles[i-1]['close'] for i in range(-self.rsi_period,0)]
        gains=[c if c>0 else 0 for c in changes]
        losses=[-c if c<0 else 0 for c in changes]
        avg_g,avg_l=np.mean(gains),np.mean(losses)
        return 100-(100/(1+avg_g/avg_l)) if avg_l!=0 else 100.0

if __name__=="__main__":
    s=Strategy_13_RSIADXRapidFire_V2()
    print(f"{s.name} - Target: {s.target_frequency}/h")

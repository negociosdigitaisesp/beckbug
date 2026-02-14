"""Strategy #10: EMA Micro Trend V2 - RECALIBRATED
V1: EMA cross + ADX>20 + RSI 50-75/25-50 + Close>EMA + Green candle + Body>20% + 60s cooldown
V2: Simplified EMA cross + RSI>45/<55 + 15s cooldown"""
import numpy as np
from typing import Dict, List, Optional

class Strategy_10_EMAMicroTrend_V2:
    def __init__(self):
        self.id=10; self.name="EMA Micro Trend V2"; self.version="2.0"; self.tier=3
        self.target_frequency=25; self.asset="V50"
        self.ema_fast=9; self.ema_slow=21; self.rsi_period=7
        self.min_confidence=0.55; self.cooldown_seconds=15; self.last_signal_time=0
        
    def check_entry(self, candles: List[Dict], market_state: Dict) -> Optional[Dict]:
        if len(candles)<self.ema_slow+10: return None
        current_time=market_state.get('timestamp',0)
        if current_time-self.last_signal_time<self.cooldown_seconds: return None
        
        ema9=self._calc_ema(candles,self.ema_fast)
        ema21=self._calc_ema(candles,self.ema_slow)
        rsi=self._calc_rsi(candles,self.rsi_period)
        close=candles[-1]['close']
        
        signal=None
        if ema9>ema21 and rsi>45: signal='CALL'
        elif ema9<ema21 and rsi<55: signal='PUT'
        
        if signal:
            confidence=55+(10 if abs(ema9-ema21)/ema21>0.003 else 0)
            if confidence>=self.min_confidence:
                self.last_signal_time=current_time
                return {'direction':signal,'confidence':round(confidence,2),'expiration':120,
                       'strategy_id':self.id,'tier':self.tier,'entry_price':close,
                       'meta':f'EMA {signal}','indicators':{'ema9':round(ema9,5),'rsi':round(rsi,2)}}
        return None
    
    def _calc_ema(self,candles,period):
        if len(candles)<period: return candles[-1]['close']
        closes=[c['close'] for c in candles]
        alpha=2/(period+1); ema=sum(closes[:period])/period
        for p in closes[period:]: ema=alpha*p+(1-alpha)*ema
        return ema
    
    def _calc_rsi(self,candles,period):
        if len(candles)<period+1: return 50.0
        changes=[candles[i]['close']-candles[i-1]['close'] for i in range(-period,0)]
        gains=[c if c>0 else 0 for c in changes]
        losses=[-c if c<0 else 0 for c in changes]
        avg_g,avg_l=np.mean(gains),np.mean(losses)
        return 100-(100/(1+avg_g/avg_l)) if avg_l!=0 else 100.0

if __name__=="__main__":
    s=Strategy_10_EMAMicroTrend_V2()
    print(f"{s.name} - Target: {s.target_frequency}/h")

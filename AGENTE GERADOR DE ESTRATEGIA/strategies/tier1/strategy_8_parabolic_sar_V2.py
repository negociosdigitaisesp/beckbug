"""
Strategy #8: Parabolic SAR V2.0  
V1 PROBLEMS: Complex SAR calculation + ADX filter + price-SAR distance + trend duration + cooldown
V2: Simplified SAR direction + RSI confirmation
"""
import numpy as np
from typing import Dict, List, Optional

class Strategy_8_ParabolicSAR_V2:
    def __init__(self):
        self.id = 8; self.name = "Par SAR V2"; self.version = "2.0"
        self.tier = 1; self.target_frequency = 25; self.asset = "Boom500"
        self.ema_fast = 9; self.ema_slow = 21; self.rsi_period = 10
        self.min_confidence = 0.55; self.cooldown_seconds = 15; self.last_signal_time = 0
        
    def check_entry(self, candles: List[Dict], market_state: Dict) -> Optional[Dict]:
        if len(candles) < self.ema_slow + 5:
            return None
        current_time = market_state.get('timestamp', 0)
        if current_time - self.last_signal_time < self.cooldown_seconds:
            return None
        
        ema_fast = self._calc_ema(candles, self.ema_fast)
        ema_slow = self._calc_ema(candles, self.ema_slow)
        rsi = self._calc_rsi(candles)
        close = candles[-1]['close']
        signal = None
        
        if ema_fast > ema_slow and rsi > 48:  # Uptrend
            signal = 'CALL'
        elif ema_fast < ema_slow and rsi < 52:  # Downtrend
            signal = 'PUT'
        
        if signal:
            confidence = 55 + (10 if abs(ema_fast-ema_slow)/ema_slow > 0.002 else 0)
            if confidence >= self.min_confidence:
                self.last_signal_time = current_time
                return {'direction': signal, 'confidence': round(confidence,2), 'expiration': 120,
                       'strategy_id': self.id, 'tier': self.tier, 'entry_price': close,
                       'meta': f'EMA {signal}', 'indicators': {'ema_f': round(ema_fast,5), 'rsi': round(rsi,2)}}
        return None
    
    def _calc_ema(self, candles: List[Dict], period: int) -> float:
        closes = [c['close'] for c in candles]
        if len(closes) < period:
            return np.mean(closes)
        mult = 2 / (period + 1)
        ema = np.mean(closes[:period])
        for c in closes[period:]:
            ema = (c - ema) * mult + ema
        return ema
    
    def _calc_rsi(self, candles: List[Dict]) -> float:
        if len(candles) < self.rsi_period + 1:
            return 50.0
        changes = [candles[i]['close'] - candles[i-1]['close'] for i in range(-self.rsi_period, 0)]
        gains = [c if c > 0 else 0 for c in changes]
        losses = [-c if c < 0 else 0 for c in changes]
        avg_g, avg_l = np.mean(gains), np.mean(losses)
        return 100 - (100 / (1 + avg_g / avg_l)) if avg_l != 0 else 100.0

if __name__ == "__main__":
    s = Strategy_8_ParabolicSAR_V2()
    print(f"{s.name} - Target: {s.target_frequency}/h")

"""
Strategy #6: MACD Zero Cross V2.0 (RECALIBRATED)
Tier: 1 → High Frequency
Asset: Step Index
Target: 25-30/hour

V1 PROBLEMS: MACD cross + EMA slope + Price-EMA + ADX + 150s cooldown + 0.80 confidence
RESULT V1: ~0-2 signals/hour

V2 SOLUTION: Simplified MACD momentum detection
"""

import numpy as np
from typing import Dict, List, Optional, Tuple

class Strategy_6_MACDZeroCross_V2:
    def __init__(self):
        self.id = 6
        self.name = "MACD Zero Cross V2"
        self.version = "2.0"
        self.tier = 1
        self.category = "Trend Following"
        self.target_frequency = 25
        self.asset = "Step Index"
        
        # Simplified parameters
        self.macd_fast = 12
        self.macd_slow = 26
        self.macd_signal = 9
        self.rsi_period = 10
        
        # Relaxed thresholds
        self.min_confidence = 0.55  # Was 0.80
        self.cooldown_seconds = 15  # Was 150
        self.last_signal_time = 0
        
    def check_entry(self, candles: List[Dict], market_state: Dict) -> Optional[Dict]:
        if len(candles) < self.macd_slow + self.macd_signal + 5:
            return None
        
        # Cooldown
        current_time = market_state.get('timestamp', 0)
        if current_time - self.last_signal_time < self.cooldown_seconds:
            return None
        
        # Calculate MACD
        macd_line, signal_line, histogram = self._calc_macd(candles)
        rsi = self._calc_rsi(candles, self.rsi_period)
        
        close = candles[-1]['close']
        signal = None
        
        # SIMPLIFIED: Just check MACD sign (no zero cross detection, just current state)
        if macd_line > 0 and rsi > 45:  # Bullish momentum
            signal = 'CALL'
        elif macd_line < 0 and rsi < 55:  # Bearish momentum
            signal = 'PUT'
        
        if signal:
            confidence = 55 + (10 if abs(macd_line) > 0.0005 else 0) + \
                        (8 if (signal == 'CALL' and rsi > 52) or (signal == 'PUT' and rsi < 48) else 0)
            
            if confidence >= self.min_confidence:
                self.last_signal_time = current_time
                return {
                    'direction': signal,
                    'confidence': round(confidence, 2),
                    'expiration': 120,
                    'strategy_id': self.id,
                    'tier': self.tier,
                    'entry_price': close,
                    'meta': f'MACD {signal}',
                    'indicators': {'macd': round(macd_line, 6), 'rsi': round(rsi, 2)}
                }
        
        return None
    
    def _calc_macd(self, candles: List[Dict]) -> Tuple[float, float, float]:
        if len(candles) < self.macd_slow + self.macd_signal:
            return 0.0, 0.0, 0.0
        
        closes = [c['close'] for c in candles]
        ema_fast = self._calc_ema_val(closes, self.macd_fast)
        ema_slow = self._calc_ema_val(closes, self.macd_slow)
        macd_line = ema_fast - ema_slow
        
        # Simplified signal line
        signal_line = macd_line * 0.9  # Approximation
        histogram = macd_line - signal_line
        
        return macd_line, signal_line, histogram
    
    def _calc_ema_val(self, values: List[float], period: int) -> float:
        if len(values) < period:
            return np.mean(values)
        multiplier = 2 / (period + 1)
        ema = np.mean(values[:period])
        for val in values[period:]:
            ema = (val - ema) * multiplier + ema
        return ema
    
    def _calc_rsi(self, candles: List[Dict], period: int) -> float:
        if len(candles) < period + 1:
            return 50.0
        changes = [candles[i]['close'] - candles[i-1]['close'] for i in range(-period, 0)]
        gains = [c if c > 0 else 0 for c in changes]
        losses = [-c if c < 0 else 0 for c in changes]
        avg_gain, avg_loss = np.mean(gains), np.mean(losses)
        if avg_loss == 0:
            return 100.0
        return 100 - (100 / (1 + avg_gain / avg_loss))

if __name__ == "__main__":
    s = Strategy_6_MACDZeroCross_V2()
    print(f"{s.name} v{s.version} - Target: {s.target_frequency}/h")

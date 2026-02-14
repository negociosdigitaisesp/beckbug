"""
Strategy #7: Stochastic Oversold Scalp V2.0
V1 PROBLEMS: Stoch<20 + BB touch + K×D crossover + Close inside BB + ATR ranging + 100s cooldown + 0.80 confidence
V2: Simplified Stoch <35/> 65 + 15s cooldown + 0.55 confidence
"""
import numpy as np
from typing import Dict, List, Optional, Tuple

class Strategy_7_StochasticOversoldScalp_V2:
    def __init__(self):
        self.id = 7; self.name = "Stochastic Oversold Scalp V2"; self.version = "2.0"
        self.tier = 1; self.target_frequency = 25; self.asset = "V25"
        self.stoch_k_period = 14; self.stoch_oversold = 35; self.stoch_overbought = 65  # Relaxed from 20/80
        self.min_confidence = 0.55; self.cooldown_seconds = 15; self.last_signal_time = 0
        
    def check_entry(self, candles: List[Dict], market_state: Dict) -> Optional[Dict]:
        if len(candles) < self.stoch_k_period + 5:
            return None
        current_time = market_state.get('timestamp', 0)
        if current_time - self.last_signal_time < self.cooldown_seconds:
            return None
        
        stoch_k, stoch_d = self._calc_stoch(candles)
        close = candles[-1]['close']
        signal = None
        
        if stoch_k < self.stoch_oversold:
            signal = 'CALL'
        elif stoch_k > self.stoch_overbought:
            signal = 'PUT'
        
        if signal:
            confidence = 55 + (12 if (signal=='CALL' and stoch_k<25) or (signal=='PUT' and stoch_k>75) else 0)
            if confidence >= self.min_confidence:
                self.last_signal_time = current_time
                return {'direction': signal, 'confidence': round(confidence,2), 'expiration': 60,
                       'strategy_id': self.id, 'tier': self.tier, 'entry_price': close,
                       'meta': f'Stoch {signal}', 'indicators': {'stoch_k': round(stoch_k,2)}}
        return None
    
    def _calc_stoch(self, candles: List[Dict]) -> Tuple[float, float]:
        if len(candles) < self.stoch_k_period:
            return 50.0, 50.0
        recent = candles[-self.stoch_k_period:]
        close = candles[-1]['close']
        low, high = min(c['low'] for c in recent), max(c['high'] for c in recent)
        k = 100 * (close - low) / (high - low) if high != low else 50.0
        return k, k

if __name__ == "__main__":
    s = Strategy_7_StochasticOversoldScalp_V2()
    print(f"{s.name} - Target: {s.target_frequency}/h")

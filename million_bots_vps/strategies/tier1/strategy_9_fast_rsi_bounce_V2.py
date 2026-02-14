"""
Strategy #9: Fast RSI Bounce V2.0 (RECALIBRATED)
Tier: 3 (Aggressive → Ultra High Frequency)
Asset: V100
Target: 25-30 signals/hour

V1 PROBLEMS (Already Tier 3 but still over-filtered):
- RSI < 32/> 68 (occurs ~20% of time, but...)
- Stochastic crossover MANDATORY (eliminates 70%)
- EMA distance filter (eliminates 40%)
- Body ratio > 0.35 (eliminates 30%)
- Volatility filter (eliminates 20%)
- Cooldown 45s (max 80/h before filters)
- Confidence 0.65

RESULT V1: ~3-5 signals/hour (not 7 as targeted)

V2 MODIFICATIONS:
- RSI: 32/68 → 42/58 (occurs ~35% of time)
- REMOVED: Stochastic crossover
- REMOVED: EMA distance filter
- REMOVED: Body ratio requirement
- REMOVED: Volatility filter
- Cooldown: 45s → 15s
- Confidence: 0.65 → 0.55
"""

import numpy as np
from typing import Dict, List, Optional

class Strategy_9_FastRSIBounce_V2:
    def __init__(self):
        self.id = 9
        self.name = "Fast RSI Bounce V2"
        self.version = "2.0"
        self.tier = 3
        self.category = "Scalping"
        self.target_frequency = 28
        self.asset = "V100"
        
        # Simplified parameters
        self.rsi_period = 8  # Faster than V1's 10
        
        # Relaxed thresholds
        self.rsi_oversold = 42  # Was 32 (relaxed by 10)
        self.rsi_overbought = 58  # Was 68 (relaxed by 10)
        
        # Permissive settings
        self.min_confidence = 0.55  # Was 0.65
        self.cooldown_seconds = 15  # Was 45
        self.last_signal_time = 0
        
    def check_entry(self, candles: List[Dict], market_state: Dict) -> Optional[Dict]:
        """Ultra-simplified entry logic"""
        
        # Validation
        if len(candles) < self.rsi_period + 5:
            return None
        
        # Cooldown
        current_time = market_state.get('timestamp', 0)
        if current_time - self.last_signal_time < self.cooldown_seconds:
            return None
        
        # Calculate RSI only (removed all other indicators)
        rsi = self._calc_rsi(candles)
        close = candles[-1]['close']
        
        signal = None
        
        # ULTRA SIMPLE LOGIC
        if rsi < self.rsi_oversold:
            signal = 'CALL'
        elif rsi > self.rsi_overbought:
            signal = 'PUT'
        
        if signal:
            # Simple confidence calculation
            confidence = 55
            
            # Bonus for more extreme RSI
            if signal == 'CALL':
                if rsi < 35:
                    confidence += 12
                elif rsi < 38:
                    confidence += 8
            else:  # PUT
                if rsi > 65:
                    confidence += 12
                elif rsi > 62:
                    confidence += 8
            
            # Candle direction bonus (not requirement)
            if signal == 'CALL' and candles[-1]['close'] > candles[-1]['open']:
                confidence += 5
            elif signal == 'PUT' and candles[-1]['close'] < candles[-1]['open']:
                confidence += 5
            
            if confidence >= self.min_confidence:
                self.last_signal_time = current_time
                return {
                    'direction': signal,
                    'confidence': round(confidence, 2),
                    'expiration': 60,
                    'strategy_id': self.id,
                    'tier': self.tier,
                    'entry_price': close,
                    'meta': f'RSI {signal}',
                    'indicators': {
                        'rsi': round(rsi, 2)
                    }
                }
        
        return None
    
    def _calc_rsi(self, candles: List[Dict]) -> float:
        """Fast RSI calculation"""
        if len(candles) < self.rsi_period + 1:
            return 50.0
        
        changes = []
        for i in range(-self.rsi_period, 0):
            change = candles[i]['close'] - candles[i-1]['close']
            changes.append(change)
        
        gains = [c if c > 0 else 0 for c in changes]
        losses = [-c if c < 0 else 0 for c in changes]
        
        avg_gain = np.mean(gains)
        avg_loss = np.mean(losses)
        
        if avg_loss == 0:
            return 100.0
        
        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        
        return rsi


if __name__ == "__main__":
    strategy = Strategy_9_FastRSIBounce_V2()
    print(f"Strategy: {strategy.name} v{strategy.version}")
    print(f"Target Frequency: {strategy.target_frequency} signals/hour")
    print("\n🔥 ULTRA-SIMPLIFIED FOR TIER 3 🔥")
    print(f"RSI Zones: <{strategy.rsi_oversold} / >{strategy.rsi_overbought}")
    print(f"Cooldown: {strategy.cooldown_seconds}s")
    print(f"Indicators: RSI ONLY (removed Stoch, EMA, ATR)")
    print(f"Filters: NONE (pure RSI momentum)")

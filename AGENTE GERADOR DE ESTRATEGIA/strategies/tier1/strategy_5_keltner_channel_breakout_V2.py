"""
Strategy #5: Keltner Channel Breakout V2.0 (RECALIBRATED)
Tier: 1 (Conservative → Aggressive Frequency)
Category: Volatility
Asset: V75
Target Frequency: 25-30 signals/hour (OPTIMIZED)
Target Win Rate: 58-62%

RECALIBRATION NOTES:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

PROBLEMS IDENTIFIED IN V1:
1. ATR expansion filter (>1.15×) → Only volatile periods (restrictive)
2. Body size > 60% → Eliminates 40%+ of breakouts
3. RSI direction filter (>50 / <50) → Eliminates 50% of signals
4. Whipsaw protection → Complex, eliminates valid continuation
5. Cooldown 120s → Moderate but limits frequency
6. Confidence 0.80 → High threshold
7. Pure breakout (close BEYOND channel) → Misses near-breakouts

MODIFICATIONS APPLIED:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. ATR FILTER (RELAXED):
   BEFORE: ATR > 1.15× average (only expanding volatility)
   AFTER: ATR > 0.85× average (normal to high volatility)
   
2. BREAKOUT DETECTION (RELAXED):
   BEFORE: Close strictly > Upper KC or < Lower KC
   AFTER: Close within 0.3 ATR of channel (near-breakouts accepted)
   
3. FILTERS REMOVED:
   ❌ Body size requirement (60% minimum)
   ❌ RSI direction filter (>50 / <50)
   ❌ Whipsaw protection (complex, low value)
   
4. FILTERS KEPT (SIMPLIFIED):
   ✅ Keltner Channel proximity
   ✅ Basic momentum check (optional RSI bonus)
   
5. COOLDOWN: 120s → 15s (-87.5%)
6. CONFIDENCE: 0.80 → 0.55 (-31%)

EXPECTED RESULT:
- V1: 1-3 signals/hour
- V2: 25-30 signals/hour ✅
"""

import numpy as np
from typing import Dict, List, Optional

class Strategy_5_KeltnerChannelBreakout_V2:
    """
    Keltner Channel Breakout V2 - SIMPLIFIED
    
    Entry Logic:
    - CALL: Price near/above Upper KC + moderate volatility
    - PUT: Price near/below Lower KC + moderate volatility
    """
    
    def __init__(self):
        self.id = 5
        self.name = "Keltner Channel Breakout V2"
        self.version = "2.0"
        self.tier = 1
        self.category = "Volatility"
        self.target_frequency = 25
        self.ideal_regime = "Volatile"
        self.asset = "V75"
        
        # Indicator parameters (KEPT SAME - good choices)
        self.kc_ema_period = 20
        self.kc_atr_multiplier = 2.0
        self.atr_period = 14
        self.rsi_period = 10  # Reduced for faster response
        
        # Relaxed thresholds
        self.atr_min_factor = 0.85  # Was 1.15 (relaxed to accept normal volatility)
        self.breakout_tolerance = 0.3  # ATR multiplier for "near" breakout
        
        # Permissive settings
        self.min_confidence = 0.55  # Was 0.80
        self.cooldown_seconds = 15  # Was 120
        self.last_signal_time = 0
        
    def check_entry(self, candles: List[Dict], market_state: Dict) -> Optional[Dict]:
        """
        Check for Keltner breakout entry (SIMPLIFIED)
        """
        # 1. Validation
        if len(candles) < self.kc_ema_period + 10:
            return None
        
        # 2. Calculate indicators
        ema = self._calc_ema(candles, self.kc_ema_period)
        atr = self._calc_atr(candles, self.atr_period)
        
        if atr == 0:
            return None
        
        upper_kc = ema + (self.kc_atr_multiplier * atr)
        lower_kc = ema - (self.kc_atr_multiplier * atr)
        
        rsi = self._calc_rsi(candles, self.rsi_period)
        
        current_candle = candles[-1]
        close = current_candle['close']
        
        # 3. Volatility filter (RELAXED - accept normal volatility)
        # Calculate simple ATR average for last 20 periods
        if len(candles) >= 30:
            recent_atrs = []
            for i in range(20):
                subset = candles[-(30-i):-(i) if i > 0 else None]
                if len(subset) >= self.atr_period + 1:
                    atr_val = self._calc_atr(subset, self.atr_period)
                    recent_atrs.append(atr_val)
            
            if recent_atrs:
                atr_avg = np.mean(recent_atrs)
                if atr_avg > 0 and atr / atr_avg < self.atr_min_factor:
                    return None  # Too low volatility
        
        # 4. Cooldown
        current_time = market_state.get('timestamp', 0)
        if current_time - self.last_signal_time < self.cooldown_seconds:
            return None
        
        signal = None
        
        # 5. CALL logic (RELAXED - accept near-breakouts)
        distance_to_upper = close - upper_kc
        if distance_to_upper >= -self.breakout_tolerance * atr:  # Within tolerance or above
            signal = 'CALL'
        
        # 6. PUT logic (RELAXED)
        elif close <= lower_kc + self.breakout_tolerance * atr:  # Within tolerance or below
            signal = 'PUT'
        
        if signal:
            confidence = self._calc_confidence(
                signal, close, upper_kc, lower_kc, ema, atr, rsi, current_candle
            )
            
            if confidence >= self.min_confidence:
                self.last_signal_time = current_time
                return {
                    'direction': signal,
                    'confidence': round(confidence, 2),
                    'expiration': 60,
                    'strategy_id': self.id,
                    'tier': self.tier,
                    'entry_price': close,
                    'meta': f'KC {signal}',
                    'indicators': {
                        'upper_kc': round(upper_kc, 5),
                        'lower_kc': round(lower_kc, 5),
                        'ema': round(ema, 5),
                        'rsi': round(rsi, 2)
                    }
                }
        
        return None
    
    def _calc_confidence(self, direction: str, close: float, upper_kc: float,
                        lower_kc: float, ema: float, atr: float, rsi: float,
                        candle: Dict) -> float:
        """Calculate confidence (SIMPLIFIED)"""
        score = 55  # Base
        
        # Breakout strength (distance beyond channel)
        if direction == 'CALL':
            breakout_dist = close - upper_kc
            if breakout_dist > 0.2 * atr:
                score += 15  # Strong breakout
            elif breakout_dist > 0:
                score += 10  # Clean breakout
        else:
            breakout_dist = lower_kc - close
            if breakout_dist > 0.2 * atr:
                score += 15
            elif breakout_dist > 0:
                score += 10
        
        # RSI confirmation (bonus, not requirement)
        if direction == 'CALL' and rsi > 55:
            score += 10
        elif direction == 'PUT' and rsi < 45:
            score += 10
        
        # Candle strength (bonus)
        body = abs(candle['close'] - candle['open'])
        total_range = candle['high'] - candle['low']
        
        if total_range > 0:
            body_ratio = body / total_range
            if body_ratio > 0.6:
                score += 8
        
        return min(100, max(0, score))
    
    def _calc_ema(self, candles: List[Dict], period: int) -> float:
        """Standard EMA"""
        if len(candles) < period:
            closes = [c['close'] for c in candles]
            return np.mean(closes)
        
        closes = [c['close'] for c in candles]
        multiplier = 2 / (period + 1)
        
        ema = np.mean(closes[:period])
        
        for close in closes[period:]:
            ema = (close - ema) * multiplier + ema
        
        return ema
    
    def _calc_atr(self, candles: List[Dict], period: int) -> float:
        """Standard ATR"""
        if len(candles) < period + 1:
            return 0.0
        
        tr_values = []
        for i in range(-period, 0):
            high = candles[i]['high']
            low = candles[i]['low']
            prev_close = candles[i-1]['close']
            
            tr = max(high - low, abs(high - prev_close), abs(low - prev_close))
            tr_values.append(tr)
        
        return np.mean(tr_values)
    
    def _calc_rsi(self, candles: List[Dict], period: int) -> float:
        """Standard RSI"""
        if len(candles) < period + 1:
            return 50.0
        
        changes = []
        for i in range(-period, 0):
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


# Example usage
if __name__ == "__main__":
    strategy = Strategy_5_KeltnerChannelBreakout_V2()
    print(f"Strategy: {strategy.name} v{strategy.version}")
    print(f"Target Frequency: {strategy.target_frequency} signals/hour")
    print("\n🔥 RECALIBRATED FOR HIGH FREQUENCY 🔥")
    print(f"ATR Filter: >{strategy.atr_min_factor}× average")
    print(f"Breakout Tolerance: ±{strategy.breakout_tolerance} ATR")
    print(f"Cooldown: {strategy.cooldown_seconds}s")

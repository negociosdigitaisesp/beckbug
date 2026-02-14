# -*- coding: utf-8 -*-
"""QA Test for Strategy #10 - EMA Micro Trend (ASCII safe)"""
import sys
import os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, '.')
import numpy as np
import pandas as pd

print("=" * 50)
print("QA TEST REPORT: strategy_10_ema_micro_trend.py")
print("=" * 50)

# Test 1: Import
print("\n[TEST 1] SYNTAX & IMPORT")
try:
    from strategies.tier3.strategy_10_ema_micro_trend import Strategy_10_EMAMicroTrend
    print("   [PASS] Class imported successfully")
except Exception as e:
    print(f"   [FAIL] {e}")
    sys.exit(1)

# Test 2: Instantiation
print("\n[TEST 2] INSTANTIATION")
try:
    strategy = Strategy_10_EMAMicroTrend()
    print(f"   [PASS] Instance: {strategy.name} v{strategy.version}")
    print(f"   INFO  Tier: {strategy.tier} | Freq: {strategy.target_frequency}/h")
    print(f"   INFO  Cooldown: {strategy.cooldown_seconds}s | Confidence: {strategy.min_confidence}")
except Exception as e:
    print(f"   [FAIL] {e}")
    sys.exit(1)

# Test 3: Mock Data
print("\n[TEST 3] MOCK DATA (100 candles)")
try:
    np.random.seed(42)
    n = 100
    # Generate Trending Data for Strategy 10
    returns = np.random.normal(0.001, 0.01, n) # Positive drift
    closes = 1000 * np.exp(np.cumsum(returns))
    highs = closes * (1 + np.abs(np.random.normal(0, 0.005, n)))
    lows = closes * (1 - np.abs(np.random.normal(0, 0.005, n)))
    opens = np.roll(closes, 1); opens[0] = closes[0]
    
    candles = [
        {'open': float(opens[i]), 'high': float(highs[i]),
         'low': float(lows[i]), 'close': float(closes[i]),
         'timestamp': i * 60}
        for i in range(n)
    ]
    
    market_state = {'timestamp': 6000, 'regime': 'Trending'}
    result = strategy.check_entry(candles, market_state)
    
    # Also test DataFrame input
    df = pd.DataFrame(candles)
    result_df = strategy.check_entry(df, market_state)
    
    if result is None:
        print("   [INFO] Returned None (no signal)")
    elif isinstance(result, dict):
        print(f"   [PASS] Signal: {result.get('direction')} conf={result.get('confidence')}")
    else:
        print(f"   [WARN] Unexpected return type: {type(result)}")
        
    if result_df == result:
         print("   [PASS] DataFrame input matches List input")
    else:
         print("   [FAIL] DataFrame input result differs from List input")

except Exception as e:
    print(f"   [FAIL] {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 4: Edge Case
print("\n[TEST 4] EDGE CASE (< 40 candles)")
try:
    small = [{'open': 1.0, 'high': 1.1, 'low': 0.9, 'close': 1.0, 'timestamp': i*60}
             for i in range(30)]
    result = strategy.check_entry(small, market_state)
    if result is None:
        print("   [PASS] Returned None (insufficient data)")
    else:
        print("   [WARN] Should return None with insufficient data")
except Exception as e:
    print(f"   [FAIL] {e}")
    sys.exit(1)

# Test 5: Frequency
print("\n[TEST 5] FREQUENCY CHECK")
max_sph = 3600 / strategy.cooldown_seconds
print(f"   Cooldown: {strategy.cooldown_seconds}s -> max {max_sph:.0f}/h")
if max_sph >= strategy.target_frequency:
    print(f"   [PASS] Compatible with target {strategy.target_frequency}/h")
else:
    print(f"   [WARN] Cooldown too high for {strategy.target_frequency}/h")

print("\n" + "=" * 50)
print("[RESULT] TESTS COMPLETED")
print("=" * 50)

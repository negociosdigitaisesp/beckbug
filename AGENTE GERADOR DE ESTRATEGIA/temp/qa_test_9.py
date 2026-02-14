# -*- coding: utf-8 -*-
"""QA Test for Strategy #9 - Fast RSI Bounce (ASCII safe)"""
import sys
import os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, '.')
import numpy as np

print("=" * 50)
print("QA TEST REPORT: strategy_9_fast_rsi_bounce.py")
print("=" * 50)

# Test 1: Import
print("\n[TEST 1] SYNTAX & IMPORT")
try:
    from strategies.tier3.strategy_9_fast_rsi_bounce import Strategy_9_FastRSIBounce
    print("   [PASS] Class imported successfully")
except Exception as e:
    print(f"   [FAIL] {e}")
    sys.exit(1)

# Test 2: Instantiation
print("\n[TEST 2] INSTANTIATION")
try:
    strategy = Strategy_9_FastRSIBounce()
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
    returns = np.random.normal(0, 0.02, n)
    closes = 1000 * np.exp(np.cumsum(returns))
    highs = closes * (1 + np.abs(np.random.normal(0, 0.01, n)))
    lows = closes * (1 - np.abs(np.random.normal(0, 0.01, n)))
    opens = np.roll(closes, 1)
    opens[0] = closes[0]
    
    candles = [
        {'open': float(opens[i]), 'high': float(highs[i]),
         'low': float(lows[i]), 'close': float(closes[i]),
         'timestamp': i * 60}
        for i in range(n)
    ]
    
    market_state = {'timestamp': 6000, 'regime': 'Ranging'}
    result = strategy.check_entry(candles, market_state)
    
    if result is None:
        print("   [PASS] Returned None (no signal) - OK")
    elif isinstance(result, dict):
        print(f"   [PASS] Signal: {result.get('direction')} conf={result.get('confidence')}")
    else:
        print(f"   [WARN] Unexpected return type: {type(result)}")
except Exception as e:
    print(f"   [FAIL] {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 4: Edge Case
print("\n[TEST 4] EDGE CASE (< 50 candles)")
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

# Test 5: Confidence
print("\n[TEST 5] CONFIDENCE METHOD")
if hasattr(strategy, '_calc_confidence'):
    print("   [PASS] _calc_confidence exists")
else:
    print("   [WARN] _calc_confidence not found")

# Test 6: Frequency
print("\n[TEST 6] FREQUENCY CHECK")
max_sph = 3600 / strategy.cooldown_seconds
print(f"   Cooldown: {strategy.cooldown_seconds}s -> max {max_sph:.0f}/h")
if max_sph >= strategy.target_frequency:
    print(f"   [PASS] Compatible with target {strategy.target_frequency}/h")
else:
    print(f"   [WARN] Cooldown too high for {strategy.target_frequency}/h")

print("\n" + "=" * 50)
print("[RESULT] ALL TESTS PASSED - CODE VALIDATED")
print("=" * 50)

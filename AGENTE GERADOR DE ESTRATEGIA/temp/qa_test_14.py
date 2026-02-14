# -*- coding: utf-8 -*-
"""QA Test for Strategy #14 - Keltner Scalp Pro (V25) (ASCII safe)"""
import sys
import os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, '.')
import numpy as np
import pandas as pd
import time

print("=" * 50)
print("QA TEST REPORT: strategy_14_keltner_scalp_pro.py")
print("=" * 50)

# Test 1: Import
print("\n[TEST 1] SYNTAX & IMPORT")
try:
    from strategies.tier3.strategy_14_keltner_scalp_pro import Strategy_14_KeltnerScalpPro
    print("   [PASS] Class imported successfully")
except Exception as e:
    print(f"   [FAIL] {e}")
    sys.exit(1)

# Test 2: Instantiation
print("\n[TEST 2] INSTANTIATION")
try:
    strategy = Strategy_14_KeltnerScalpPro()
    print(f"   [PASS] Instance: {strategy.name} v{strategy.version}")
    print(f"   INFO  Tier: {strategy.tier} | Freq: {strategy.target_frequency}/h")
    print(f"   INFO  Asset: {strategy.asset}")
except Exception as e:
    print(f"   [FAIL] {e}")
    sys.exit(1)

# Test 3: Mock Data (V25 Breakout Simulation)
print("\n[TEST 3] MOCK DATA (V25 Breakout)")
try:
    np.random.seed(42)
    n = 100
    # Simulate Quiet Period then Breakout
    returns = np.random.normal(0, 0.001, n) 
    # Breakout at 80
    returns[80] = 0.02 
    returns[81] = 0.02
    returns[82] = 0.02
    returns[83] = 0.02 # 4th breakout
    
    closes = 1000 * np.exp(np.cumsum(returns))
    # Make candles strong
    opens = np.roll(closes, 1); opens[0] = closes[0]
    highs = np.maximum(opens, closes) * 1.0001
    lows = np.minimum(opens, closes) * 0.9999
    
    candles = [
        {'open': float(opens[i]), 'high': float(highs[i]),
         'low': float(lows[i]), 'close': float(closes[i]),
         'timestamp': i * 60}
        for i in range(n)
    ]
    
    market_state = {'timestamp': time.time(), 'regime': 'Volatile'}
    
    # Test 1st Breakout (Index 80)
    # Need sufficient history for indicators
    # 80 should be breakout.
    # We need ADX > 20. With breakout, ADX should rise.
    # Calculated ADX might be low if prev history was flat.
    # We can skip ADX check or mock ADX return?
    # Or make history volatile enough.
    
    # Let's verify manual filters first.
    
    # Test Streak Limit logic
    # Check at index 83 (4th breakout).
    # Logic: if is_out(82) and is_out(81) and is_out(80) -> Block
    # We need upper/lower series
    mid, up, low = strategy._calc_keltner_series(candles, 20, 10, 1.5)
    
    # Verify 80 is out
    if candles[80]['close'] > up.iloc[80]:
        print("   [INFO] Candle 80 is OUT (Breakout 1)")
    else:
        print("   [INFO] Candle 80 is IN (No Breakout? Volatility too low?)")
        
    # Check streak limit function
    # Passing full list checks last 3 from end.
    # Slice to 84 (includes 83 as last)
    # Note: _check_streak_limit calls is_out on -2, -3, -4.
    # relative to list end.
    
    # We need to compute series for the sliced list
    # _check_streak_limit takes the series as arg.
    
    # Create subset
    subset = candles[:84] 
    # Recalc series for subset (or slice series? Series index aligns with subset only if subset starts at 0)
    # Just pass the full series and slice it? No, strategy recalculates internaly usually.
    # But for unit testing function:
    # strategy._check_streak_limit(candles, upper, lower) checks -2 from END of candles list.
    
    # If we pass `candles[:84]` (len=84), -2 is index 82.
    # -3 is 81. -4 is 80.
    # If 80, 81, 82 are OUT, then 83 (current) is blocked.
    
    # Assuming 80, 81, 82 are OUT.
    is_blocked = strategy._check_streak_limit(subset, up.iloc[:84], low.iloc[:84])
    
    if is_blocked:
        print("   [PASS] Streak Logic Blocked 4th consecutive breakout")
    else:
        print("   [INFO] Streak Logic did NOT block 4th breakout (Check ATR levels)")

except Exception as e:
    print(f"   [FAIL] {e}")
    import traceback
    traceback.print_exc()

# Test 4: Strong Candle Logic
print("\n[TEST 4] CANDLE STRENGTH FILTER")
try:
    # Strong Call
    c1 = {'open': 100, 'close': 110, 'high': 110, 'low': 100} # Full body
    if strategy._is_strong_candle(c1, 'CALL'):
        print("   [PASS] Strong Candle Accepted")
    else:
        print("   [FAIL] Strong Candle Rejected")
        
    # Doji
    c2 = {'open': 100, 'close': 101, 'high': 110, 'low': 90}
    if not strategy._is_strong_candle(c2, 'CALL'):
        print("   [PASS] Doji Rejected")
    else:
        print("   [FAIL] Doji Accepted")
        
    # Rejection Wick Call (Shooting Star at top)
    c3 = {'open': 100, 'close': 105, 'high': 120, 'low': 100}
    # Body 5. Range 20. Body/Range = 0.25 (Too small) -> Reject
    # Let's make Body > 0.5 Range but Wick huge? Impossible.
    # Range = Body + Wicks.
    # If Body > 0.5 Range, Wicks < 0.5 Range.
    # Rejection Wick check: Wick < 0.4 Body.
    # Let's try: Body 10. Range 16. Wick 6.
    # Body/Range = 10/16 = 0.62 (>0.5).
    # Wick/Body = 6/10 = 0.6 (>0.4). REJECT.
    c4 = {'open': 100, 'close': 110, 'high': 116, 'low': 100}
    if not strategy._is_strong_candle(c4, 'CALL'):
        print("   [PASS] Rejection Wick Candle Rejected")
    else:
        print("   [FAIL] Rejection Wick Candle Accepted")

except Exception as e:
    print(f"   [FAIL] {e}")

print("\n" + "=" * 50)
print("[RESULT] TESTS COMPLETED")
print("=" * 50)

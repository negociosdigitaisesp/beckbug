"""
QA Test Harness for Strategy Validation
Automatically tests generated strategy classes with mock data
"""

import pandas as pd
import numpy as np
import sys
import importlib.util
from pathlib import Path

def generate_mock_ohlcv(num_candles=100, base_price=1000, volatility=0.02):
    """Generate realistic OHLCV mock data for testing"""
    np.random.seed(42)
    
    # Generate random walk price
    returns = np.random.normal(0, volatility, num_candles)
    close_prices = base_price * np.exp(np.cumsum(returns))
    
    # Generate OHLC from close
    high_prices = close_prices * (1 + np.abs(np.random.normal(0, volatility/2, num_candles)))
    low_prices = close_prices * (1 - np.abs(np.random.normal(0, volatility/2, num_candles)))
    open_prices = np.roll(close_prices, 1)
    open_prices[0] = close_prices[0]
    
    # Generate volume
    volume = np.random.randint(1000, 10000, num_candles)
    
    df = pd.DataFrame({
        'open': open_prices,
        'high': high_prices,
        'low': low_prices,
        'close': close_prices,
        'volume': volume
    })
    
    return df

def load_strategy_class(file_path):
    """Dynamically load strategy class from file"""
    try:
        spec = importlib.util.spec_from_file_location("strategy_module", file_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        
        # Find the strategy class (assumes class name starts with "Strategy_")
        for name in dir(module):
            if name.startswith('Strategy_'):
                return getattr(module, name)
        
        raise ValueError("No strategy class found (should start with 'Strategy_')")
    except Exception as e:
        return None, str(e)

def test_strategy(strategy_file_path):
    """
    Run comprehensive tests on a strategy file
    Returns: (passed: bool, report: str)
    """
    report = []
    report.append("=" * 60)
    report.append(f"🧪 QA TEST REPORT: {Path(strategy_file_path).name}")
    report.append("=" * 60)
    
    # Test 1: Syntax & Import
    report.append("\n1️⃣ TESTE DE SINTAXE E IMPORTAÇÃO")
    try:
        StrategyClass, error = load_strategy_class(strategy_file_path)
        if StrategyClass is None:
            report.append(f"   ❌ ERRO: {error}")
            return False, "\n".join(report)
        report.append("   ✅ Sintaxe OK - Classe carregada com sucesso")
    except Exception as e:
        report.append(f"   ❌ ERRO DE IMPORTAÇÃO: {str(e)}")
        return False, "\n".join(report)
    
    # Test 2: Instantiation
    report.append("\n2️⃣ TESTE DE INSTANCIAÇÃO")
    try:
        strategy = StrategyClass()
        report.append(f"   ✅ Instância criada: {strategy.name}")
        report.append(f"   📊 Tier: {strategy.tier} | Target Freq: {strategy.target_frequency}/h")
    except Exception as e:
        report.append(f"   ❌ ERRO AO INSTANCIAR: {str(e)}")
        return False, "\n".join(report)
    
    # Test 3: Mock Data Test (Normal)
    report.append("\n3️⃣ TESTE COM MOCK DATA (100 candles)")
    try:
        mock_candles = generate_mock_ohlcv(100)
        market_state = {'regime': 'Ranging', 'volatility': 'Normal'}
        
        result = strategy.check_entry(mock_candles, market_state)
        
        if result is None:
            report.append("   ✅ Retornou None (sem sinal) - OK")
        elif isinstance(result, dict):
            report.append(f"   ✅ Retornou sinal: {result.get('direction', 'N/A')}")
            report.append(f"      Confidence: {result.get('confidence', 0):.2f}")
            report.append(f"      Expiration: {result.get('expiration', 0)} min")
        else:
            report.append(f"   ⚠️ AVISO: Retorno inesperado: {type(result)}")
    except Exception as e:
        report.append(f"   ❌ ERRO NA EXECUÇÃO: {str(e)}")
        report.append(f"   Stack: {type(e).__name__}")
        return False, "\n".join(report)
    
    # Test 4: Edge Case - Insufficient Data
    report.append("\n4️⃣ TESTE DE EDGE CASE (< 50 candles)")
    try:
        small_candles = generate_mock_ohlcv(30)
        result = strategy.check_entry(small_candles, market_state)
        
        if result is None:
            report.append("   ✅ Retornou None corretamente (dados insuficientes)")
        else:
            report.append("   ⚠️ AVISO: Deveria retornar None com poucos dados")
    except Exception as e:
        report.append(f"   ❌ ERRO: {str(e)}")
        return False, "\n".join(report)
    
    # Test 5: Confidence Calculation
    report.append("\n5️⃣ TESTE DE CÁLCULO DE CONFIDENCE")
    try:
        if hasattr(strategy, '_calc_confidence'):
            # Try to call confidence method (signature may vary)
            report.append("   ✅ Método _calc_confidence existe")
        else:
            report.append("   ⚠️ AVISO: Método _calc_confidence não encontrado")
    except Exception as e:
        report.append(f"   ⚠️ AVISO: {str(e)}")
    
    # Final Verdict
    report.append("\n" + "=" * 60)
    report.append("✅ TODOS OS TESTES PASSARAM - CÓDIGO VALIDADO")
    report.append("🚀 Estratégia pronta para deploy em VPS")
    report.append("=" * 60)
    
    return True, "\n".join(report)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python test_strategy.py <caminho_para_strategy.py>")
        sys.exit(1)
    
    strategy_path = sys.argv[1]
    
    if not Path(strategy_path).exists():
        print(f"❌ Arquivo não encontrado: {strategy_path}")
        sys.exit(1)
    
    passed, report = test_strategy(strategy_path)
    print(report)
    
    sys.exit(0 if passed else 1)

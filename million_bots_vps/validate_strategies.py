
import importlib
import sys
import os
import inspect
import pandas as pd
import numpy as np

# Adicionar ao path
BOT_DIR = r"D:\BACKEND PYTHON - BUG DERIV\million_bots_vps"
sys.path.insert(0, BOT_DIR)

STRATEGIES_DIR = os.path.join(BOT_DIR, "strategies")

print(f"🚀 INICIANDO ANÁLISE ESTÁTICA")
print(f"📂 Diretório: {STRATEGIES_DIR}")

# 1. Descobrir estratégias
strategy_files = []
for root, dirs, files in os.walk(STRATEGIES_DIR):
    for file in files:
        if file.endswith('.py') and file != '__init__.py':
            rel_path = os.path.relpath(os.path.join(root, file), STRATEGIES_DIR)
            # Normalizar separadores para compatibilidade Windows/Linux
            rel_path_norm = rel_path.replace(os.sep, '.')
            module_name = f"strategies.{rel_path_norm[:-3]}"
            strategy_files.append((rel_path, module_name))

print(f"🔍 Encontradas {len(strategy_files)} estratégias")

# 2. Testar Importação
print(f"\n🧪 TESTE 1: IMPORTAÇÃO")
import_ok = []
import_errors = []

for rel_path, module_name in strategy_files:
    try:
        module = importlib.import_module(module_name)
        import_ok.append(rel_path)
        # print(f"✅ Import OK: {rel_path}")
    except Exception as e:
        import_errors.append((rel_path, str(e)))
        print(f"❌ Import FAILED: {rel_path} - {e}")

# 3. Testar Instanciação
print(f"\n🧪 TESTE 2: INSTANCIAÇÃO")
instantiation_ok = []
instantiation_errors = []

loaded_strategies = {}

for rel_path, module_name in strategy_files:
    if rel_path in [f for f, _ in import_errors]:
        continue
        
    try:
        module = importlib.import_module(module_name)
        classes = [obj for name, obj in inspect.getmembers(module, inspect.isclass) 
                  if name.startswith('Strategy_')]
        
        if not classes:
            # Tentar fallback: procurar qualquer classe que tenha check_entry
            classes = [obj for name, obj in inspect.getmembers(module, inspect.isclass) 
                      if hasattr(obj, 'check_entry')]
        
        if not classes:
            raise Exception("Nenhuma classe de estratégia válida encontrada")
        
        StrategyClass = classes[0]
        instance = StrategyClass()
        
        if not hasattr(instance, 'check_entry'):
            raise Exception("Método check_entry() obrigatório não encontrado")
            
        instantiation_ok.append(rel_path)
        loaded_strategies[rel_path] = instance
        # print(f"✅ Instanciação OK: {rel_path}")
        
    except Exception as e:
        instantiation_errors.append((rel_path, str(e)))
        print(f"❌ Instanciação FAILED: {rel_path} - {e}")

# 4. Testar Mock Data
print(f"\n🧪 TESTE 3: MOCK DATA (check_entry)")

# Gerar dados falsos
mock_candles = []
now = 1700000000
for i in range(100):
    mock_candles.append({
        'open': 1000 + np.random.randn(),
        'high': 1005 + np.random.randn(),
        'low': 995 + np.random.randn(),
        'close': 1000 + np.random.randn(),
        'epoch': now + i * 60,
        # Indicadores simulados (para evitar KeyError em estratégias simples)
        'RSI_14': 50 + np.random.randn() * 10,
        'BBL_20_2.0': 990,
        'BBU_20_2.0': 1010,
        'EMA_50': 1000,
        'EMA_200': 1000,
        'ADX_14': 25,
        'ATRr_14': 5,
        'regime': 'MOD_VOL_RANGING'
    })
    
# Converter para DataFrame para estratégias novas que usam DF direto
df = pd.DataFrame(mock_candles)

mock_state = {'regime': 'MOD_VOL_RANGING', 'allocation': 100}

mock_test_ok = []
mock_test_errors = []

for rel_path, strategy in loaded_strategies.items():
    try:
        # Tentar chamar com lista de dicts (padrão antigo) ou DataFrame
        # Adaptador básico
        try:
            signal = strategy.check_entry(mock_candles, mock_state)
        except Exception as e_list:
            # Algumas estratégias podem esperar DF diretamente
            try:
                # Se a estratégia tiver método generate_signal, usar ele (padrão novo)
                if hasattr(strategy, 'generate_signal'):
                    signal = strategy.generate_signal(df)
                else:
                    raise e_list
            except Exception as e_df:
                raise e_list # Reportar erro original
        
        mock_test_ok.append(rel_path)
        # print(f"✅ Mock OK: {rel_path}")
        
    except Exception as e:
        mock_test_errors.append((rel_path, str(e)))
        print(f"❌ Mock FAILED: {rel_path} - {e}")

# RELATÓRIO FINAL
total = len(strategy_files)
passed = len(mock_test_ok)
failed = total - passed

print(f"\n" + "="*60)
print(f"📊 RELATÓRIO FINAL DE VALIDAÇÃO")
print(f"="*60)
print(f"Total: {total}")
print(f"✅ Aprovadas: {passed} ({passed/total*100:.1f}%)")
print(f"❌ Reprovadas: {failed}")
print(f"="*60)

if failed > 0:
    print("\n🚨 FALHAS DETALHADAS:")
    all_errors = import_errors + instantiation_errors + mock_test_errors
    for path, err in all_errors:
        print(f"  - {path}: {err}")
    sys.exit(1)
else:
    print("\n✅ TODAS AS ESTRATÉGIAS VÁLIDAS!")
    sys.exit(0)

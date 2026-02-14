---
description: Agente de Deploy Inteligente - Move estratégias, testa, corrige erros e valida pipeline completo
---

# Deploy & Validation Agent (QA Master)

## Descrição
Este agente atua como um **Engenheiro de QA Sênior + DevOps** que:
1. Move estratégias otimizadas para produção
2. Executa testes completos (sintaxe, lógica, integração)
3. Analisa logs em tempo real
4. Detecta e CORRIGE erros automaticamente
5. Valida pipeline Supabase end-to-end
6. Gera relatório executivo completo

## Trigger
Use `/deploy-estrategias` para executar.

---

## Steps

### 🔹 FASE 1: MIGRATION (Mover Estratégias com Backup)
// turbo

```
🔄 FASE 1: MIGRAÇÃO INTELIGENTE DE ESTRATÉGIAS

Você é o **DevOps Engineer** responsável por migrar estratégias otimizadas para produção.

---

## CONTEXTO

**Origem:** `D:\AGENTE GERADOR DE ESTRATEGIA\strategies`
**Destino:** `D:\BACKEND PYTHON - BUG DERIV\million_bots_vps\strategies`

---

## PASSO 1.1: INVENTÁRIO COMPLETO

Execute e documente:

```python
import os
import shutil
from datetime import datetime

# Caminhos
SOURCE_DIR = r"D:\AGENTE GERADOR DE ESTRATEGIA\strategies"
DEST_DIR = r"D:\BACKEND PYTHON - BUG DERIV\million_bots_vps\strategies"
BACKUP_DIR = r"D:\BACKEND PYTHON - BUG DERIV\million_bots_vps\strategies_backup"

# 1. Listar estratégias na origem
source_files = [f for f in os.listdir(SOURCE_DIR) if f.endswith('.py')]
print(f"📁 ORIGEM: {len(source_files)} arquivos encontrados")
for f in source_files:
    size = os.path.getsize(os.path.join(SOURCE_DIR, f))
    print(f"  - {f} ({size} bytes)")

# 2. Listar estratégias no destino (antes de sobrescrever)
dest_files = [f for f in os.listdir(DEST_DIR) if f.endswith('.py')] if os.path.exists(DEST_DIR) else []
print(f"\n📁 DESTINO (atual): {len(dest_files)} arquivos")

# 3. Detectar conflitos (arquivos que serão sobrescritos)
conflicts = set(source_files) & set(dest_files)
print(f"\n⚠️ CONFLITOS (serão sobrescritos): {len(conflicts)}")
for f in conflicts:
    print(f"  - {f}")

# 4. Detectar novos arquivos
new_files = set(source_files) - set(dest_files)
print(f"\n✨ NOVOS ARQUIVOS: {len(new_files)}")
for f in new_files:
    print(f"  - {f}")
```

**Output Esperado:**
```
📁 ORIGEM: 45 arquivos encontrados
  - strategy_1_bollinger_mr.py (3456 bytes)
  - strategy_2_rsi_reversal.py (4120 bytes)
  ...

📁 DESTINO (atual): 4 arquivos
  - grind_master.py (2890 bytes)
  - momentum_rider.py (3100 bytes)
  ...

⚠️ CONFLITOS (serão sobrescritos): 0
✨ NOVOS ARQUIVOS: 45
```

---

## PASSO 1.2: BACKUP AUTOMÁTICO

**SEMPRE fazer backup antes de sobrescrever!**

```python
# Criar pasta de backup com timestamp
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_path = f"{BACKUP_DIR}_{timestamp}"
os.makedirs(backup_path, exist_ok=True)

# Copiar estado atual do destino para backup
if os.path.exists(DEST_DIR):
    for file in os.listdir(DEST_DIR):
        if file.endswith('.py'):
            src = os.path.join(DEST_DIR, file)
            dst = os.path.join(backup_path, file)
            shutil.copy2(src, dst)
            print(f"💾 Backup: {file}")

print(f"\n✅ Backup completo em: {backup_path}")
```

---

## PASSO 1.3: MIGRAÇÃO COM VALIDAÇÃO

```python
# Copiar estratégias otimizadas para produção
migrated = []
errors = []

for file in source_files:
    src = os.path.join(SOURCE_DIR, file)
    dst = os.path.join(DEST_DIR, file)
    
    try:
        # Validar sintaxe Python antes de copiar
        with open(src, 'r', encoding='utf-8') as f:
            code = f.read()
            compile(code, file, 'exec')  # Testa sintaxe
        
        # Copiar
        shutil.copy2(src, dst)
        migrated.append(file)
        print(f"✅ Migrado: {file}")
    
    except SyntaxError as e:
        errors.append((file, f"SyntaxError: {e}"))
        print(f"❌ ERRO DE SINTAXE: {file} - {e}")
    
    except Exception as e:
        errors.append((file, str(e)))
        print(f"❌ ERRO: {file} - {e}")

# Relatório da migração
print(f"\n📊 MIGRAÇÃO CONCLUÍDA")
print(f"  ✅ Sucesso: {len(migrated)}/{len(source_files)}")
print(f"  ❌ Erros: {len(errors)}")

if errors:
    print("\n🚨 ARQUIVOS COM ERRO:")
    for file, error in errors:
        print(f"  - {file}: {error}")
```

---

## PASSO 1.4: CRIAR __init__.py (se não existir)

```python
# Garantir que os diretórios são módulos Python
init_files = [
    os.path.join(DEST_DIR, '__init__.py'),
    os.path.join(DEST_DIR, 'tier1', '__init__.py'),
    os.path.join(DEST_DIR, 'tier2', '__init__.py'),
    os.path.join(DEST_DIR, 'tier3', '__init__.py'),
]

for init_file in init_files:
    os.makedirs(os.path.dirname(init_file), exist_ok=True)
    if not os.path.exists(init_file):
        open(init_file, 'w').close()
        print(f"✅ Criado: {init_file}")
```

**PARAR SE HOUVER ERROS DE SINTAXE!**
Se `len(errors) > 0`, não continue para Fase 2.

---

## OUTPUT ESPERADO DA FASE 1:

```
📊 MIGRAÇÃO CONCLUÍDA
  ✅ Sucesso: 45/45
  ❌ Erros: 0

💾 Backup completo em: D:\...\strategies_backup_20260214_143022
✅ Criado: D:\...\million_bots_vps\strategies\__init__.py
```
```

---

### 🔹 FASE 2: STATIC ANALYSIS (Testes de Código)
// turbo

```
🧪 FASE 2: ANÁLISE ESTÁTICA E TESTES AUTOMATIZADOS

Você é o **QA Engineer** responsável por validar TODAS as estratégias antes do deploy.

---

## PASSO 2.1: TESTE DE IMPORTAÇÃO

Testa se todas as estratégias podem ser importadas sem erro.

```python
import importlib
import sys
import os

# Adicionar ao path
sys.path.insert(0, r"D:\BACKEND PYTHON - BUG DERIV\million_bots_vps")

STRATEGIES_DIR = r"D:\BACKEND PYTHON - BUG DERIV\million_bots_vps\strategies"

# Descobrir todas as estratégias
strategy_files = []
for root, dirs, files in os.walk(STRATEGIES_DIR):
    for file in files:
        if file.endswith('.py') and file != '__init__.py':
            rel_path = os.path.relpath(os.path.join(root, file), STRATEGIES_DIR)
            module_name = f"strategies.{rel_path.replace(os.sep, '.')[:-3]}"
            strategy_files.append((file, module_name))

print(f"🔍 Testando {len(strategy_files)} estratégias...\n")

# Testar importação
import_ok = []
import_errors = []

for file, module_name in strategy_files:
    try:
        module = importlib.import_module(module_name)
        import_ok.append(file)
        print(f"✅ Import OK: {file}")
    except Exception as e:
        import_errors.append((file, str(e)))
        print(f"❌ Import FAILED: {file}")
        print(f"   Erro: {e}\n")

# Relatório
print(f"\n📊 TESTE DE IMPORTAÇÃO")
print(f"  ✅ Sucesso: {len(import_ok)}/{len(strategy_files)}")
print(f"  ❌ Falhas: {len(import_errors)}")

if import_errors:
    print("\n🚨 ESTRATÉGIAS COM ERRO DE IMPORTAÇÃO:")
    for file, error in import_errors:
        print(f"  - {file}: {error}")
```

**SE HOUVER ERROS:** Pare e corrija antes de continuar.

---

## PASSO 2.2: TESTE DE INSTANCIAÇÃO

Testa se as classes podem ser instanciadas.

```python
import inspect

instantiation_ok = []
instantiation_errors = []

for file, module_name in strategy_files:
    if file not in [f for f, _ in import_errors]:  # Só testa se importou OK
        try:
            module = importlib.import_module(module_name)
            
            # Encontrar classe de estratégia
            classes = [obj for name, obj in inspect.getmembers(module, inspect.isclass) 
                      if name.startswith('Strategy_')]
            
            if not classes:
                raise Exception("Nenhuma classe Strategy_* encontrada")
            
            # Instanciar
            StrategyClass = classes[0]
            instance = StrategyClass()
            
            # Verificar métodos obrigatórios
            if not hasattr(instance, 'check_entry'):
                raise Exception("Método check_entry() não encontrado")
            
            instantiation_ok.append(file)
            print(f"✅ Instanciação OK: {file}")
        
        except Exception as e:
            instantiation_errors.append((file, str(e)))
            print(f"❌ Instanciação FAILED: {file}")
            print(f"   Erro: {e}\n")

# Relatório
print(f"\n📊 TESTE DE INSTANCIAÇÃO")
print(f"  ✅ Sucesso: {len(instantiation_ok)}/{len(strategy_files) - len(import_errors)}")
print(f"  ❌ Falhas: {len(instantiation_errors)}")
```

---

## PASSO 2.3: TESTE COM MOCK DATA

Testa `check_entry()` com dados simulados.

```python
import pandas as pd
import numpy as np

# Gerar 100 candles fake
mock_candles = []
for i in range(100):
    mock_candles.append({
        'open': 1000 + np.random.randn(),
        'high': 1001 + np.random.randn(),
        'low': 999 + np.random.randn(),
        'close': 1000 + np.random.randn(),
        'epoch': 1700000000 + i * 60
    })

mock_state = {
    'regime': 'MOD_VOL_RANGING',
    'allocation': 100
}

mock_test_ok = []
mock_test_errors = []

for file, module_name in strategy_files:
    if file in instantiation_ok:
        try:
            module = importlib.import_module(module_name)
            classes = [obj for name, obj in inspect.getmembers(module, inspect.isclass) 
                      if name.startswith('Strategy_')]
            instance = classes[0]()
            
            # Executar check_entry
            signal = instance.check_entry(mock_candles, mock_state)
            
            # Validar resposta
            if signal is not None:
                if not isinstance(signal, dict):
                    raise Exception(f"check_entry retornou {type(signal)}, esperado dict ou None")
                
                required_keys = ['direction', 'confidence']
                for key in required_keys:
                    if key not in signal:
                        raise Exception(f"Sinal sem chave obrigatória: {key}")
            
            mock_test_ok.append(file)
            print(f"✅ Mock Test OK: {file} (signal: {signal is not None})")
        
        except Exception as e:
            mock_test_errors.append((file, str(e)))
            print(f"❌ Mock Test FAILED: {file}")
            print(f"   Erro: {e}\n")

# Relatório
print(f"\n📊 TESTE COM MOCK DATA")
print(f"  ✅ Sucesso: {len(mock_test_ok)}/{len(instantiation_ok)}")
print(f"  ❌ Falhas: {len(mock_test_errors)}")
```

---

## PASSO 2.4: RELATÓRIO DE STATIC ANALYSIS

```python
total_tests = len(strategy_files)
total_ok = len(mock_test_ok)
total_errors = len(import_errors) + len(instantiation_errors) + len(mock_test_errors)

print(f"\n" + "="*60)
print(f"📊 RELATÓRIO DE STATIC ANALYSIS")
print(f"="*60)
print(f"Total de estratégias: {total_tests}")
print(f"✅ Aprovadas: {total_ok} ({total_ok/total_tests*100:.1f}%)")
print(f"❌ Reprovadas: {total_errors} ({total_errors/total_tests*100:.1f}%)")
print(f"="*60)

if total_errors > 0:
    print(f"\n🚨 ESTRATÉGIAS COM ERRO:")
    all_errors = import_errors + instantiation_errors + mock_test_errors
    for file, error in all_errors:
        print(f"\n  ❌ {file}")
        print(f"     {error[:200]}")  # Primeiros 200 chars do erro
```

**SE HOUVER ERROS:** Corrija os arquivos problemáticos antes de continuar para Fase 3.

**DECISÃO:**
- Se `total_errors == 0`: ✅ Continuar para Fase 3
- Se `total_errors > 0`: ❌ PARAR e corrigir
```

---

### 🔹 FASE 3: INTEGRATION TEST (Executar Bot e Monitorar Logs)
// turbo

```
🚀 FASE 3: TESTE DE INTEGRAÇÃO COMPLETO

Você é o **Site Reliability Engineer (SRE)** responsável por validar o bot em produção.

---

## PASSO 3.1: PRÉ-FLIGHT CHECK

Verificar se o ambiente está pronto.

```python
import os

# Verificar .env
env_file = r"D:\BACKEND PYTHON - BUG DERIV\million_bots_vps\.env"
if not os.path.exists(env_file):
    print("❌ ERRO: Arquivo .env não encontrado!")
    print(f"   Esperado em: {env_file}")
    exit(1)

# Verificar variáveis críticas
from dotenv import load_dotenv
load_dotenv(env_file)

required_vars = [
    'DERIV_APP_ID',
    'DERIV_API_TOKEN',
    'SUPABASE_URL',
    'SUPABASE_SERVICE_ROLE_KEY'
]

missing_vars = []
for var in required_vars:
    if not os.getenv(var):
        missing_vars.append(var)

if missing_vars:
    print(f"❌ ERRO: Variáveis de ambiente faltando:")
    for var in missing_vars:
        print(f"   - {var}")
    exit(1)

print("✅ PRÉ-FLIGHT CHECK: OK")
print(f"   DERIV_APP_ID: {os.getenv('DERIV_APP_ID')}")
print(f"   SUPABASE_URL: {os.getenv('SUPABASE_URL')}")
```

---

## PASSO 3.2: EXECUTAR BOT EM MODO TESTE (5 MINUTOS)

```python
import subprocess
import time
import os
import signal

BOT_DIR = r"D:\BACKEND PYTHON - BUG DERIV\million_bots_vps"
LOG_FILE = os.path.join(BOT_DIR, "deployment_test.log")

print(f"\n🚀 INICIANDO BOT EM MODO TESTE (5 minutos)...")
print(f"📋 Logs salvos em: {LOG_FILE}\n")

# Executar master_bot.py e capturar output
os.chdir(BOT_DIR)
process = subprocess.Popen(
    ['python', 'master_bot.py'],
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
    bufsize=1
)

# Monitorar logs por 5 minutos
start_time = time.time()
duration = 300  # 5 minutos

log_lines = []

try:
    while time.time() - start_time < duration:
        line = process.stdout.readline()
        if line:
            print(line.rstrip())  # Print em tempo real
            log_lines.append(line)
        
        # Verificar se processo crashou
        if process.poll() is not None:
            print("\n❌ BOT CRASHOU!")
            break
    
    # Parar o bot após 5 minutos
    print("\n⏱️ 5 minutos completos. Parando bot...")
    process.send_signal(signal.SIGINT)
    process.wait(timeout=10)

except KeyboardInterrupt:
    print("\n⏸️ Teste interrompido manualmente")
    process.send_signal(signal.SIGINT)
    process.wait(timeout=10)

# Salvar logs
with open(LOG_FILE, 'w', encoding='utf-8') as f:
    f.writelines(log_lines)

print(f"✅ Logs salvos: {LOG_FILE}")
```

---

## PASSO 3.3: ANÁLISE AUTOMÁTICA DE LOGS

**Detectar padrões de sucesso e erro.**

```python
# Ler logs
with open(LOG_FILE, 'r', encoding='utf-8') as f:
    logs = f.read()

# Métricas de análise
metrics = {
    'strategies_loaded': 0,
    'connections_ok': 0,
    'connection_errors': 0,
    'signals_generated': 0,
    'signals_sent_supabase': 0,
    'supabase_errors': 0,
    'python_errors': 0,
    'strategy_errors': [],
}

# Patterns
import re

# 1. Estratégias carregadas
match = re.search(r'✅ Loaded (\d+) strategies', logs)
if match:
    metrics['strategies_loaded'] = int(match.group(1))

# 2. Conexões
metrics['connections_ok'] = logs.count('✅ Conectado')
metrics['connection_errors'] = logs.count('❌') + logs.count('ERROR')

# 3. Sinais gerados
metrics['signals_generated'] = logs.count('gerou sinal:')

# 4. Sinais enviados ao Supabase
metrics['signals_sent_supabase'] = logs.count('ENVIADO COM SUCESSO')
metrics['supabase_errors'] = logs.count('SUPABASE') and logs.count('ERROR')

# 5. Erros Python (Traceback)
python_errors = re.findall(r'Traceback \(most recent call last\):.*?(?=\n\n|\Z)', logs, re.DOTALL)
metrics['python_errors'] = len(python_errors)

# 6. Erros por estratégia
strategy_error_pattern = r'❌.*?(strategy_\d+_\w+)'
strategy_errors = re.findall(strategy_error_pattern, logs)
metrics['strategy_errors'] = list(set(strategy_errors))

# Relatório
print(f"\n" + "="*60)
print(f"📊 ANÁLISE AUTOMÁTICA DE LOGS")
print(f"="*60)
print(f"Estratégias carregadas: {metrics['strategies_loaded']}")
print(f"Conexões OK: {metrics['connections_ok']}")
print(f"Erros de conexão: {metrics['connection_errors']}")
print(f"Sinais gerados: {metrics['signals_generated']}")
print(f"Sinais enviados (Supabase): {metrics['signals_sent_supabase']}")
print(f"Erros Supabase: {metrics['supabase_errors']}")
print(f"Erros Python (Traceback): {metrics['python_errors']}")
print(f"Estratégias com erro: {len(metrics['strategy_errors'])}")

if metrics['strategy_errors']:
    print(f"\n🚨 ESTRATÉGIAS COM ERRO:")
    for strat in metrics['strategy_errors']:
        print(f"  - {strat}")

if python_errors:
    print(f"\n🚨 PYTHON ERRORS DETECTADOS:")
    for i, error in enumerate(python_errors[:3], 1):  # Mostrar até 3 erros
        print(f"\n  ERROR #{i}:")
        print(f"  {error[:500]}")  # Primeiros 500 chars

print(f"="*60)
```

---

## PASSO 3.4: VALIDAÇÃO DE THRESHOLDS

**O bot deve gerar PELO MENOS alguns sinais.**

```python
# Critérios de sucesso
SUCCESS_CRITERIA = {
    'strategies_loaded': 10,     # Mínimo de 10 estratégias carregadas
    'signals_generated': 3,      # Mínimo de 3 sinais em 5min
    'signals_sent_supabase': 2,  # Mínimo de 2 sinais chegaram no Supabase
    'python_errors': 0,          # ZERO erros Python
    'strategy_errors': 0,        # ZERO erros de estratégia
}

# Validar
passed = True
failures = []

for key, threshold in SUCCESS_CRITERIA.items():
    actual = metrics[key] if not isinstance(metrics[key], list) else len(metrics[key])
    
    if key in ['python_errors', 'strategy_errors']:
        # Esses devem ser <= threshold (0)
        if actual > threshold:
            passed = False
            failures.append(f"{key}: {actual} (máximo permitido: {threshold})")
    else:
        # Esses devem ser >= threshold
        if actual < threshold:
            passed = False
            failures.append(f"{key}: {actual} (mínimo exigido: {threshold})")

# Resultado
print(f"\n{'='*60}")
if passed:
    print(f"✅ TESTE DE INTEGRAÇÃO: APROVADO")
else:
    print(f"❌ TESTE DE INTEGRAÇÃO: REPROVADO")
    print(f"\n🚨 FALHAS:")
    for failure in failures:
        print(f"  - {failure}")

print(f"{'='*60}")
```

**SE REPROVADO:** Vá para Fase 4 (Correção de Erros).
**SE APROVADO:** Vá para Fase 5 (Validação Supabase).
```

---

### 🔹 FASE 4: AUTO-FIX (Correção Automática de Erros)
// turbo

```
🛠️ FASE 4: CORREÇÃO AUTOMÁTICA DE ERROS

Você é o **Senior Debugger** com poder de modificar código.

---

## PASSO 4.1: ANALISAR ERROS PYTHON

Se `metrics['python_errors'] > 0`:

```python
# Para cada erro detectado
for error in python_errors:
    print(f"\n🔍 ANALISANDO ERRO:")
    print(error)
    
    # Detectar tipo de erro
    if 'IndentationError' in error:
        print("➡️ TIPO: Indentação incorreta")
        print("💡 AÇÃO: Verificar arquivo manualmente e corrigir tabs/spaces")
    
    elif 'NameError' in error or 'AttributeError' in error:
        print("➡️ TIPO: Variável/atributo não definido")
        print("💡 AÇÃO: Verificar imports e definições de variáveis")
    
    elif 'KeyError' in error:
        print("➡️ TIPO: Chave não existe no dict/DataFrame")
        print("💡 AÇÃO: Adicionar validação antes de acessar chave")
    
    elif 'ImportError' in error or 'ModuleNotFoundError' in error:
        print("➡️ TIPO: Módulo não encontrado")
        print("💡 AÇÃO: Instalar dependência faltante")
        # Tentar extrair nome do módulo
        match = re.search(r"No module named '(\w+)'", error)
        if match:
            missing_module = match.group(1)
            print(f"   pip install {missing_module}")
    
    else:
        print("➡️ TIPO: Erro não categorizado")
        print("💡 AÇÃO: Análise manual necessária")
```

---

## PASSO 4.2: CORRIGIR ERROS COMUNS AUTOMATICAMENTE

**Exemplo: Corrigir KeyError em indicadores**

```python
# Se detectar erro de indicador faltando
if "KeyError: 'RSI_14'" in logs:
    print("\n🛠️ CORRIGINDO: KeyError de indicadores")
    
    # Buscar arquivos com o erro
    problem_files = metrics['strategy_errors']
    
    for file in problem_files:
        filepath = os.path.join(STRATEGIES_DIR, file)
        
        # Ler código
        with open(filepath, 'r', encoding='utf-8') as f:
            code = f.read()
        
        # Adicionar validação de indicadores
        if "df['RSI_14']" in code and "if 'RSI_14' not in df.columns:" not in code:
            # Inserir validação no início de check_entry
            fixed_code = code.replace(
                "def check_entry(self, candles, market_state):",
                """def check_entry(self, candles, market_state):
        # Validar indicadores necessários
        df = pd.DataFrame(candles)
        required = ['RSI_14', 'ATRr_14', 'BBL_20_2.0', 'BBU_20_2.0']
        if not all(col in df.columns for col in required):
            return None
        """
            )
            
            # Salvar
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(fixed_code)
            
            print(f"  ✅ Corrigido: {file}")
```

---

## PASSO 4.3: SE ERROS NÃO FOREM CORRIGÍVEIS AUTOMATICAMENTE

**Gerar relatório para correção manual.**

```python
if metrics['python_errors'] > 0 or len(metrics['strategy_errors']) > 0:
    print(f"\n🚨 ERROS REQUEREM CORREÇÃO MANUAL")
    print(f"\nPara cada erro acima:")
    print(f"1. Abrir arquivo no editor")
    print(f"2. Localizar linha do erro (indicada no Traceback)")
    print(f"3. Corrigir conforme sugestão")
    print(f"4. Salvar e re-executar /deploy-estrategias")
    
    # Salvar relatório
    error_report = f"{BOT_DIR}/error_report.txt"
    with open(error_report, 'w', encoding='utf-8') as f:
        f.write("RELATÓRIO DE ERROS\n")
        f.write("="*60 + "\n\n")
        for error in python_errors:
            f.write(error + "\n\n")
    
    print(f"\n📄 Relatório salvo: {error_report}")
```

**PARAR AQUI SE HOUVER ERROS CRÍTICOS.**
```

---

### 🔹 FASE 5: SUPABASE VALIDATION (Validar Pipeline End-to-End)
// turbo

```
✅ FASE 5: VALIDAÇÃO DO PIPELINE SUPABASE

Você é o **Data Engineer** responsável por validar a integridade dos dados.

---

## PASSO 5.1: CONECTAR AO SUPABASE

```python
from supabase import create_client, Client
import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv('SUPABASE_URL')
SUPABASE_KEY = os.getenv('SUPABASE_SERVICE_ROLE_KEY')

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

print("✅ Conectado ao Supabase")
```

---

## PASSO 5.2: VALIDAR TABELA `strategy_performance`

```python
# Query: Buscar todas as estratégias
response = supabase.table('strategy_performance').select('*').execute()

strategies_in_db = response.data
print(f"\n📊 STRATEGY_PERFORMANCE")
print(f"Total de registros: {len(strategies_in_db)}")

if len(strategies_in_db) == 0:
    print("❌ ERRO: Nenhuma estratégia no Supabase!")
    print("   O bot deveria ter enviado dados durante o teste de 5 minutos.")
else:
    print("\n✅ Estratégias no Supabase:")
    for strat in strategies_in_db:
        print(f"  - {strat['strategy_name']}: {strat['total_trades']} trades, {strat['win_rate']}% WR")
```

---

## PASSO 5.3: VALIDAR TABELA `strategy_scores`

```python
# Query: Buscar scores
response = supabase.table('strategy_scores').select('*').execute()

scores_in_db = response.data
print(f"\n📊 STRATEGY_SCORES")
print(f"Total de registros: {len(scores_in_db)}")

if len(scores_in_db) == 0:
    print("⚠️ WARNING: Nenhum score calculado ainda.")
    print("   Scores são atualizados a cada 60 segundos.")
else:
    print("\n✅ Scores no Supabase:")
    for score in scores_in_db:
        print(f"  - {score['strategy_name']}: {score['total_score']}pts ({score['badge']})")
```

---

## PASSO 5.4: VALIDAR TABELA `active_signals`

```python
# Query: Buscar sinais ativos (últimos 10 minutos)
from datetime import datetime, timedelta

cutoff = (datetime.now() - timedelta(minutes=10)).isoformat()
response = supabase.table('active_signals').select('*').gte('created_at', cutoff).execute()

signals_in_db = response.data
print(f"\n📊 ACTIVE_SIGNALS (últimos 10 minutos)")
print(f"Total de sinais: {len(signals_in_db)}")

if len(signals_in_db) == 0:
    print("⚠️ WARNING: Nenhum sinal ativo nos últimos 10 minutos.")
    print("   Isso pode ser normal se as condições de mercado não gerarem sinais.")
else:
    print("\n✅ Sinais recentes:")
    for signal in signals_in_db[:5]:  # Mostrar até 5
        print(f"  - {signal['asset']} {signal['direction']} via {signal['strategy']} (conf: {signal['confidence']})")
```

---

## PASSO 5.5: VALIDAÇÃO DE INTEGRIDADE

**Verificar se dados estão consistentes.**

```python
# 1. Todas as estratégias em strategy_performance devem ter score
strategy_names_perf = [s['strategy_name'] for s in strategies_in_db]
strategy_names_score = [s['strategy_name'] for s in scores_in_db]

missing_scores = set(strategy_names_perf) - set(strategy_names_score)

if missing_scores:
    print(f"\n⚠️ Estratégias sem score:")
    for name in missing_scores:
        print(f"  - {name}")
else:
    print(f"\n✅ Todas as estratégias têm score")

# 2. Verificar se sinais referem estratégias válidas
if signals_in_db:
    signal_strategies = [s['strategy'] for s in signals_in_db]
    invalid_signals = set(signal_strategies) - set(strategy_names_perf)
    
    if invalid_signals:
        print(f"\n⚠️ Sinais de estratégias desconhecidas:")
        for name in invalid_signals:
            print(f"  - {name}")
    else:
        print(f"✅ Todos os sinais referem estratégias válidas")
```

---

## PASSO 5.6: RELATÓRIO FINAL DE VALIDAÇÃO

```python
print(f"\n{'='*60}")
print(f"📊 VALIDAÇÃO SUPABASE - RESUMO")
print(f"{'='*60}")
print(f"Strategy Performance: {len(strategies_in_db)} registros")
print(f"Strategy Scores: {len(scores_in_db)} registros")
print(f"Active Signals (10min): {len(signals_in_db)} sinais")
print(f"Integridade: {'✅ OK' if not missing_scores else '⚠️ Inconsistências detectadas'}")
print(f"{'='*60}")
```

**DECISÃO:**
- Se tudo OK: ✅ Deploy concluído com sucesso!
- Se houver problemas: Investigar manualmente.
```

---

### 🔹 FASE 6: RELATÓRIO EXECUTIVO FINAL
// turbo

```
📄 FASE 6: RELATÓRIO EXECUTIVO COMPLETO

Você é o **CTO** apresentando o relatório de deploy para stakeholders.

---

## PASSO 6.1: CONSOLIDAR MÉTRICAS

Reunir TODAS as métricas das fases anteriores:

```python
final_report = {
    'migration': {
        'source_files': len(source_files),
        'migrated': len(migrated),
        'errors': len(errors),
        'backup_path': backup_path
    },
    'static_analysis': {
        'total_tests': total_tests,
        'approved': total_ok,
        'rejected': total_errors,
        'approval_rate': f"{total_ok/total_tests*100:.1f}%"
    },
    'integration_test': {
        'duration_minutes': 5,
        'strategies_loaded': metrics['strategies_loaded'],
        'signals_generated': metrics['signals_generated'],
        'signals_sent': metrics['signals_sent_supabase'],
        'python_errors': metrics['python_errors'],
        'test_passed': passed
    },
    'supabase': {
        'strategy_performance_records': len(strategies_in_db),
        'strategy_scores_records': len(scores_in_db),
        'active_signals_10min': len(signals_in_db),
        'data_integrity': 'OK' if not missing_scores else 'Inconsistências'
    }
}

# Salvar em JSON
import json
report_file = f"{BOT_DIR}/deployment_report.json"
with open(report_file, 'w', encoding='utf-8') as f:
    json.dump(final_report, f, indent=2)

print(f"📄 Relatório JSON salvo: {report_file}")
```

---

## PASSO 6.2: GERAR RELATÓRIO MARKDOWN

```python
report_md = f"""
# 🚀 RELATÓRIO DE DEPLOY - MILLION BOTS VPS

**Data:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**Executor:** QA Master Agent

---

## ✅ RESUMO EXECUTIVO

{'🎉 **DEPLOY BEM-SUCEDIDO!**' if passed and len(strategies_in_db) > 0 else '⚠️ **DEPLOY COM RESSALVAS**'}

- **Estratégias migradas:** {len(migrated)}/{len(source_files)}
- **Aprovadas em testes:** {total_ok}/{total_tests} ({total_ok/total_tests*100:.1f}%)
- **Sinais gerados (5min):** {metrics['signals_generated']}
- **Dados no Supabase:** {len(strategies_in_db)} estratégias monitoradas

---

## 📊 FASE 1: MIGRAÇÃO

- **Origem:** `D:\\AGENTE GERADOR DE ESTRATEGIA\\strategies`
- **Destino:** `D:\\BACKEND PYTHON - BUG DERIV\\million_bots_vps\\strategies`
- **Arquivos migrados:** {len(migrated)}
- **Erros de sintaxe:** {len(errors)}
- **Backup criado em:** `{backup_path}`

### Arquivos Migrados:
"""

for file in migrated[:10]:  # Listar até 10
    report_md += f"- ✅ {file}\n"

if len(migrated) > 10:
    report_md += f"- ... (e mais {len(migrated) - 10} arquivos)\n"

report_md += f"""

---

## 🧪 FASE 2: TESTES ESTÁTICOS

### Importação
- ✅ Sucesso: {len(import_ok)}
- ❌ Falhas: {len(import_errors)}

### Instanciação
- ✅ Sucesso: {len(instantiation_ok)}
- ❌ Falhas: {len(instantiation_errors)}

### Mock Data
- ✅ Sucesso: {len(mock_test_ok)}
- ❌ Falhas: {len(mock_test_errors)}

**Taxa de Aprovação:** {total_ok/total_tests*100:.1f}%

---

## 🚀 FASE 3: TESTE DE INTEGRAÇÃO (5 minutos)

- **Estratégias carregadas:** {metrics['strategies_loaded']}
- **Conexões OK:** {metrics['connections_ok']}
- **Sinais gerados:** {metrics['signals_generated']}
- **Sinais enviados (Supabase):** {metrics['signals_sent_supabase']}
- **Erros Python:** {metrics['python_errors']}
- **Resultado:** {'✅ APROVADO' if passed else '❌ REPROVADO'}

### Logs Completos:
📋 Ver: `deployment_test.log`

---

## ✅ FASE 5: VALIDAÇÃO SUPABASE

### Tabela `strategy_performance`
- **Registros:** {len(strategies_in_db)}

"""

if strategies_in_db:
    report_md += "| Estratégia | Trades | WR | Status |\n"
    report_md += "|------------|--------|----|---------|\n"
    for strat in strategies_in_db[:10]:
        report_md += f"| {strat['strategy_name']} | {strat['total_trades']} | {strat['win_rate']:.1f}% | {strat.get('current_status', 'N/A')} |\n"

report_md += f"""

### Tabela `strategy_scores`
- **Registros:** {len(scores_in_db)}

"""

if scores_in_db:
    report_md += "| Estratégia | Score | Badge |\n"
    report_md += "|------------|-------|-------|\n"
    for score in scores_in_db[:10]:
        report_md += f"| {score['strategy_name']} | {score['total_score']}pts | {score['badge']} |\n"

report_md += f"""

### Tabela `active_signals` (últimos 10min)
- **Sinais ativos:** {len(signals_in_db)}

---

## 🎯 CONCLUSÃO

"""

if passed and len(strategies_in_db) > 0:
    report_md += """
✅ **DEPLOY COMPLETO E VALIDADO!**

O sistema Million Bots VPS está operacional com as estratégias otimizadas.
Pipeline Python → Supabase funcionando corretamente.

**Próximos Passos:**
1. Monitorar Win Rate real nas próximas 24h
2. Ajustar thresholds se necessário
3. Validar frontend consumindo `strategy_scores`
"""
else:
    report_md += """
⚠️ **DEPLOY PARCIAL - AÇÃO NECESSÁRIA**

Algumas estratégias apresentaram erros ou não geraram sinais.
Revisar seção de erros acima e corrigir antes de produção completa.
"""

report_md += f"""

---

**Relatório gerado automaticamente por QA Master Agent**
"""

# Salvar
report_md_file = f"{BOT_DIR}/deployment_report.md"
with open(report_md_file, 'w', encoding='utf-8') as f:
    f.write(report_md)

print(f"📄 Relatório Markdown salvo: {report_md_file}")
```

---

## PASSO 6.3: IMPRIMIR RELATÓRIO NO TERMINAL

```python
print("\n" + "="*60)
print(report_md)
print("="*60)
```

---

## OUTPUT FINAL:

```
📄 Relatório JSON salvo: D:\...\deployment_report.json
📄 Relatório Markdown salvo: D:\...\deployment_report.md

============================================================
🚀 RELATÓRIO DE DEPLOY - MILLION BOTS VPS
...
(relatório completo)
============================================================
```
```

---

## 🎯 **FIM DO WORKFLOW**

**Arquivos gerados:**
1. `deployment_test.log` — Logs brutos do bot (5min)
2. `deployment_report.json` — Métricas em formato JSON
3. `deployment_report.md` — Relatório executivo completo
4. `error_report.txt` — Se houver erros (opcional)

**Próxima ação:**
- Se deploy bem-sucedido: ✅ Validar frontend
- Se houver erros: ❌ Corrigir e re-executar `/deploy-estrategias`

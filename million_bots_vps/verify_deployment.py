
import os
import re
import json
import sys
from datetime import datetime
from dotenv import load_dotenv
from supabase import create_client

# Config
BOT_DIR = r"D:\BACKEND PYTHON - BUG DERIV\million_bots_vps"
LOG_FILE = os.path.join(BOT_DIR, "deployment_test.log")
REPORT_MD = os.path.join(BOT_DIR, "deployment_report.md")

# Load Env
load_dotenv(os.path.join(BOT_DIR, ".env"))
SUPABASE_URL = os.getenv('SUPABASE_URL')
SUPABASE_KEY = os.getenv('SUPABASE_SERVICE_KEY') or os.getenv('SUPABASE_SERVICE_ROLE_KEY')

print(f"🚀 INICIANDO ANÁLISE DE DEPLOY")
print(f"📂 Logs: {LOG_FILE}")

# Inicializar contadores
count_perf = 0
count_scores = 0
supabase_ok = False

# 1. Analisar Logs
if not os.path.exists(LOG_FILE):
    print("❌ Arquivo de log não encontrado!")
    sys.exit(1)

try:
    with open(LOG_FILE, 'r', encoding='utf-16') as f:
        logs = f.read()
except UnicodeError:
    try:
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            logs = f.read()
    except UnicodeError:
        with open(LOG_FILE, 'r', encoding='latin-1') as f:
            logs = f.read()

metrics = {
    'strategies_loaded': 0,
    'connections_ok': logs.count('✅'), # Aproximado
    'signals_generated': logs.count('gerou sinal') + logs.count('SIGNAL SENT'),
    'errors': logs.count('❌') + logs.count('ERROR') + logs.count('Exception'),
}

match = re.search(r'Loaded (\d+) strategies', logs) # Ajuste para padrão real
if match:
    metrics['strategies_loaded'] = int(match.group(1))

print(f"\n📊 ANÁLISE DE LOGS")
print(f"  Estratégias: {metrics['strategies_loaded']}")
print(f"  Sinais: {metrics['signals_generated']}")
print(f"  Erros: {metrics['errors']}")

# 2. Validar Supabase
print(f"\n📊 VALIDAÇÃO SUPABASE")
try:
    client = create_client(SUPABASE_URL, SUPABASE_KEY)
    
    # strategy_performance
    res_perf = client.table('strategy_performance').select('*', count='exact').execute()
    count_perf = len(res_perf.data)
    print(f"  strategy_performance: {count_perf} registros")
    
    # strategy_scores
    res_scores = client.table('strategy_scores').select('*', count='exact').execute()
    count_scores = len(res_scores.data)
    print(f"  strategy_scores: {count_scores} registros")
    
    # active_signals
    # res_signals = client.table('active_signals').select('*', count='exact').limit(5).order('created_at', desc=True).execute()
    # count_signals = len(res_signals.data) # Limitado
    # print(f"  active_signals (recentes): {count_signals}")

    supabase_ok = count_perf > 0 and count_scores > 0
    
except Exception as e:
    print(f"❌ Erro Supabase: {e}")
    supabase_ok = False

# 3. Gerar Relatório
status = "✅ SUCESSO" if metrics['errors'] == 0 and supabase_ok else "⚠️ COM RESSALVAS"

report = f"""
# 🚀 RELATÓRIO DE DEPLOY - MILLION BOTS VPS

**Data:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**Status:** {status}

## 📊 Métricas de Execução
- **Estratégias Carregadas:** {metrics['strategies_loaded']}
- **Sinais Gerados:** {metrics['signals_generated']}
- **Erros Detectados:** {metrics['errors']}

## 🗄️ Validação de Dados (Supabase)
- **Strategy Performance:** {count_perf} registros
- **Strategy Scores:** {count_scores} registros
- **Integridade:** {'✅ OK' if supabase_ok else '❌ FALHA'}

## 📝 Conclusão
O deploy foi executado. Verifique os logs detalhados em `deployment_test.log` se houver erros.
"""

with open(REPORT_MD, 'w', encoding='utf-8') as f:
    f.write(report)

print(f"\n📄 Relatório salvo em: {REPORT_MD}")
print(f"✅ CONCLUÍDO")

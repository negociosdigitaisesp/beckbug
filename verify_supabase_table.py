"""
Script para verificar se a tabela strategy_performance existe
e se está recebendo dados do PerformanceMonitor.
"""
import os
from supabase import create_client

# Credenciais
SUPABASE_URL = "https://xwclmxjeombwabfdvyij.supabase.co"
SERVICE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Inh3Y2xteGplb21id2FiZmR2eWlqIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc1MjUyNjQ1NCwiZXhwIjoyMDY4MTAyNDU0fQ.WWPKfSCDwjMRFUUsNB7aHbUWkJEMAICmPjcAsh7VUz4"

print("🔍 Conectando ao Supabase...")
client = create_client(SUPABASE_URL, SERVICE_KEY)

print("\n📊 Verificando tabela 'strategy_performance'...")
try:
    # Tentar fazer uma query simples
    response = client.table('strategy_performance').select("*").limit(10).execute()
    
    if response.data:
        print(f"✅ Tabela existe! Encontrados {len(response.data)} registros.")
        print("\n📋 Dados atuais:")
        for row in response.data:
            print(f"  - {row.get('strategy_name')}: {row.get('wins')}W / {row.get('losses')}L ({row.get('win_rate'):.1f}%)")
    else:
        print("⚠️ Tabela existe mas está vazia (nenhum registro ainda).")
        
except Exception as e:
    error_msg = str(e)
    if "relation" in error_msg.lower() or "does not exist" in error_msg.lower():
        print("❌ TABELA NÃO EXISTE!")
        print("\n📝 Você precisa criar a tabela manualmente:")
        print("   1. Abra o Supabase Dashboard")
        print("   2. Vá em 'SQL Editor'")
        print("   3. Cole e execute o SQL do arquivo 'setup_performance_table.sql'")
    else:
        print(f"❌ Erro ao acessar tabela: {e}")

print("\n" + "="*50)
print("🔍 Verificando se o PerformanceMonitor está tentando salvar...")
print("   (Verifique os logs do master_bot.py para mensagens '👻 Virtual Trade')")

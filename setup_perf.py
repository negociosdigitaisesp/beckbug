import os
import requests
import logging

# Config
SUPABASE_URL = "https://xwclmxjeombwabfdvyij.supabase.co"
# Using the SERVICE_ROLE_KEY provided in the prompt
SERVICE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Inh3Y2xteGplb21id2FiZmR2eWlqIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc1MjUyNjQ1NCwiZXhwIjoyMDY4MTAyNDU0fQ.WWPKfSCDwjMRFUUsNB7aHbUWkJEMAICmPjcAsh7VUz4"

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("SetupPerf")

def run_sql(sql):
    """
    Tenta executar SQL via API do Supabase (pg_meta) se disponível,
    ou imprime instruções caso não seja possível via REST padrão.
    
    Nota: A API padrão do PostgREST não executa DDL arbitrário.
    A API 'pg_meta' geralmente requer autenticação específica ou estar habilitada.
    Entretanto, vamos tentar usar o endpoint /rest/v1/rpc/exec_sql se existir (pattern comum).
    """
    
    # Tentativa 1: Endpoint RPC se o usuário tiver criado uma função 'exec_sql' (comum em setups avançados)
    rpc_url = f"{SUPABASE_URL}/rest/v1/rpc/exec_sql"
    headers = {
        "apikey": SERVICE_KEY,
        "Authorization": f"Bearer {SERVICE_KEY}",
        "Content-Type": "application/json"
    }
    
    # SQL para criar a tabela
    logger.info("Tentando criar tabela...")
    
    # Se não conseguirmos via RPC, vamos tentar usar a biblioteca supabase-py se ela expor algo,
    # mas o jeito MAIS garantido sem senha do DB é pedir ao usuário.
    # Vou imprimir o SQL para garantir.
    print("-" * 50)
    print(sql)
    print("-" * 50)
    
    # Mock result for now as we know direct DDL via REST is standardly blocked
    logger.warning("Supabase REST API não permite CREATE TABLE diretamente sem uma função RPC configurada.")
    logger.warning("Por favor, copie o SQL acima e execute no 'SQL Editor' do dashboard do Supabase.")

if __name__ == "__main__":
    sql_content = """
    CREATE TABLE IF NOT EXISTS strategy_performance (
        id BIGSERIAL PRIMARY KEY,
        strategy_name TEXT NOT NULL UNIQUE,
        wins INTEGER DEFAULT 0,
        losses INTEGER DEFAULT 0,
        win_rate NUMERIC DEFAULT 0.0,
        total_trades INTEGER DEFAULT 0,
        last_updated TIMESTAMPTZ DEFAULT NOW()
    );
    CREATE INDEX IF NOT EXISTS idx_perf_strategy ON strategy_performance (strategy_name);
    ALTER TABLE strategy_performance ENABLE ROW LEVEL SECURITY;
    """
    run_sql(sql_content)

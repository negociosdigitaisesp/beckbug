"""
Cria a tabela strategy_scores via HTTP endpoint do Supabase.
"""
import os
import requests
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SERVICE_KEY = os.getenv("SUPABASE_SERVICE_KEY") or os.getenv("SUPABASE_SERVICE_ROLE_KEY")

# Extrair o project ref da URL
# https://xwclmxjeombwabfdvyij.supabase.co -> xwclmxjeombwabfdvyij
PROJECT_REF = SUPABASE_URL.replace("https://", "").split(".")[0]

SQL = """
CREATE TABLE IF NOT EXISTS strategy_scores (
    id BIGSERIAL PRIMARY KEY,
    strategy_name TEXT NOT NULL UNIQUE,
    score INTEGER NOT NULL DEFAULT 0,
    badge TEXT NOT NULL DEFAULT 'hidden',
    badge_stars INTEGER NOT NULL DEFAULT 0,
    rank INTEGER NOT NULL DEFAULT 0,
    edge REAL DEFAULT 0,
    consistency REAL DEFAULT 0,
    regime_fit REAL DEFAULT 0,
    recent_perf REAL DEFAULT 0,
    frequency REAL DEFAULT 0,
    expected_wr REAL DEFAULT 0,
    recent_wr REAL DEFAULT 0,
    total_trades INTEGER DEFAULT 0,
    frequency_1h INTEGER DEFAULT 0,
    expectation_per_trade REAL DEFAULT 0,
    regime TEXT DEFAULT '',
    regime_confidence REAL DEFAULT 0,
    recommendation TEXT DEFAULT '',
    reason_hidden TEXT DEFAULT '',
    visible BOOLEAN DEFAULT true,
    last_updated TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_scores_visible ON strategy_scores (visible, score DESC);
CREATE INDEX IF NOT EXISTS idx_scores_name ON strategy_scores (strategy_name);
"""

REALTIME_SQL = "ALTER PUBLICATION supabase_realtime ADD TABLE strategy_scores;"

print("🔧 Criando tabela strategy_scores...")

# Tentar via Supabase Management API (SQL endpoint)
headers = {
    "apikey": SERVICE_KEY,
    "Authorization": f"Bearer {SERVICE_KEY}",
    "Content-Type": "application/json",
    "Prefer": "return=representation"
}

# Abordagem: Usar o endpoint /rest/v1/rpc com uma função helper
# Primeiro, vamos criar a função helper via o SQL editor endpoint
# Na verdade, vamos simplesmente tentar inserir um registro de teste
# Se a tabela não existir, criamos manualmente

from supabase import create_client
client = create_client(SUPABASE_URL, SERVICE_KEY)

# Teste 1: Verificar se a tabela já existe
try:
    result = client.table("strategy_scores").select("strategy_name").limit(1).execute()
    print(f"✅ Tabela strategy_scores já existe! ({len(result.data)} registros)")
except Exception as e:
    error_msg = str(e)
    if "relation" in error_msg and "does not exist" in error_msg:
        print("❌ Tabela não existe. Criando via upsert bootstrap...")
        
        # Tentar criar a tabela via "hack" — inserir vai falhar, mas vamos tentar psycopg2 com URL correta
        db_url = os.getenv("DATABASE_URL", "")
        
        # Corrigir a senha se tiver colchetes (problema comum)
        # postgresql://postgres:[senha]@host:port/db -> remover [ e ]
        if "[" in db_url:
            # Extrair partes
            import re
            match = re.match(r'postgresql://postgres:\[(.+?)\]@(.+)', db_url)
            if match:
                password = match.group(1)
                rest = match.group(2)
                db_url_fixed = f"postgresql://postgres:{password}@{rest}"
                print(f"🔧 URL corrigida (removidos colchetes da senha)")
            else:
                db_url_fixed = db_url
        else:
            db_url_fixed = db_url
        
        try:
            import psycopg2
            conn = psycopg2.connect(db_url_fixed)
            conn.autocommit = True
            cur = conn.cursor()
            cur.execute(SQL)
            print("✅ Tabela criada via psycopg2!")
            
            # Tentar habilitar realtime
            try:
                cur.execute(REALTIME_SQL)
                print("✅ Realtime habilitado!")
            except Exception as rt_err:
                print(f"⚠️ Realtime: {rt_err} (pode já estar habilitado)")
            
            cur.close()
            conn.close()
        except Exception as e2:
            print(f"❌ psycopg2 falhou: {e2}")
            print("\n" + "=" * 60)
            print("📋 COPIE E COLE o SQL abaixo no Supabase Dashboard → SQL Editor:")
            print("=" * 60)
            print(SQL)
            print(REALTIME_SQL)
            print("=" * 60)
    else:
        print(f"❌ Erro inesperado: {e}")

# Verificação final
try:
    result = client.table("strategy_scores").select("strategy_name").limit(1).execute()
    print(f"\n✅ VERIFICAÇÃO FINAL: Tabela strategy_scores OK!")
except Exception as e:
    print(f"\n⚠️ Tabela ainda não acessível. Execute o SQL no Dashboard.")

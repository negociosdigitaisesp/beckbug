import os
import sys
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import logging

# Configuração de Logger
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Credenciais fornecidas
DB_URL = "postgresql://postgres:[aoidaoqidowqidowq]@db.xwclmxjeombwabfdvyij.supabase.co:5432/postgres"

# SQL de Setup (Simplificado para verificação/criação)
SETUP_SQL = """
CREATE TABLE IF NOT EXISTS public.active_signals (
    id BIGSERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ DEFAULT NOW() NOT NULL,
    asset TEXT NOT NULL,
    strategy TEXT NOT NULL,
    direction TEXT NOT NULL CHECK (direction IN ('CALL', 'PUT')),
    confidence SMALLINT NOT NULL CHECK (confidence BETWEEN 0 AND 100),
    allocation SMALLINT NOT NULL DEFAULT 100 CHECK (allocation BETWEEN 0 AND 100),
    regime TEXT NOT NULL,
    expiry_seconds SMALLINT NOT NULL DEFAULT 60,
    extra JSONB DEFAULT '{}'::jsonb
);

CREATE INDEX IF NOT EXISTS idx_signals_created ON public.active_signals (created_at DESC);

ALTER TABLE public.active_signals ENABLE ROW LEVEL SECURITY;

-- Limpeza de Policy antiga se existir para recriar
DROP POLICY IF EXISTS "Authenticated users can read signals" ON public.active_signals;
CREATE POLICY "Authenticated users can read signals" ON public.active_signals FOR SELECT TO authenticated USING (true);

ALTER PUBLICATION supabase_realtime ADD TABLE public.active_signals;
"""

def verify_and_setup():
    logger.info("🔌 Conectando ao Supabase via Postgres...")
    
    try:
        # Tentar conexão
        conn = psycopg2.connect(DB_URL)
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cur = conn.cursor()
        logger.info("✅ Conexão estabelecida com sucesso!")
        
        # Executar Setup
        logger.info("🛠️ Verificando/Criando tebela 'active_signals'...")
        cur.execute(SETUP_SQL)
        logger.info("✅ Tabela verificada/criada.")
        
        # Testar Insert
        logger.info("🧪 Testando inserção de sinal de teste...")
        test_signal = """
        INSERT INTO public.active_signals (asset, strategy, direction, confidence, regime, expiry_seconds)
        VALUES ('TEST_ASSET', 'TEST_STRATEGY_CLI', 'CALL', 99, 'TEST_REGIME', 60)
        RETURNING id;
        """
        cur.execute(test_signal)
        signal_id = cur.fetchone()[0]
        logger.info(f"✅ Sinal de teste inserido com ID: {signal_id}")
        
        # Testar Select
        cur.execute("SELECT * FROM public.active_signals WHERE id = %s", (signal_id,))
        row = cur.fetchone()
        logger.info(f"✅ Leitura confirmada: {row}")
        
        # Limpar teste
        # cur.execute("DELETE FROM public.active_signals WHERE id = %s", (signal_id,))
        # logger.info("🧹 Sinal de teste removido.")
        
        cur.close()
        conn.close()
        return True

    except Exception as e:
        logger.error(f"❌ Falha na verificação: {e}")
        return False

if __name__ == "__main__":
    success = verify_and_setup()
    if not success:
        sys.exit(1)

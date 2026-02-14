import os
import sys
import logging
from supabase import create_client

# Configuração de Logger
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Credenciais fornecidas
SUPABASE_URL = "https://xwclmxjeombwabfdvyij.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Inh3Y2xteGplb21id2FiZmR2eWlqIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc1MjUyNjQ1NCwiZXhwIjoyMDY4MTAyNDU0fQ.WWPKfSCDwjMRFUUsNB7aHbUWkJEMAICmPjcAsh7VUz4"

def verify_table_rest():
    logger.info("🔌 Conectando ao Supabase via REST...")
    
    try:
        client = create_client(SUPABASE_URL, SUPABASE_KEY)
        logger.info("✅ Cliente inicializado.")
        
        # Tentar Insert
        logger.info("🧪 Testando inserção na tabela 'active_signals'...")
        data = {
            "asset": "TEST_ASSET_REST",
            "strategy": "TEST_STRATEGY_REST",
            "direction": "PUT",
            "confidence": 88,
            "regime": "TEST_REGIME",
            "expiry_seconds": 60
        }
        
        response = client.table("active_signals").insert(data).execute()
        
        if response.data:
            logger.info(f"✅ Sinal inserido com sucesso: {response.data}")
            return True
        else:
            logger.error("❌ Falha na inserção (sem dados retornados).")
            return False

    except Exception as e:
        logger.error(f"❌ Erro na verificação REST: {e}")
        return False

if __name__ == "__main__":
    success = verify_table_rest()
    if not success:
        sys.exit(1)

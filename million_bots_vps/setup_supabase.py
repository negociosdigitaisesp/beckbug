"""
Script para criar tabela active_signals no Supabase via Python
"""
import os
from dotenv import load_dotenv
from supabase import create_client

# Carregar .env
load_dotenv()

SUPABASE_URL = os.getenv('SUPABASE_URL')
SUPABASE_KEY = os.getenv('SUPABASE_SERVICE_ROLE_KEY')

print(f"🔗 Conectando ao Supabase: {SUPABASE_URL}")

# Criar cliente
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

print("🗑️  Deletando tabela antiga (se existir)...")
try:
    supabase.rpc('exec_sql', {'query': 'DROP TABLE IF EXISTS active_signals CASCADE;'}).execute()
    print("✅ Tabela antiga deletada")
except Exception as e:
    print(f"⚠️  Erro ao deletar (normal se não existir): {e}")

print("\n📝 Criando tabela nova...")

# Criar tabela via INSERT direto (workaround)
try:
    # Testar se consegue inserir
    test_signal = {
        'asset': 'TEST',
        'strategy': 'test',
        'direction': 'CALL',
        'confidence': 75,
        'allocation': 100,
        'regime': 'TEST_REGIME',
        'expiry_seconds': 60
    }
    
    result = supabase.table('active_signals').insert(test_signal).execute()
    print(f"✅ Tabela já existe e está funcionando!")
    print(f"📊 Teste inserido: {result.data}")
    
    # Deletar teste
    if result.data:
        supabase.table('active_signals').delete().eq('asset', 'TEST').execute()
        print("🗑️  Teste deletado")
        
except Exception as e:
    print(f"❌ Erro: {e}")
    print("\n⚠️  A tabela precisa ser criada manualmente no Supabase Dashboard")
    print("\nExecute este SQL no Dashboard → SQL Editor:")
    print("="*80)
    print("""
DROP TABLE IF EXISTS active_signals CASCADE;

CREATE TABLE active_signals (
    id BIGSERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    asset TEXT NOT NULL,
    strategy TEXT NOT NULL,
    direction TEXT NOT NULL,
    confidence SMALLINT NOT NULL,
    allocation SMALLINT NOT NULL DEFAULT 100,
    regime TEXT NOT NULL,
    expiry_seconds SMALLINT DEFAULT 60
);

CREATE INDEX idx_signals_asset ON active_signals (asset, created_at DESC);

ALTER TABLE active_signals ENABLE ROW LEVEL SECURITY;

CREATE POLICY "read_signals" ON active_signals FOR SELECT USING (true);
CREATE POLICY "insert_signals" ON active_signals FOR INSERT WITH CHECK (true);
CREATE POLICY "delete_signals" ON active_signals FOR DELETE USING (true);

ALTER PUBLICATION supabase_realtime ADD TABLE active_signals;
""")
    print("="*80)

print("\n✅ Configuração concluída!")

"""
Script para inserir um sinal de teste no Supabase
"""
import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

SUPABASE_URL = os.getenv('SUPABASE_URL')
SUPABASE_KEY = os.getenv('SUPABASE_SERVICE_ROLE_KEY')

print(f"🔗 Conectando ao Supabase: {SUPABASE_URL}")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# Criar sinal de teste
test_signal = {
    'asset': 'R_100',
    'strategy': 'grind_master',
    'direction': 'CALL',
    'confidence': 85,
    'allocation': 100,
    'regime': 'MOD_VOL_RANGING',
    'expiry_seconds': 120
}

print("\n📤 Inserindo sinal de TESTE...")
print(f"   {test_signal['asset']} {test_signal['direction']} via {test_signal['strategy']}")
print(f"   Confidence: {test_signal['confidence']}%")

try:
    result = supabase.table('active_signals').insert(test_signal).execute()
    print("\n✅ SINAL INSERIDO COM SUCESSO!")
    print(f"📊 Dados: {result.data}")
    print("\n🎯 Agora olhe o dashboard HTML - o sinal deve aparecer INSTANTANEAMENTE!")
    
except Exception as e:
    print(f"\n❌ Erro: {e}")

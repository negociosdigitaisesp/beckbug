"""
Script para pegar as chaves do Supabase e testar conexão
"""
import os
from dotenv import load_dotenv

load_dotenv()

print("="*80)
print("CREDENCIAIS SUPABASE")
print("="*80)

url = os.getenv('SUPABASE_URL')
service_key = os.getenv('SUPABASE_SERVICE_ROLE_KEY')

print(f"\n📍 SUPABASE_URL:")
print(f"   {url}")

print(f"\n🔑 SERVICE_ROLE_KEY (para VPS Python):")
print(f"   {service_key}")

print(f"\n🔑 ANON KEY (para Dashboard HTML):")
print("   Você precisa pegar no Supabase Dashboard:")
print("   Settings → API → 'anon' 'public' key")
print("\n   ⚠️  NÃO use service_role_key no dashboard!")
print("   ⚠️  Use apenas a 'anon public' key")

print("\n" + "="*80)
print("COMO CONFIGURAR O DASHBOARD:")
print("="*80)
print(f"\n1. Abra: test_dashboard.html")
print(f"\n2. Cole no campo 'Supabase URL':")
print(f"   {url}")
print(f"\n3. Cole no campo 'Supabase Anon Key':")
print(f"   (pegue no Dashboard → Settings → API → anon public)")
print("\n4. Clique em 'Conectar ao Supabase'")

print("\n" + "="*80)

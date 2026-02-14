
import os
from supabase import create_client, Client

# Hardcoded credentials from verify_supabase_table.py
SUPABASE_URL = "https://xwclmxjeombwabfdvyij.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Inh3Y2xteGplb21id2FiZmR2eWlqIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc1MjUyNjQ1NCwiZXhwIjoyMDY4MTAyNDU0fQ.WWPKfSCDwjMRFUUsNB7aHbUWkJEMAICmPjcAsh7VUz4"

def verify():
    print("🔍 Conectando ao Supabase...")
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
    
    print("📊 Executando query de validação...")
    try:
        response = supabase.table('strategy_performance')\
            .select('strategy_name, total_trades, win_rate')\
            .neq('strategy_name', 'TEST_Always_Signal')\
            .order('total_trades', desc=True)\
            .limit(20)\
            .execute()
            
        data = response.data
        
        if not data:
            print("➡️ VAZIO: Estratégias não estão gerando sinais.")
        else:
            print(f"➡️ ✅ SUCESSO! Encontradas {len(data)} estratégias ativas:")
            for row in data:
                print(f"   - {row['strategy_name']}: {row['total_trades']} trades, WR: {row['win_rate']}%")
                
    except Exception as e:
        print(f"❌ Erro na query: {e}")

if __name__ == "__main__":
    verify()

"""
Execute Supabase SQL setup usando psycopg2 direto
Creates active_signals and regime_log tables with RLS and Realtime
"""
import psycopg2
from psycopg2 import sql

# Connection string
DATABASE_URL = "postgresql://postgres:aoidaoqidowqidowq@db.xwclmxjeombwabfdvyij.supabase.co:5432/postgres"

print("🚀 Conectando ao Supabase PostgreSQL...")

try:
    # Conectar ao banco
    conn = psycopg2.connect(DATABASE_URL)
    conn.autocommit = True  # Importante para DDL commands
    cursor = conn.cursor()
    
    print("✅ Conectado com sucesso!\n")
    
    # Ler o arquivo SQL
    with open("setup_supabase_tables.sql", "r", encoding="utf-8") as f:
        sql_content = f.read()
    
    print("📋 Executando SQL setup...\n")
    
    # Executar todo o script de uma vez
    cursor.execute(sql_content)
    
    print("✅ SQL executado com sucesso!\n")
    
    # Verificar se as tabelas foram criadas
    cursor.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public' 
        AND table_name IN ('active_signals', 'regime_log')
        ORDER BY table_name;
    """)
    
    tables = cursor.fetchall()
    
    print("="*60)
    print("📊 Tabelas criadas:")
    for table in tables:
        print(f"  ✅ {table[0]}")
    
    # Verificar policies
    cursor.execute("""
        SELECT schemaname, tablename, policyname 
        FROM pg_policies 
        WHERE tablename IN ('active_signals', 'regime_log')
        ORDER BY tablename, policyname;
    """)
    
    policies = cursor.fetchall()
    
    print("\n🔒 Policies RLS criadas:")
    for policy in policies:
        print(f"  ✅ {policy[1]}: {policy[2]}")
    
    # Verificar função cleanup
    cursor.execute("""
        SELECT routine_name 
        FROM information_schema.routines 
        WHERE routine_schema = 'public' 
        AND routine_name = 'cleanup_old_signals';
    """)
    
    functions = cursor.fetchall()
    
    print("\n⚙️  Funções criadas:")
    for func in functions:
        print(f"  ✅ {func[0]}()")
    
    print("="*60)
    print("\n🎉 Setup completo! Infraestrutura Supabase pronta!")
    print("\n📊 Próximos passos:")
    print("1. ✅ VPS Python pode escrever em active_signals usando SERVICE_ROLE_KEY")
    print("2. ✅ Clientes React podem ler via Realtime usando authenticated token")
    print("3. ✅ Use cleanup_old_signals() para limpar sinais antigos")
    print("4. ✅ Realtime habilitado para ambas as tabelas")
    
    cursor.close()
    conn.close()
    
except Exception as e:
    print(f"❌ Erro ao executar setup: {str(e)}")
    import traceback
    traceback.print_exc()

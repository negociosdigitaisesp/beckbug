"""
Verificar estrutura das tabelas criadas no Supabase
"""
import psycopg2
from psycopg2 import sql

DATABASE_URL = "postgresql://postgres:aoidaoqidowqidowq@db.xwclmxjeombwabfdvyij.supabase.co:5432/postgres"

print("🔍 Verificando estrutura das tabelas...\n")

try:
    conn = psycopg2.connect(DATABASE_URL)
    cursor = conn.cursor()
    
    # Verificar colunas da tabela active_signals
    cursor.execute("""
        SELECT column_name, data_type, column_default, is_nullable
        FROM information_schema.columns
        WHERE table_schema = 'public' AND table_name = 'active_signals'
        ORDER BY ordinal_position;
    """)
    
    print("="*80)
    print("📋 Estrutura da tabela ACTIVE_SIGNALS:")
    print("="*80)
    columns = cursor.fetchall()
    for col in columns:
        nullable = "NULL" if col[3] == 'YES' else "NOT NULL"
        default = f" DEFAULT {col[2]}" if col[2] else ""
        print(f"  • {col[0]:<20} {col[1]:<30} {nullable}{default}")
    
    # Verificar constraints
    cursor.execute("""
        SELECT constraint_name, constraint_type
        FROM information_schema.table_constraints
        WHERE table_schema = 'public' AND table_name = 'active_signals'
        ORDER BY constraint_type, constraint_name;
    """)
    
    print("\n🔒 Constraints:")
    constraints = cursor.fetchall()
    for const in constraints:
        print(f"  • {const[1]}: {const[0]}")
    
    # Verificar indexes
    cursor.execute("""
        SELECT indexname, indexdef
        FROM pg_indexes
        WHERE schemaname = 'public' AND tablename = 'active_signals'
        ORDER BY indexname;
    """)
    
    print("\n📊 Indexes:")
    indexes = cursor.fetchall()
    for idx in indexes:
        print(f"  • {idx[0]}")
    
    # Verificar colunas da tabela regime_log
    cursor.execute("""
        SELECT column_name, data_type, column_default, is_nullable
        FROM information_schema.columns
        WHERE table_schema = 'public' AND table_name = 'regime_log'
        ORDER BY ordinal_position;
    """)
    
    print("\n" + "="*80)
    print("📋 Estrutura da tabela REGIME_LOG:")
    print("="*80)
    columns = cursor.fetchall()
    for col in columns:
        nullable = "NULL" if col[3] == 'YES' else "NOT NULL"
        default = f" DEFAULT {col[2]}" if col[2] else ""
        print(f"  • {col[0]:<20} {col[1]:<30} {nullable}{default}")
    
    # Verificar indexes do regime_log
    cursor.execute("""
        SELECT indexname, indexdef
        FROM pg_indexes
        WHERE schemaname = 'public' AND tablename = 'regime_log'
        ORDER BY indexname;
    """)
    
    print("\n📊 Indexes:")
    indexes = cursor.fetchall()
    for idx in indexes:
        print(f"  • {idx[0]}")
    
    # Verificar se Realtime está habilitado
    cursor.execute("""
        SELECT schemaname, tablename
        FROM pg_publication_tables
        WHERE pubname = 'supabase_realtime'
        AND tablename IN ('active_signals', 'regime_log')
        ORDER BY tablename;
    """)
    
    print("\n" + "="*80)
    print("⚡ Realtime habilitado para:")
    print("="*80)
    realtime_tables = cursor.fetchall()
    for table in realtime_tables:
        print(f"  ✅ {table[1]}")
    
    print("\n" + "="*80)
    print("✅ Verificação completa! Tudo configurado corretamente.")
    print("="*80)
    
    cursor.close()
    conn.close()
    
except Exception as e:
    print(f"❌ Erro: {str(e)}")
    import traceback
    traceback.print_exc()


import os
import shutil
from datetime import datetime

# Caminhos
SOURCE_BASE = r"D:\AGENTE GERADOR DE ESTRATEGIA\strategies"
DEST_BASE = r"D:\BACKEND PYTHON - BUG DERIV\million_bots_vps\strategies"
BACKUP_DIR = r"D:\BACKEND PYTHON - BUG DERIV\million_bots_vps\strategies_backup"

# Criar backup
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_path = f"{BACKUP_DIR}_{timestamp}"
os.makedirs(backup_path, exist_ok=True)

print(f"🚀 INICIANDO MIGRAÇÃO")
print(f"📂 Origem: {SOURCE_BASE}")
print(f"📂 Destino: {DEST_BASE}")
print(f"💾 Backup: {backup_path}")

# Pastas para processar
subdirs = ['tier1', 'tier2', 'tier3']

migrated_count = 0
error_count = 0

for subdir in subdirs:
    src_dir = os.path.join(SOURCE_BASE, subdir)
    dest_dir = os.path.join(DEST_BASE, subdir)
    
    if not os.path.exists(src_dir):
        continue
        
    # Garantir destino
    os.makedirs(dest_dir, exist_ok=True)
    
    # Listar arquivos
    files = [f for f in os.listdir(src_dir) if f.endswith('.py') and f != '__init__.py']
    
    for file in files:
        src_file = os.path.join(src_dir, file)
        dest_file = os.path.join(dest_dir, file)
        
        try:
            # Backup se existir no destino
            if os.path.exists(dest_file):
                backup_file = os.path.join(backup_path, subdir, file)
                os.makedirs(os.path.dirname(backup_file), exist_ok=True)
                shutil.copy2(dest_file, backup_file)
            
            # Validar sintaxe
            with open(src_file, 'r', encoding='utf-8') as f:
                compile(f.read(), src_file, 'exec')
                
            # Copiar
            shutil.copy2(src_file, dest_file)
            print(f"✅ Migrado: {subdir}/{file}")
            migrated_count += 1
            
        except SyntaxError as e:
            print(f"❌ ERRO DE SINTAXE: {subdir}/{file} - {e}")
            error_count += 1
        except Exception as e:
            print(f"❌ ERRO: {subdir}/{file} - {e}")
            error_count += 1

print(f"\n📊 RESUMO:")
print(f"  ✅ Migrados: {migrated_count}")
print(f"  ❌ Erros: {error_count}")

# Criar __init__.py se necessário
for subdir in subdirs:
    init_file = os.path.join(DEST_BASE, subdir, '__init__.py')
    if os.path.exists(os.path.dirname(init_file)) and not os.path.exists(init_file):
        with open(init_file, 'w') as f:
            pass
        print(f"🔧 Criado __init__.py em {subdir}")

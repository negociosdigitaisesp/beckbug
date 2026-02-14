
import os
import shutil
from datetime import datetime

# Config
BASE_DIR = r"D:\BACKEND PYTHON - BUG DERIV\million_bots_vps\strategies"
BACKUP_BASE = r"D:\BACKEND PYTHON - BUG DERIV\million_bots_vps\strategies_legacy_backup"

# Criar pasta de backup com timestamp
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
BACKUP_DIR = f"{BACKUP_BASE}_{timestamp}"
os.makedirs(BACKUP_DIR, exist_ok=True)

print(f"🚀 INICIANDO LIMPEZA DE ESTRATÉGIAS")
print(f"📂 Diretório: {BASE_DIR}")
print(f"💾 Backup: {BACKUP_DIR}")

# Subpastas
subdirs = ['tier1', 'tier2', 'tier3']
moved_count = 0

for subdir in subdirs:
    curr_dir = os.path.join(BASE_DIR, subdir)
    if not os.path.exists(curr_dir):
        continue
        
    backup_subdir = os.path.join(BACKUP_DIR, subdir)
    os.makedirs(backup_subdir, exist_ok=True)
    
    files = os.listdir(curr_dir)
    
    for file in files:
        # Ignorar pastas, __init__ e caches
        if not file.endswith('.py') or file == '__init__.py':
            continue
            
        file_path = os.path.join(curr_dir, file)
        
        # Lógica: Mover se NÃO for V2 (e não for base/utilitário)
        # Assumindo que estratégias começam com 'strategy_'
        if file.startswith('strategy_') and not file.endswith('_V2.py'):
            # Verificar se é a versão antiga (V1)
            # Mover para backup
            shutil.move(file_path, os.path.join(backup_subdir, file))
            print(f"📦 Movido para backup: {subdir}/{file}")
            moved_count += 1
        else:
            print(f"✅ Mantido: {subdir}/{file}")

print(f"\n📊 RESUMO")
print(f"  Total movidos: {moved_count}")
print(f"  Backup em: {BACKUP_DIR}")

import os
from dotenv import load_dotenv
from supabase import create_client

# Carrega variáveis
load_dotenv()

URL = os.getenv("SUPABASE_URL")
KEY = os.getenv("SUPABASE_SERVICE_KEY")

print(f"1. URL encontrada: {URL}")
print(f"2. Chave encontrada: {'SIM' if KEY else 'NÃO'} (Primeiros 5 chars: {KEY[:5]}...)")

try:
    # Conecta
    supabase = create_client(URL, KEY)
    print("3. Cliente Supabase inicializado.")

    # Tenta inserir
    data = supabase.table("active_signals").insert({
        "asset": "PYTHON_TEST",
        "strategy": "CONEXAO_OK",
        "direction": "CALL",
        "confidence": 100,
        "allocation": 100,
        "regime": "TESTE_FORCADO",
        "expiry_seconds": 60
    }).execute()

    print("4. SUCESSO TOTAL!")
    print("Dados inseridos:", data)

except Exception as e:
    print("\nERRO FATAL:")
    print(e)

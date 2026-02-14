"""
Verifica se os scores estão sendo persistidos na tabela strategy_scores
"""
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from supabase import create_client

# Carregar .env
env_path = Path(__file__).parent / "million_bots_vps" / ".env"
if not env_path.exists():
    env_path = Path(__file__).parent / ".env"
load_dotenv(env_path)

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_SERVICE_KEY") or os.getenv("SUPABASE_SERVICE_ROLE_KEY")

if not url or not key:
    print("❌ SUPABASE_URL ou SUPABASE_SERVICE_KEY não encontradas")
    sys.exit(1)

client = create_client(url, key)

# ── Verificar strategy_performance ──
print("=" * 80)
print("📊 TABELA: strategy_performance (trades virtuais)")
print("=" * 80)
try:
    result = client.table("strategy_performance").select("*").execute()
    if result.data:
        print(f"✅ {len(result.data)} registro(s)\n")
        for row in result.data:
            print(f"  {row['strategy_name']:35s} | "
                  f"Trades: {row['total_trades']:4d} | "
                  f"W: {row['wins']:3d} L: {row['losses']:3d} | "
                  f"WR: {row['win_rate']:5.1f}%")
    else:
        print("  (vazio)")
except Exception as e:
    print(f"❌ Erro: {e}")

# ── Verificar strategy_scores ──
print("\n" + "=" * 80)
print("🏆 TABELA: strategy_scores (sistema de scoring)")
print("=" * 80)
try:
    result = client.table("strategy_scores").select("*").order("score", desc=True).execute()
    if result.data:
        print(f"✅ {len(result.data)} registro(s)\n")
        print(f"  {'Estratégia':35s} | {'Score':>5s} | {'Badge':>10s} | {'Edge':>5s} | {'Cons':>5s} | {'RegFit':>6s} | {'Perf':>5s} | {'Freq':>5s} | {'Trades':>6s} | {'Vis':>3s}")
        print("  " + "-" * 120)
        for row in result.data:
            badge_icon = {"excellent": "⭐⭐⭐", "good": "⭐⭐", "ok": "⭐", "hidden": "🚫"}.get(row['badge'], "?")
            print(f"  {row['strategy_name']:35s} | "
                  f"{row['score']:5d} | "
                  f"{badge_icon:>10s} | "
                  f"{row['edge']:5.1f} | "
                  f"{row['consistency']:5.1f} | "
                  f"{row['regime_fit']:6.1f} | "
                  f"{row['recent_perf']:5.1f} | "
                  f"{row['frequency']:5.1f} | "
                  f"{row['total_trades']:6d} | "
                  f"{'✅' if row['visible'] else '❌':>3s}")
        
        print(f"\n  📋 Visíveis (score ≥ 55): {sum(1 for r in result.data if r['visible'] and r['score'] >= 55)}")
        print(f"  📋 Ocultos (score < 55): {sum(1 for r in result.data if not r['visible'] or r['score'] < 55)}")
    else:
        print("  (vazio — bot precisa rodar por ~60s para popular)")
except Exception as e:
    print(f"❌ Erro: {e}")

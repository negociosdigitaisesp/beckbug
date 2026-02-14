import asyncio
import logging
import os
import sys
import time
from dotenv import load_dotenv

# Carregar env antes de importar módulos que usam env
load_dotenv()

from config import ASSETS, DERIV_WS_URL, DERIV_APP_ID
from connection.deriv_ws import DerivWebSocket
from data.candle_store import CandleStore
from engine.regime_detector import RegimeEngine
from engine.strategy_selector import StrategySelector
from engine.risk_gate import RiskGate
from dispatch.supabase_client import SupabaseManager
from engine.strategy_loader import StrategyLoader


# Setup Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger("MasterBot")

# Estado Global
candle_store = CandleStore()
# Um RegimeEngine por ativo
regime_engines = {asset: RegimeEngine() for asset in ASSETS}
# Carregador dinâmico de estratégias
logger.info("🔧 Inicializando Strategy Loader...")
loader = StrategyLoader(strategies_dir="strategies")
all_strategies = loader.load_all()

# Converter para dict para compatibilidade com StrategySelector
# Usa o atributo 'name' se existir, senão usa o nome da classe
strategies = {}
for strat_name, strat in all_strategies.items():
    # OBS: O loader já retorna {name: instance}, mas vamos garantir
    name = getattr(strat, 'name', strat_name)
    strategies[name] = strat

logger.info(f"📦 Estratégias disponíveis: {list(strategies.keys())}")

# Inicializar selector com TODAS as estratégias
strategy_selector = StrategySelector(strategies)
risk_gate = RiskGate()
db = SupabaseManager()

# Inicializar Monitor de Performance + Scorer
from engine.performance_monitor import PerformanceMonitor
from engine.strategy_scorer import StrategyScorer
monitor = PerformanceMonitor(db_manager=db)
scorer = StrategyScorer(db_manager=db)

# Watchdog: rastreia última atividade
last_candle_time = {}
WATCHDOG_TIMEOUT = 120  # 2 minutos sem dados = problema

# Configuração de Depuração
FORCED_MODE = True  # Se True, ignora regime e ativa todas as estratégias


async def on_new_candle(asset, candle_data, is_history=False):
    """
    Callback principal disparado pelo WebSocket a cada candle.
    """
    # Atualizar watchdog
    if not is_history:
        last_candle_time[asset] = time.time()
    
    # 1. Armazenar Candle
    if is_history:
        candle_store.init_from_history(asset, candle_data)
        count = len(candle_data)
        logger.info(f"[{asset}] 📚 History loaded: {count} candles. Ready? {candle_store.is_ready(asset)}")
        return

    candle_store.add_candle(asset, candle_data)
    
    # 2. Verificar Prontidão (Cold Start)
    if not candle_store.is_ready(asset):
        current = len(candle_store.dataframes.get(asset, []))
        logger.warning(f"[{asset}] ⏳ Warming up... {current}/30 candles")
        return

    # 3. Calcular Indicadores
    try:
        candle_store.calculate_indicators(asset)
        df = candle_store.get_dataframe(asset)
    except Exception as e:
        logger.error(f"[{asset}] ❌ Error calculating indicators: {e}")
        return

    # 4. Detectar Regime
    try:
        regime = regime_engines[asset].update(df)
    except Exception as e:
        logger.error(f"[{asset}] ❌ Error in Regime Engine: {e}")
        return

    # FORCED MODE LOGIC
    if FORCED_MODE:
        # Forçar todas as estratégias a 100%
        # keys das estratégias estão na var global 'strategies'
        all_strat_names = list(strategies.keys())
        regime['allocation'] = {name: 1.0 for name in all_strat_names}
        regime['regime_key'] = "FORCED_TEST"
        regime['is_paused'] = False
        
        # Log apenas uma vez por minuto para não floodar (opcional, aqui simplificado)
        
        # Log sempre para debug
        logger.info(f"[{asset}] 🧪 FORCED MODE: Testando {len(all_strat_names)} estratégias")

    # Log de Estado (Vitalidade do sistema)
    last_close = df.iloc[-1]['close']
    logger.info(
        f"[{asset}] 📊 {regime['regime_key']} | Price: {last_close} | "
        f"Active Bots: {[k for k,v in regime['allocation'].items() if v > 0]}"
    )

    # 5. Selecionar Estratégia
    if regime['is_paused']:
        # Mesmo pausado, rodamos para Shadow Mode (monitoramento)
        pass

    # Log de Diagnóstico (Solicitado)
    active_strats = [k for k, v in regime['allocation'].items() if v > 0]
    # logger.debug(f"[{asset}] Regime: {regime['regime_key']} | Active: {active_strats}")

    # 4. Atualizar Monitor de Performance (Shadow Mode)
    current_price = df.iloc[-1]['close']
    monitor.check_results({asset: current_price})

    # 5. SHADOW MODE — Coletar sinais de TODAS as estratégias
    raw_signals = strategy_selector.get_all_signals(df)
    all_signals = []

    # Filtrar e Enriquecer Sinais (Identity & Asset Guard)
    for signal in raw_signals:
        strat_key = signal.get('strategy')
        strategy_instance = strategies.get(strat_key)
        
        if not strategy_instance:
            continue

        # 1. Trava de Ativo: Só processa se a estratégia for do ativo atual (ou Universal)
        strat_asset = getattr(strategy_instance, 'asset', 'Universal')
        if strat_asset != 'Universal' and strat_asset != asset:
            # Ignorar sinal de estratégia de outro ativo
            continue

        # 2. Identidade: Garantir nome exato da classe/instância
        signal['strategy'] = getattr(strategy_instance, 'name', strat_key)
        
        # 3. Ativo Explícito
        signal['asset'] = asset
        
        all_signals.append(signal)

    # 6. Processar cada sinal (Filtrado)
    for signal in all_signals:
        strat_name = signal['strategy']
        direction = signal['direction']
        
        # Registrar Trade Virtual + Frequência
        monitor.add_virtual_trade(strat_name, asset, direction, current_price, signal.get('expiry_seconds', 60))
        scorer.record_signal(strat_name)
    
    # 7. Recalcular Scores (a cada 60s internamente)
    scorer.calculate_scores(monitor, regime)
    
    # 8. Despachar apenas sinais de estratégias aprovadas pelo Scorer
    for signal in all_signals:
        strat_name = signal['strategy']
        direction = signal['direction']
        
        if scorer.should_dispatch(strat_name):
            signal['asset'] = asset
            signal['regime'] = regime['regime_key']
            signal['epoch'] = int(df.iloc[-1]['epoch']) if 'epoch' in df.columns else 0
            
            approved, reason = risk_gate.can_trade(signal)
            if approved:
                success = db.send_signal(signal)
                if success:
                    score_data = scorer.scores.get(strat_name, {})
                    logger.info(
                        f"[{asset}] 🚀 SIGNAL SENT (Elite): {direction} {strat_name} "
                        f"(Score: {score_data.get('score', 0)}pts, "
                        f"Badge: {score_data.get('badge', '?')})"
                    )

async def watchdog_monitor():
    """
    Monitora se o bot está recebendo dados.
    Se ficar 2 minutos sem dados, força reconexão.
    """
    while True:
        await asyncio.sleep(30)  # Verifica a cada 30s
        
        now = time.time()
        for asset in ASSETS:
            if asset in last_candle_time:
                elapsed = now - last_candle_time[asset]
                if elapsed > WATCHDOG_TIMEOUT:
                    logger.error(
                        f"⚠️ WATCHDOG ALERT: {asset} sem dados há {int(elapsed)}s! "
                        f"Possível problema de conexão."
                    )
                    # O deriv_ws.py já tem auto-reconnect, então só alertamos
                    # Se quiser forçar restart total, pode usar sys.exit(1) aqui

async def main():
    logger.info("🔥 MILLION BOTS ENGINE STARTING...")
    
    # Conectar DB
    try:
        db.connect()
    except Exception as e:
        logger.critical(f"Database connection failed: {e}")
        return

    # Iniciar WebSocket
    ws = DerivWebSocket(
        on_candle_callback=on_new_candle
    )
    
    await ws.connect()
    
    logger.info(f"🔌 Subscribing to assets: {ASSETS}")
    for asset in ASSETS:
        await ws.subscribe_candles(asset)
        # Delay pequeno para não estourar rate limit na inicialização
        await asyncio.sleep(0.5)
    
    # Iniciar watchdog
    watchdog_task = asyncio.create_task(watchdog_monitor())
    
    # Manter rodando
    try:
        await ws.run_forever()
    except asyncio.CancelledError:
        logger.info("🛑 Bot shutdown requested")
        watchdog_task.cancel()
        await ws.disconnect()

def run_with_auto_restart():
    """
    Wrapper que reinicia o bot automaticamente em caso de crash.
    """
    restart_count = 0
    max_restarts = 10
    
    while restart_count < max_restarts:
        try:
            logger.info(f"🚀 Starting bot (attempt {restart_count + 1}/{max_restarts})...")
            asyncio.run(main())
            # Se chegou aqui, foi shutdown gracioso
            logger.info("✅ Bot stopped gracefully")
            break
        except KeyboardInterrupt:
            logger.info("🛑 Bot stopped by user (Ctrl+C)")
            break
        except Exception as e:
            restart_count += 1
            logger.error(f"💥 CRASH: {e}", exc_info=True)
            
            if restart_count < max_restarts:
                wait_time = min(5 * restart_count, 60)  # Exponential backoff, max 60s
                logger.warning(f"⏳ Restarting in {wait_time}s... ({restart_count}/{max_restarts})")
                time.sleep(wait_time)
            else:
                logger.critical(f"❌ Max restart attempts ({max_restarts}) reached. Giving up.")
                sys.exit(1)

if __name__ == "__main__":
    run_with_auto_restart()

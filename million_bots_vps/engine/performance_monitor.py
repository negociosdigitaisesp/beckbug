import logging
import time
from typing import Dict, List, Optional
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

class PerformanceMonitor:
    """
    Monitora a performance das estratégias em tempo real (Shadow Mode).
    Mantém registro de 'Trades Virtuais' e calcula Win Rate.
    """
    def __init__(self, db_manager=None):
        self.db = db_manager
        self.pending_trades = [] # List of dicts
        self.strategy_stats = {} # {name: {'wins': 0, 'losses': 0, 'history': []}}
        self.min_trades_for_rank = 10 # Minimo para considerar no ranking
        
        # TESTE DE CONEXÃO
        if self.db and self.db.client:
            try:
                test = self.db.client.table("strategy_performance").select("*").limit(1).execute()
                logger.info(f"✅ PerformanceMonitor conectado ao Supabase. Tabela OK.")
            except Exception as e:
                logger.error(f"❌ ERRO DE CONEXÃO COM SUPABASE: {e}")
                logger.error("⚠️ Verifique se a tabela 'strategy_performance' existe no Supabase")
        else:
            logger.warning("⚠️ PerformanceMonitor rodando SEM conexão com Supabase (modo memória)")

        
    def add_virtual_trade(self, strategy_name: str, asset: str, direction: str, 
                          entry_price: float, expiry_seconds: int = 60):
        """Registra um novo trade virtual"""
        expiry_time = time.time() + expiry_seconds
        trade = {
            'strategy': strategy_name,
            'asset': asset,
            'direction': direction,
            'entry_price': entry_price,
            'expiry_time': expiry_time,
            'start_time': time.time()
        }
        self.pending_trades.append(trade)
        # logger.debug(f"👻 Virtual Trade OPEN: {strategy_name} {asset} {direction} @ {entry_price}")

    def check_results(self, current_prices: Dict[str, float]):
        """
        Verifica trades expirados e atualiza estatísticas.
        Deve ser chamado a cada tick/candle.
        """
        now = time.time()
        remaining_trades = []
        
        for trade in self.pending_trades:
            if now >= trade['expiry_time']:
                # Trade expirou, verificar resultado
                asset = trade['asset']
                current_price = current_prices.get(asset)
                
                if current_price:
                    self._infere_result(trade, current_price)
                else:
                    logger.warning(f"⚠️ Preço não disponível para {asset} ao finalizar trade virtual.")
            else:
                remaining_trades.append(trade)
        
        self.pending_trades = remaining_trades

    def _infere_result(self, trade, exit_price):
        """Calcula Win/Loss e atualiza stats"""
        direction = trade['direction']
        entry = trade['entry_price']
        strategy = trade['strategy']
        
        is_win = False
        if direction == 'CALL':
            is_win = exit_price > entry
        elif direction == 'PUT':
            is_win = exit_price < entry
            
        # Atualizar memória
        if strategy not in self.strategy_stats:
            self.strategy_stats[strategy] = {'wins': 0, 'losses': 0, 'history': []}
            
        stats = self.strategy_stats[strategy]
        
        if is_win:
            stats['wins'] += 1
            result_str = "WIN"
            stats['history'].append(1)
        else:
            stats['losses'] += 1
            result_str = "LOSS"
            stats['history'].append(0)
            
        # Manter histórico limitado (últimos 20)
        if len(stats['history']) > 20:
            stats['history'].pop(0)
            
        # Log
        logger.info(f"👻 Virtual Trade {result_str}: {strategy} {trade['asset']} {direction} "
                    f"(Entry: {entry:.5f}, Exit: {exit_price:.5f})")
                    
        # Persistir no DB (Best Effort)
        if self.db and self.db.client:
            try:
                # Preparar payload
                payload = {
                    'strategy_name': strategy,
                    'wins': stats['wins'],
                    'losses': stats['losses'],
                    'win_rate': self.get_win_rate(strategy),
                    'total_trades': stats['wins'] + stats['losses'],
                    'last_updated': datetime.utcnow().isoformat()
                }
                
                # LOG ANTES DO ENVIO
                logger.info(f"📤 ENVIANDO PARA SUPABASE: {strategy} | Trades: {payload['total_trades']} | WR: {payload['win_rate']:.1f}%")
                logger.debug(f"📋 Payload: {payload}")
                
                # Upsert (requires unique constraint on strategy_name)
                result = self.db.client.table('strategy_performance').upsert(payload, on_conflict='strategy_name').execute()
                
                # LOG APÓS O ENVIO
                logger.info(f"✅ ENVIADO COM SUCESSO: {strategy}")
                logger.debug(f"📥 Resposta Supabase: {result.data}")
                
            except Exception as e:
                logger.error(f"❌ ERRO AO ENVIAR PARA SUPABASE: {strategy} | {e}")
                import traceback
                traceback.print_exc()
        else:
            logger.debug(f"⚠️ Sem conexão DB - Stats de {strategy} apenas em memória")

    def get_win_rate(self, strategy_name: str, window: int = 20) -> float:
        """Retorna Win Rate dos últimos N trades"""
        stats = self.strategy_stats.get(strategy_name)
        if not stats:
            return 0.0
            
        history = stats['history'][-window:]
        if not history:
            return 0.0
            
        return (sum(history) / len(history)) * 100

    def should_dispatch(self, strategy_name: str) -> bool:
        """A Peneira: Só libera se Win Rate > 75%"""
        win_rate = self.get_win_rate(strategy_name)
        stats = self.strategy_stats.get(strategy_name, {})
        total = len(stats.get('history', []))
        
        # Precisa de histórico mínimo para confiar
        if total < 5: 
            return False # Em calibração
            
        return win_rate >= 75.0

    def log_ranking(self):
        """Imprime o placar no log"""
        ranking = []
        for name, stats in self.strategy_stats.items():
            wr = self.get_win_rate(name)
            total = len(stats['history'])
            ranking.append((name, wr, stats['wins'], stats['losses'], total))
            
        # Ordenar por Win Rate
        ranking.sort(key=lambda x: x[1], reverse=True)
        
        # Top 3 + resumo
        log_msg = "[RANKING 🏆] "
        parts = []
        for r in ranking[:5]:
            parts.append(f"{r[0]}: {r[3]}W-{r[3]}L ({r[1]:.0f}%)")
            
        if parts:
            logger.info(log_msg + " | ".join(parts))

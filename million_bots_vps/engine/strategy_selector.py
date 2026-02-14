"""
Strategy Selector - Escolhe o melhor sinal entre estratégias ativas
"""
import logging
from typing import Dict, List, Optional
import pandas as pd

logger = logging.getLogger(__name__)


class StrategySelector:
    """
    Recebe a lista de estratégias ativas (do Regime Engine) e suas alocações,
    roda cada uma, e seleciona o MELHOR sinal.
    
    Critério de seleção quando múltiplas estratégias geram sinal:
    1. Maior confidence score
    2. Em caso de empate: prioridade fixa (spike_scalper > momentum_rider > grind_master > breakout_hunter)
    
    NÃO roda estratégias com allocation = 0 (desativadas pelo regime).
    """
    
    def __init__(self, strategies: Dict):
        """
        strategies: dict com {name: instance}
        Ex: {"grind_master": GrindMaster(), "momentum_rider": MomentumRider(), ...}
        """
        self.strategies = strategies
        
        # Prioridade em caso de empate (Vazio pois sem estratégias)
        self.priority = {}
    
    def select_signal(self, df: pd.DataFrame, allocation: Dict[str, int]) -> Optional[Dict]:
        """
        Roda todas as estratégias ativas e seleciona o melhor sinal.
        
        Params:
            df: DataFrame com indicadores calculados
            allocation: dict do RegimeEngine {strategy_name: percent}
        
        Returns:
            Melhor sinal com campo 'allocation' adicionado, ou None
        
        Fluxo:
        1. Filtrar estratégias com allocation > 0
        2. Rodar generate_signal() de cada uma
        3. Coletar todos os sinais não-None
        4. Se nenhum sinal → retornar None
        5. Se 1 sinal → retornar ele
        6. Se múltiplos → selecionar por confidence, depois prioridade
        7. Adicionar campo 'allocation' ao sinal selecionado
        8. Logar todas as estratégias que geraram sinal (debug)
        """
        # Filtrar estratégias ativas (allocation > 0)
        # SE allocation estiver vazio (shadow mode ou default), rodar TODAS com allocation fictícia
        if not allocation:
            active_strategies = self.strategies
            # Allocation fictícia para log
            allocation = {name: 100 for name in self.strategies}
        else:
            active_strategies = {
                name: self.strategies[name]
                for name, alloc in allocation.items()
                if alloc > 0 and name in self.strategies
            }
        
        if not active_strategies:
            logger.debug("No active strategies (all allocation = 0)")
            return None
        
        # Rodar cada estratégia ativa
        candidates = []
        for name, strategy in active_strategies.items():
            try:
                signal = strategy.generate_signal(df)
                if signal is not None:
                    # Adicionar allocation ao sinal
                    signal['allocation'] = allocation[name]
                    candidates.append(signal)
                else:
                    # LOG DIAGNÓSTICO (Solicitado pelo User)
                    asset = df.iloc[-1].name if not df.empty else "UNKNOWN"
                    logger.debug(f"[{asset}] {name} analisando... Condições não atingidas.")
            except Exception as e:
                logger.error(
                    f"Error running strategy {name}: {e}",
                    exc_info=True
                )
        
        # Se nenhum sinal
        if not candidates:
            active_names = list(active_strategies.keys())
            logger.debug(f"No signals from active strategies: {active_names}")
            return None
        
        # Se apenas 1 sinal
        if len(candidates) == 1:
            signal = candidates[0]
            logger.info(
                f"📡 Signal selected: {signal['strategy']} {signal['direction']} "
                f"conf={signal['confidence']} | Candidates: 1"
            )
            return signal
        
        # Múltiplos sinais: selecionar por confidence, depois prioridade
        def signal_key(sig):
            confidence = sig.get('confidence', 0)
            priority = self.priority.get(sig.get('strategy', ''), 0)
            return (confidence, priority)
        
        # Ordenar por confidence (desc) e prioridade (desc)
        candidates.sort(key=signal_key, reverse=True)
        best_signal = candidates[0]
        
        # Log com todas as candidatas
        candidate_summary = [
            f"{s['strategy']}({s['confidence']})" for s in candidates
        ]
        logger.info(
            f"📡 Signal selected: {best_signal['strategy']} {best_signal['direction']} "
            f"conf={best_signal['confidence']} | Candidates: {len(candidates)} {candidate_summary}"
        )
        
        return best_signal

    def get_all_signals(self, df: pd.DataFrame) -> List[Dict]:
        """
        Retorna TODOS os sinais gerados por todas as estratégias carregadas.
        Usado para Shadow Mode (monitoramento e validação).
        """
        signals = []
        for name, strategy in self.strategies.items():
            try:
                signal = strategy.generate_signal(df)
                if signal:
                    # Garantir que o nome da estratégia está no sinal
                    if 'strategy' not in signal:
                        signal['strategy'] = name
                    signals.append(signal)
            except Exception as e:
                pass # Shadow mode não deve travar o bot
                
        return signals

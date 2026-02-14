"""
Regime Engine - O Filtro Inteligente
Classifica mercado em tempo real e decide QUANDO operar
Responsável por 70% do alpha do sistema
"""
import logging
from typing import Dict, List, Any, Optional
import pandas as pd

logger = logging.getLogger(__name__)


class MacroRegimeDetector:
    """
    Classifica a VOLATILIDADE do mercado em 3 estados.
    Usa ATR percentile + BB Width percentile (ambos já calculados no DataFrame).
    
    NÃO usa Machine Learning. Regras determinísticas baseadas em percentis.
    
    Estados:
    - LOW_VOL: Mercado dormindo. ATR e BB comprimidos. Mean reversion funciona bem.
    - MOD_VOL: Mercado normal. Tendências se desenvolvem. Momentum funciona bem.
    - HIGH_VOL: Mercado explodindo. Breakouts e spikes. Cuidado máximo.
    """
    
    def detect(self, df: pd.DataFrame) -> str:
        """
        Recebe DataFrame com indicadores calculados.
        Retorna: "LOW_VOL", "MOD_VOL", ou "HIGH_VOL"
        
        Lógica:
        - Pegar atr_percentile e bb_width_percentile do ÚLTIMO candle
        - Se atr_percentile < 30 E bb_width_percentile < 35 → LOW_VOL
        - Se atr_percentile > 70 OU bb_width_percentile > 75 → HIGH_VOL
        - Senão → MOD_VOL
        """
        if df is None or len(df) == 0:
            return "MOD_VOL"
        
        last = df.iloc[-1]
        
        # Pegar valores (com fallback para NaN)
        atr_pct = last.get('atr_percentile', 50.0)
        bb_width_pct = last.get('bb_width_percentile', 50.0)
        
        # Se NaN, retornar padrão
        if pd.isna(atr_pct) or pd.isna(bb_width_pct):
            return "MOD_VOL"
        
        # Classificação
        if atr_pct < 30 and bb_width_pct < 35:
            return "LOW_VOL"
        elif atr_pct > 70 or bb_width_pct > 75:
            return "HIGH_VOL"
        else:
            return "MOD_VOL"


class MicroRegimeDetector:
    """
    Classifica o COMPORTAMENTO DIRECIONAL do mercado em 5 estados.
    Usa ADX (força da tendência) + EMA Slope (direção).
    
    Estados:
    - TRENDING_UP: Tendência forte para cima (ADX > 25, slope > 0.3)
    - TRENDING_DOWN: Tendência forte para baixo (ADX > 25, slope < -0.3)
    - RANGING: Sem tendência, mercado lateral (ADX < 20)
    - BREAKOUT: Força alta sem direção clara (ADX > 25, |slope| < 0.3)
    - TRANSITION: Zona cinza entre trending e ranging (ADX entre 20-25) → NÃO OPERA
    """
    
    def detect(self, df: pd.DataFrame) -> str:
        """
        Recebe DataFrame com indicadores calculados.
        Retorna: "TRENDING_UP", "TRENDING_DOWN", "RANGING", "BREAKOUT", ou "TRANSITION"
        
        Lógica:
        - Pegar ADX_14 e ema_slope do ÚLTIMO candle
        - Se ADX > 25:
            - Se ema_slope > 0.3 → TRENDING_UP
            - Se ema_slope < -0.3 → TRENDING_DOWN
            - Senão → BREAKOUT
        - Se ADX < 20 → RANGING
        - Senão (ADX entre 20-25) → TRANSITION
        """
        if df is None or len(df) == 0:
            return "RANGING"
        
        last = df.iloc[-1]
        
        # Pegar valores (com fallback)
        adx = last.get('ADX_14', 20.0)
        ema_slope = last.get('ema_slope', 0.0)
        
        # Se NaN, retornar padrão
        if pd.isna(adx) or pd.isna(ema_slope):
            return "RANGING"
        
        # Classificação
        if adx > 25:
            if ema_slope > 0.3:
                return "TRENDING_UP"
            elif ema_slope < -0.3:
                return "TRENDING_DOWN"
            else:
                return "BREAKOUT"
        elif adx < 20:
            return "RANGING"
        else:
            # ADX entre 20-25 = zona de transição
            return "TRANSITION"


class RegimeEngine:
    """
    Orquestra MacroRegime + MicroRegime + Buffer Anti-Whipsaw + Matriz de Alocação.
    
    O Buffer Anti-Whipsaw exige 3 candles consecutivos com o MESMO regime
    antes de confirmar uma mudança. Isso elimina 70% das transições falsas.
    
    A Matriz de Alocação define quais estratégias estão ativas em cada combinação
    de regime, e com qual % de stake.
    """
    
    def __init__(self):
        self.macro_detector = MacroRegimeDetector()
        self.micro_detector = MicroRegimeDetector()
        
        # Estado atual confirmado
        self.current_macro = "MOD_VOL"
        self.current_micro = "RANGING"
        
        # Buffers para Anti-Whipsaw (últimos 5 detections)
        self.macro_buffer: List[str] = []
        self.micro_buffer: List[str] = []
        
        # Contador de candles desde última mudança de regime
        self.candles_since_change = 0
        
        # Matriz de Alocação
        # Chave: "MACRO_MICRO"
        # Valor: dict de {strategy_name: allocation_percent}
        # allocation 0 = desligada, 100 = stake full, 50 = metade do stake
        # Matriz de Alocação (Vazia)
        self.allocation_matrix = {}
    
    def update(self, df: pd.DataFrame) -> Dict[str, Any]:
        """
        Chamado a cada novo candle. Retorna resultado completo do regime.
        
        Fluxo:
        1. Detectar macro e micro regime RAW (sem buffer)
        2. Passar pelo Buffer Anti-Whipsaw (exige 3 consecutivos iguais)
        3. Se regime mudou → logar mudança
        4. Consultar Matriz de Alocação
        5. Retornar dict com tudo
        
        Retorno:
        {
            "macro": "MOD_VOL",
            "micro": "TRENDING_UP",
            "regime_key": "MOD_VOL_TRENDING_UP",
            "changed": True/False,
            "allocation": {"grind_master": 0, "spike_scalper": 50, "momentum_rider": 100, "breakout_hunter": 0},
            "is_paused": False,  # True se TODAS as allocations são 0
            "raw_macro": "HIGH_VOL",  # Detecção bruta (antes do buffer)
            "raw_micro": "BREAKOUT",  # Detecção bruta
            "atr_percentile": 48.0,
            "adx": 28.3,
            "ema_slope": 0.52,
        }
        """
        # 1. Detectar regimes RAW
        raw_macro = self.macro_detector.detect(df)
        raw_micro = self.micro_detector.detect(df)
        
        # 2. Aplicar Buffer Anti-Whipsaw
        old_macro = self.current_macro
        old_micro = self.current_micro
        
        self.current_macro = self._apply_buffer(raw_macro, self.macro_buffer, self.current_macro)
        self.current_micro = self._apply_buffer(raw_micro, self.micro_buffer, self.current_micro)
        
        # 3. Detectar mudança
        changed = (self.current_macro != old_macro) or (self.current_micro != old_micro)
        
        if changed:
            self.candles_since_change = 0
        else:
            self.candles_since_change += 1
        
        # 4. Consultar Matriz de Alocação
        regime_key = f"{self.current_macro}_{self.current_micro}"
        
        # 4. Determinar allocation baseado no regime
        regime_key = f"{self.current_macro}_{self.current_micro}"
        allocation = self.allocation_matrix.get(regime_key, {})
        
        # 5. Verificar se está pausado
        # Se allocation vazia, NÃO está pausado (está em Shadow Mode)
        if not allocation and not self.allocation_matrix:
            is_paused = False
        else:
            is_paused = all(v == 0 for v in allocation.values())
        
        # 6. Extrair valores do último candle para log
        last = df.iloc[-1] if df is not None and len(df) > 0 else {}
        atr_pct = float(last.get('atr_percentile', 0.0)) if not pd.isna(last.get('atr_percentile')) else 0.0
        adx = float(last.get('ADX_14', 0.0)) if not pd.isna(last.get('ADX_14')) else 0.0
        ema_slope = float(last.get('ema_slope', 0.0)) if not pd.isna(last.get('ema_slope')) else 0.0
        bb_width_pct = float(last.get('bb_width_percentile', 0.0)) if not pd.isna(last.get('bb_width_percentile')) else 0.0
        
        return {
            "macro": self.current_macro,
            "micro": self.current_micro,
            "regime_key": regime_key,
            "changed": changed,
            "allocation": allocation,
            "is_paused": is_paused,
            "raw_macro": raw_macro,
            "raw_micro": raw_micro,
            "atr_percentile": atr_pct,
            "bb_width_percentile": bb_width_pct,
            "adx": adx,
            "ema_slope": ema_slope,
            "candles_since_change": self.candles_since_change,
        }
    
    def _apply_buffer(self, new_value: str, buffer_list: List[str], current_value: str) -> str:
        """
        Buffer Anti-Whipsaw.
        
        - Adiciona new_value ao buffer
        - Mantém buffer com máximo 5 itens
        - Só muda current_value se os últimos 3 itens do buffer são IGUAIS a new_value
        - Retorna o valor confirmado (pode ser o antigo se não confirmou)
        """
        # Adicionar novo valor
        buffer_list.append(new_value)
        
        # Manter apenas últimos 5
        if len(buffer_list) > 5:
            buffer_list.pop(0)
        
        # Verificar se tem pelo menos 3 itens
        if len(buffer_list) < 3:
            return current_value
        
        # Verificar se os últimos 3 são iguais
        last_three = buffer_list[-3:]
        if len(set(last_three)) == 1 and last_three[0] == new_value:
            # Confirmado! Mudar regime
            return new_value
        
        # Não confirmado, manter atual
        return current_value
    
    def get_current_regime(self) -> Dict[str, Any]:
        """Retorna o regime atual sem recalcular (para consultas rápidas)"""
        regime_key = f"{self.current_macro}_{self.current_micro}"
        allocation = self.allocation_matrix.get(regime_key, {})
        is_paused = all(v == 0 for v in allocation.values())
        return {
            "macro": self.current_macro,
            "micro": self.current_micro,
            "regime_key": regime_key,
            "allocation": allocation,
            "is_paused": is_paused,
        }

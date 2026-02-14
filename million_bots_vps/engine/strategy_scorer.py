"""
Strategy Scorer — Sistema de Pontuação (0-100) por Estratégia.

Calcula 5 critérios:
  Edge (30pts)          - Expectativa matemática normalizada
  Consistency (25pts)   - Coeficiente de variação dos últimos 30 trades
  Regime Fit (25pts)    - Adequação ao regime de mercado atual
  Recent Perf (15pts)   - Delta entre WR recente (20 trades) vs histórico
  Frequency (5pts)      - Sinais na última hora vs target

Classificações:
  85-100: ⭐⭐⭐ EXCELENTE
  70-84:  ⭐⭐ BOM
  55-69:  ⭐ OK
  0-54:   🚫 OCULTO
"""
import logging
import time
import math
from typing import Dict, List, Any, Optional
from datetime import datetime

logger = logging.getLogger(__name__)

# ── Mapeamento de Regime Ideal por Estratégia ──
# Define qual regime favorece cada estratégia (baseado na lógica das estratégias)
STRATEGY_REGIME_MAP = {
    # Tier 1 - Mean Reversion / Reversal
    "strategy_1_bollinger_mean_reversion": {"ideal_micro": ["RANGING"], "ideal_macro": ["LOW_VOL", "MOD_VOL"]},
    "strategy_2_rsi_extreme_reversal":     {"ideal_micro": ["RANGING", "TRANSITION"], "ideal_macro": ["LOW_VOL", "MOD_VOL"]},
    "strategy_7_stochastic_oversold_scalp":{"ideal_micro": ["RANGING"], "ideal_macro": ["LOW_VOL", "MOD_VOL"]},
    "strategy_4_double_top_sniper":        {"ideal_micro": ["RANGING", "TRANSITION"], "ideal_macro": ["MOD_VOL"]},
    
    # Tier 1 - Trend Following / Momentum
    "strategy_3_ema_trend_ride":           {"ideal_micro": ["TRENDING_UP", "TRENDING_DOWN"], "ideal_macro": ["MOD_VOL"]},
    "strategy_6_macd_zero_cross":          {"ideal_micro": ["TRENDING_UP", "TRENDING_DOWN", "TRANSITION"], "ideal_macro": ["MOD_VOL"]},
    "strategy_8_parabolic_sar":            {"ideal_micro": ["TRENDING_UP", "TRENDING_DOWN"], "ideal_macro": ["MOD_VOL"]},
    
    # Tier 1 - Breakout
    "strategy_5_keltner_channel_breakout": {"ideal_micro": ["BREAKOUT"], "ideal_macro": ["MOD_VOL", "HIGH_VOL"]},
    
    # Tier 3 - Scalp (rápidos, todos os regimes com preferências)
    "strategy_9_fast_rsi_bounce":          {"ideal_micro": ["RANGING", "TRANSITION"], "ideal_macro": ["LOW_VOL", "MOD_VOL"]},
    "strategy_10_ema_micro_trend":         {"ideal_micro": ["TRENDING_UP", "TRENDING_DOWN"], "ideal_macro": ["MOD_VOL"]},
    "strategy_11_bollinger_squeeze_scalp": {"ideal_micro": ["RANGING", "BREAKOUT"], "ideal_macro": ["LOW_VOL"]},
    "strategy_12_stoch_fast_cross":        {"ideal_micro": ["RANGING"], "ideal_macro": ["LOW_VOL", "MOD_VOL"]},
    "strategy_13_rsi_adx_rapid_fire":      {"ideal_micro": ["TRENDING_UP", "TRENDING_DOWN"], "ideal_macro": ["MOD_VOL"]},
    "strategy_14_keltner_scalp_pro":       {"ideal_micro": ["BREAKOUT", "TRENDING_UP", "TRENDING_DOWN"], "ideal_macro": ["MOD_VOL", "HIGH_VOL"]},
    "strategy_15_macd_histogram_flash":    {"ideal_micro": ["TRENDING_UP", "TRENDING_DOWN", "BREAKOUT"], "ideal_macro": ["MOD_VOL"]},
}

# Target de frequência (sinais por hora)
TARGET_FREQUENCY = 4  # 3-5 sinais/hora é ideal


class StrategyScorer:
    """
    Calcula scores de 0-100 para cada estratégia a cada 60 segundos.
    Usa dados do PerformanceMonitor + RegimeEngine.
    """

    def __init__(self, db_manager=None):
        self.db = db_manager
        self.scores: Dict[str, Dict] = {}
        self.last_calc_time = 0
        self.calc_interval = 60  # Recalcular a cada 60 segundos
        
        # Rastreamento de sinais por hora (para critério Frequência)
        # {strategy_name: [timestamp1, timestamp2, ...]}
        self.signal_timestamps: Dict[str, List[float]] = {}

    def record_signal(self, strategy_name: str):
        """Registra o timestamp de um sinal para cálculo de frequência."""
        if strategy_name not in self.signal_timestamps:
            self.signal_timestamps[strategy_name] = []
        self.signal_timestamps[strategy_name].append(time.time())
        
        # Manter apenas última hora
        cutoff = time.time() - 3600
        self.signal_timestamps[strategy_name] = [
            t for t in self.signal_timestamps[strategy_name] if t > cutoff
        ]

    def calculate_scores(self, monitor, regime_data: Dict[str, Any]) -> Dict[str, Dict]:
        """
        Calcula scores para TODAS as estratégias monitoradas.
        
        Args:
            monitor: PerformanceMonitor com strategy_stats
            regime_data: Dict retornado por RegimeEngine.update()
        
        Returns:
            Dict com score por estratégia
        """
        now = time.time()
        
        # Rate limit: só recalcula a cada 60s
        if now - self.last_calc_time < self.calc_interval:
            return self.scores
        
        self.last_calc_time = now
        
        all_scores = {}
        
        for strategy_name, stats in monitor.strategy_stats.items():
            score_data = self._score_strategy(strategy_name, stats, regime_data, monitor)
            all_scores[strategy_name] = score_data
        
        # Calcular rankings
        sorted_strats = sorted(all_scores.items(), key=lambda x: x[1]['score'], reverse=True)
        for rank, (name, data) in enumerate(sorted_strats, 1):
            all_scores[name]['rank'] = rank
        
        self.scores = all_scores
        
        # Persistir no Supabase
        self._persist_scores(all_scores)
        
        # Log ranking
        self._log_scores(all_scores)
        
        return all_scores

    def _score_strategy(self, name: str, stats: Dict, regime: Dict, monitor) -> Dict:
        """Calcula o score completo para uma estratégia."""
        total_trades = stats['wins'] + stats['losses']
        history = stats.get('history', [])
        
        # ── Critérios ──
        edge = self._calc_edge(stats, total_trades)
        consistency = self._calc_consistency(history)
        regime_fit = self._calc_regime_fit(name, regime)
        recent_perf = self._calc_recent_perf(stats, history, monitor, name)
        frequency = self._calc_frequency(name)
        
        # ── Score Total ──
        score_raw = edge + consistency + regime_fit + recent_perf + frequency
        
        # ── Hard Rules ──
        expectation = self._calc_expectation(stats)
        visible = True
        reason_hidden = ""
        
        # HARD RULE 1: Expectativa negativa → ZERO
        if expectation <= 0 and total_trades >= 10:
            score_raw = 0
            visible = False
            reason_hidden = "Negative mathematical expectation"
        
        # HARD RULE 2: Menos de 20 trades → OCULTO
        if total_trades < 20:
            visible = False
            reason_hidden = f"Insufficient trades ({total_trades}/20 minimum)"
        
        score = max(0, min(100, int(score_raw)))
        
        # Badge
        if score >= 85:
            badge, stars = "excellent", 3
        elif score >= 70:
            badge, stars = "good", 2
        elif score >= 55:
            badge, stars = "ok", 1
        else:
            badge, stars = "hidden", 0
            visible = False
            if not reason_hidden:
                reason_hidden = f"Low score ({score}/100)"
        
        # Win rates
        wr_total = (stats['wins'] / total_trades * 100) if total_trades > 0 else 0
        wr_recent = monitor.get_win_rate(name, window=20)
        freq_1h = len(self.signal_timestamps.get(name, []))
        
        # Recommendation
        recommendation = self._get_recommendation(name, score, badge, regime)
        
        return {
            "strategy_name": name,
            "score": score,
            "badge": badge,
            "badge_stars": stars,
            "rank": 0,  # Calculado depois
            "criteria_breakdown": {
                "edge": round(edge, 1),
                "consistency": round(consistency, 1),
                "regime_fit": round(regime_fit, 1),
                "recent_perf": round(recent_perf, 1),
                "frequency": round(frequency, 1),
            },
            "metrics": {
                "expected_wr": round(wr_total, 1),
                "recent_wr": round(wr_recent, 1),
                "frequency_1h": freq_1h,
                "expectation_per_trade": round(expectation, 2),
            },
            "total_trades": total_trades,
            "visible": visible,
            "reason_hidden": reason_hidden,
            "recommendation": recommendation,
        }

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    #  5 CRITÉRIOS DE PONTUAÇÃO
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    def _calc_edge(self, stats: Dict, total_trades: int) -> float:
        """
        EDGE (0-30 pontos)
        Expectativa matemática normalizada.
        
        Em opções binárias (payout ~85%):
          Expectation = (WR * payout) - ((1 - WR) * 1.0)
          Se WR=60%, E = (0.60 * 0.85) - (0.40 * 1.0) = 0.51 - 0.40 = 0.11
          Normalizado: 0.11 mapeado para 0-30
        """
        if total_trades < 5:
            return 0.0
        
        wr = stats['wins'] / total_trades  # 0.0 a 1.0
        payout = 0.85  # Payout típico da Deriv
        
        expectation = (wr * payout) - ((1 - wr) * 1.0)
        # Range teórico: -1.0 a +0.85
        # Para 30pts, normalizamos: -1.0 → 0, 0.0 → 15, 0.85 → 30
        
        if expectation <= 0:
            # Negativa: 0-5 pontos (proporcional, até 0%)
            normalized = max(0, (expectation + 1.0) / 1.0 * 5)
        else:
            # Positiva: 15-30 pontos
            normalized = 15 + (expectation / 0.85) * 15
        
        return min(30.0, max(0.0, normalized))

    def _calc_consistency(self, history: List[int]) -> float:
        """
        CONSISTÊNCIA (0-25 pontos)
        Coeficiente de variação inverso dos últimos 30 trades.
        
        Quanto mais consistente (baixo CV), mais pontos.
        Avalia se os resultados são uniformes ou erráticos.
        """
        window = history[-30:]  # Últimos 30 trades
        
        if len(window) < 5:
            return 0.0
        
        # Calcular usando "streaks" — sequências de wins/losses
        # Quanto mais uniformes, melhor
        wins = sum(window)
        n = len(window)
        wr = wins / n
        
        if wr == 0 or wr == 1:
            # 100% ou 0% — extremos
            return 25.0 if wr == 1 else 0.0
        
        # Método: Avaliar variância das diferenças entre trades
        # Slide window de 5 trades, ver a variação do WR
        sub_wrs = []
        step = max(1, len(window) // 5)
        for i in range(0, len(window) - step + 1, step):
            sub = window[i:i+step]
            if sub:
                sub_wrs.append(sum(sub) / len(sub))
        
        if len(sub_wrs) < 2:
            return 12.0  # Dado insuficiente, score neutro
        
        # Coeficiente de variação
        mean_wr = sum(sub_wrs) / len(sub_wrs)
        if mean_wr == 0:
            return 0.0
        
        variance = sum((wr_i - mean_wr) ** 2 for wr_i in sub_wrs) / len(sub_wrs)
        std_dev = math.sqrt(variance)
        cv = std_dev / mean_wr  # 0 = perfeito, >1 = caótico
        
        # Mapear CV para 0-25: CV=0 → 25, CV≥1 → 0
        score = max(0, 25 * (1 - cv))
        
        return min(25.0, score)

    def _calc_regime_fit(self, strategy_name: str, regime: Dict) -> float:
        """
        ADEQUAÇÃO AO REGIME (0-25 pontos)
        
        Compara regime atual com regime ideal da estratégia.
        - Match perfeito (micro + macro): 25pts
        - Match parcial (micro OU macro): 10-15pts
        - Mismatch total: 0-5pts
        
        Penalidades por volatilidade extrema.
        """
        # Normalizar o nome (remover prefixos, etc.)
        clean_name = strategy_name.lower().strip()
        
        # Procurar no mapa (match parcial)
        regime_info = None
        for key, value in STRATEGY_REGIME_MAP.items():
            if key in clean_name or clean_name in key:
                regime_info = value
                break
        
        if not regime_info:
            # Estratégia desconhecida — score neutro
            return 12.0
        
        current_micro = regime.get("micro", "RANGING")
        current_macro = regime.get("macro", "MOD_VOL")
        
        ideal_micros = regime_info.get("ideal_micro", [])
        ideal_macros = regime_info.get("ideal_macro", [])
        
        score = 0.0
        
        # Match no Micro (0-15pts)
        if current_micro in ideal_micros:
            score += 15.0
        elif current_micro == "TRANSITION":
            score += 5.0  # Zona cinza, score parcial
        
        # Match no Macro (0-10pts)
        if current_macro in ideal_macros:
            score += 10.0
        
        # Penalidade por volatilidade extrema
        atr_pct = regime.get("atr_percentile", 50)
        if atr_pct > 90:  # Volatilidade extrema
            score *= 0.5
        elif atr_pct > 80:
            score *= 0.7
        
        return min(25.0, max(0.0, score))

    def _calc_recent_perf(self, stats: Dict, history: List[int], monitor, name: str) -> float:
        """
        PERFORMANCE RECENTE (0-15 pontos)
        Delta entre WR últimos 20 trades vs WR histórico total.
        
        Se recente > histórico → positivo (melhorando)
        Se recente < histórico → negativo (degradando)
        """
        total = stats['wins'] + stats['losses']
        if total < 10:
            return 0.0
        
        wr_total = (stats['wins'] / total) * 100
        wr_recent = monitor.get_win_rate(name, window=20)
        
        delta = wr_recent - wr_total  # Pode ser -100 a +100
        
        # Se recente é melhor que histórico → bom
        # Delta = +20 → 15pts (máximo)
        # Delta = 0 → 7.5pts (neutro)
        # Delta = -20 → 0pts (degradando)
        
        score = 7.5 + (delta / 20) * 7.5
        
        return min(15.0, max(0.0, score))

    def _calc_frequency(self, strategy_name: str) -> float:
        """
        FREQUÊNCIA (0-5 pontos)
        Sinais na última hora vs target (3-5/hora).
        
        0 sinais → 0pts
        3-5 sinais → 5pts (ideal)
        >10 sinais → 2pts (spam, overtrading)
        """
        timestamps = self.signal_timestamps.get(strategy_name, [])
        cutoff = time.time() - 3600
        recent = [t for t in timestamps if t > cutoff]
        count = len(recent)
        
        if count == 0:
            return 0.0
        elif 3 <= count <= 5:
            return 5.0  # Ideal
        elif count <= 2:
            return count * 1.5  # Abaixo do target
        elif count <= 8:
            return 4.0  # Acima mas aceitável
        else:
            return max(1.0, 5.0 - (count - 8) * 0.5)  # Spam penalty

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    #  UTILIDADES
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    def _calc_expectation(self, stats: Dict) -> float:
        """Calcula expectativa matemática por trade (payout 85%)."""
        total = stats['wins'] + stats['losses']
        if total == 0:
            return 0.0
        wr = stats['wins'] / total
        return (wr * 0.85) - ((1 - wr) * 1.0)

    def _get_recommendation(self, name: str, score: int, badge: str, regime: Dict) -> str:
        """Gera recomendação textual."""
        micro = regime.get("micro", "RANGING")
        
        if badge == "excellent":
            return f"Excellent choice for current {micro.lower()} conditions"
        elif badge == "good":
            return f"Strong performer in current market"
        elif badge == "ok":
            return f"Acceptable, monitor closely"
        else:
            return f"Not recommended for current conditions"

    def get_output(self, regime_data: Dict) -> Dict:
        """
        Retorna o JSON completo no formato da spec para o frontend.
        """
        strategies_visible = []
        strategies_hidden = []
        
        sorted_scores = sorted(self.scores.items(), key=lambda x: x[1]['score'], reverse=True)
        
        for name, data in sorted_scores:
            if data['visible'] and data['score'] >= 55:
                strategies_visible.append({
                    "id": data['rank'],
                    "name": name,
                    "score": data['score'],
                    "badge": data['badge'],
                    "badge_stars": data['badge_stars'],
                    "rank": data['rank'],
                    "criteria_breakdown": data['criteria_breakdown'],
                    "metrics": data['metrics'],
                    "signals_last_hour": data['metrics']['frequency_1h'],
                    "recommendation": data['recommendation'],
                })
            else:
                strategies_hidden.append({
                    "id": data['rank'],
                    "name": name,
                    "score": data['score'],
                    "reason_hidden": data['reason_hidden'],
                })
        
        # Limitar visíveis a 12
        strategies_visible = strategies_visible[:12]
        
        return {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "market_conditions": {
                "regime": regime_data.get("regime_key", "UNKNOWN"),
                "regime_confidence": 0.80,
                "adx": regime_data.get("adx", 0),
                "atr_ratio": regime_data.get("atr_percentile", 0) / 100.0,
                "volatility_state": regime_data.get("macro", "MOD_VOL").replace("_", " ").lower(),
                "recommendation": self._market_recommendation(regime_data),
            },
            "strategies_visible": strategies_visible,
            "strategies_hidden": strategies_hidden,
            "total_visible": len(strategies_visible),
            "total_hidden": len(strategies_hidden),
        }

    def _market_recommendation(self, regime: Dict) -> str:
        """Recomendação geral do mercado."""
        micro = regime.get("micro", "RANGING")
        if micro in ["TRENDING_UP", "TRENDING_DOWN"]:
            return "Trend following strategies favored"
        elif micro == "RANGING":
            return "Mean reversion strategies favored"
        elif micro == "BREAKOUT":
            return "Breakout strategies favored"
        else:
            return "Market in transition — caution advised"

    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    #  PERSISTÊNCIA (Supabase)
    # ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

    def _persist_scores(self, scores: Dict[str, Dict]):
        """Persiste os scores no Supabase via upsert."""
        if not self.db or not self.db.client:
            return
        
        for name, data in scores.items():
            try:
                payload = {
                    "strategy_name": name,
                    "score": data['score'],
                    "badge": data['badge'],
                    "badge_stars": data['badge_stars'],
                    "rank": data['rank'],
                    "edge": data['criteria_breakdown']['edge'],
                    "consistency": data['criteria_breakdown']['consistency'],
                    "regime_fit": data['criteria_breakdown']['regime_fit'],
                    "recent_perf": data['criteria_breakdown']['recent_perf'],
                    "frequency": data['criteria_breakdown']['frequency'],
                    "expected_wr": data['metrics']['expected_wr'],
                    "recent_wr": data['metrics']['recent_wr'],
                    "total_trades": data['total_trades'],
                    "frequency_1h": data['metrics']['frequency_1h'],
                    "expectation_per_trade": data['metrics']['expectation_per_trade'],
                    "recommendation": data['recommendation'],
                    "reason_hidden": data['reason_hidden'],
                    "visible": data['visible'],
                    "last_updated": datetime.utcnow().isoformat(),
                }
                
                self.db.client.table("strategy_scores").upsert(
                    payload, on_conflict="strategy_name"
                ).execute()
                
            except Exception as e:
                logger.error(f"❌ Erro ao persistir score de {name}: {e}")

    def _log_scores(self, scores: Dict[str, Dict]):
        """Log ranking formatado no terminal."""
        sorted_scores = sorted(scores.items(), key=lambda x: x[1]['score'], reverse=True)
        
        parts = []
        for name, data in sorted_scores[:5]:
            stars = "⭐" * data['badge_stars'] if data['badge_stars'] > 0 else "🚫"
            parts.append(f"{name}: {data['score']}pts {stars}")
        
        if parts:
            logger.info(f"[SCORING 🏆] " + " | ".join(parts))
        
        # Alerta especial: todos abaixo de 55
        visible_count = sum(1 for _, d in scores.items() if d['visible'] and d['score'] >= 55)
        if visible_count == 0 and len(scores) > 0:
            logger.warning("⚠️ [ALERTA] NENHUMA estratégia acima de 55pts — condições instáveis!")
    
    def should_dispatch(self, strategy_name: str) -> bool:
        """
        Verifica se uma estratégia deve ter seu sinal despachado.
        Baseado no score (≥ 55) + visibilidade.
        """
        data = self.scores.get(strategy_name)
        if not data:
            return False
        return data['visible'] and data['score'] >= 55

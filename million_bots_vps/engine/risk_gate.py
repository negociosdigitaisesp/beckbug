"""
Risk Gate - Circuit Breaker e Validação de Sinais
Último checkpoint antes de enviar sinal ao Supabase
"""
import logging
import time
from typing import Dict, Tuple, Optional

logger = logging.getLogger(__name__)


class RiskGate:
    """
    Último checkpoint antes de enviar sinal ao cliente.
    Se o Risk Gate bloqueia, o sinal MORRE aqui.
    
    Proteções:
    - Circuit Breaker (3 losses seguidos = pausa 3min)
    - Stop Loss diário
    - Take Profit diário
    - Rate limit (máx 20 trades/hora)
    - Confidence mínima (65)
    """
    
    def __init__(self, config: Optional[Dict] = None):
        """
        config: dict com stop_loss, take_profit, etc.
        Se None, usa valores padrão
        """
        self.config = config or {
            'stop_loss': 50.0,      # $50 loss diário
            'take_profit': 50.0,    # $50 profit diário
            'min_confidence': 65,
            'max_trades_hour': 20,
            'circuit_breaker_losses': 3,
            'circuit_breaker_cooldown': 180,  # 3 minutos
        }
        
        # Estado interno
        self.consecutive_losses = 0
        self.daily_pnl = 0.0
        self.cooldown_until = 0
        self.trades_this_hour = 0
        self.last_hour_reset = time.time()
        
        # Histórico de trades (para análise)
        self.trades_today = []
    
    def can_trade(self, signal: Dict) -> Tuple[bool, str]:
        """
        Valida se o sinal pode ser executado.
        
        Returns:
            (approved: bool, reason: str)
        """
        # Reset contador de trades/hora se passou 1 hora
        if time.time() - self.last_hour_reset > 3600:
            self.trades_this_hour = 0
            self.last_hour_reset = time.time()
        
        # 1. Cooldown ativo (Circuit Breaker)?
        if time.time() < self.cooldown_until:
            remaining = int(self.cooldown_until - time.time())
            return False, f"COOLDOWN_ACTIVE ({remaining}s remaining)"
        
        # 2. Stop Loss diário atingido?
        if self.daily_pnl <= -self.config['stop_loss']:
            return False, f"DAILY_STOP_LOSS (PnL: ${self.daily_pnl:.2f})"
        
        # 3. Take Profit diário atingido?
        if self.daily_pnl >= self.config['take_profit']:
            return False, f"DAILY_TARGET_HIT (PnL: ${self.daily_pnl:.2f})"
        
        # 4. Circuit Breaker: N losses seguidos → pausa
        if self.consecutive_losses >= self.config['circuit_breaker_losses']:
            self.cooldown_until = time.time() + self.config['circuit_breaker_cooldown']
            self.consecutive_losses = 0  # Reset após ativar
            logger.warning(
                f"Circuit Breaker ACTIVATED - {self.config['circuit_breaker_losses']} consecutive losses. "
                f"Cooldown: {self.config['circuit_breaker_cooldown']}s"
            )
            return False, "CIRCUIT_BREAKER_ACTIVATED"
        
        # 5. Rate limit: máximo N trades/hora
        if self.trades_this_hour >= self.config['max_trades_hour']:
            return False, f"RATE_LIMIT ({self.trades_this_hour}/{self.config['max_trades_hour']} trades this hour)"
        
        # 6. Confidence mínima
        if signal.get('confidence', 0) < self.config['min_confidence']:
            return False, f"LOW_CONFIDENCE ({signal.get('confidence', 0)} < {self.config['min_confidence']})"
        
        # Tudo OK!
        return True, "APPROVED"
    
    def on_trade_result(self, won: bool, amount: float):
        """
        Atualiza estado após resultado de um trade.
        
        Args:
            won: True se ganhou, False se perdeu
            amount: valor do stake (positivo)
        """
        if won:
            # Win: payout ~80-95% dependendo do ativo
            payout = amount * 0.85  # Média conservadora
            self.daily_pnl += payout
            self.consecutive_losses = 0
            logger.info(f"Trade WON: +${payout:.2f} | Daily PnL: ${self.daily_pnl:.2f}")
        else:
            # Loss: perde o stake
            self.daily_pnl -= amount
            self.consecutive_losses += 1
            logger.info(
                f"Trade LOST: -${amount:.2f} | Daily PnL: ${self.daily_pnl:.2f} | "
                f"Consecutive losses: {self.consecutive_losses}"
            )
        
        self.trades_this_hour += 1
        self.trades_today.append({
            'timestamp': time.time(),
            'won': won,
            'amount': amount,
            'pnl': self.daily_pnl
        })
    
    def reset_daily(self):
        """Reset contadores diários (chamar à meia-noite UTC)"""
        logger.info(f"Daily reset - Final PnL: ${self.daily_pnl:.2f} | Trades: {len(self.trades_today)}")
        self.daily_pnl = 0.0
        self.consecutive_losses = 0
        self.trades_today = []
    
    def get_stats(self) -> Dict:
        """Retorna estatísticas atuais"""
        wins = sum(1 for t in self.trades_today if t['won'])
        losses = len(self.trades_today) - wins
        win_rate = (wins / len(self.trades_today) * 100) if self.trades_today else 0
        
        return {
            'daily_pnl': self.daily_pnl,
            'trades_today': len(self.trades_today),
            'wins': wins,
            'losses': losses,
            'win_rate': win_rate,
            'consecutive_losses': self.consecutive_losses,
            'trades_this_hour': self.trades_this_hour,
            'in_cooldown': time.time() < self.cooldown_until,
        }

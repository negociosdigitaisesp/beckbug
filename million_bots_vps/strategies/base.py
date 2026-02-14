"""
Base Strategy - Classe abstrata para todas as estratégias
"""
from abc import ABC, abstractmethod
from typing import Optional, Dict
import pandas as pd


class BaseStrategy(ABC):
    """
    Classe base para todas as estratégias.
    Cada estratégia DEVE implementar:
    - name: nome único
    - generate_signal(df): retorna sinal ou None
    """
    
    name: str = "base"
    
    @abstractmethod
    def generate_signal(self, df: pd.DataFrame) -> Optional[Dict]:
        """
        Analisa o DataFrame e retorna sinal ou None.
        
        Retorno quando há sinal:
        {
            "direction": "CALL" ou "PUT",
            "strategy": self.name,
            "confidence": int 0-100,
            "expiry_seconds": int (duração sugerida do contrato),
            "reason": str (descrição curta para log/debug),
        }
        
        Retorno quando NÃO há sinal:
        None
        """
        pass
    
    def _safe_get(self, df: pd.DataFrame, column: str, index: int = -1):
        """Helper para pegar valor seguro do DataFrame (evita NaN crashes)"""
        try:
            val = df[column].iloc[index]
            if pd.isna(val):
                return None
            return float(val)
        except (KeyError, IndexError):
            return None

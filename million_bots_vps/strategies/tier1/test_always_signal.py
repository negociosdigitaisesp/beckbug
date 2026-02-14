"""
Estratégia de TESTE - Always Signal
Gera um sinal a cada candle (alternando CALL/PUT) para testar o pipeline.
"""
import pandas as pd

class TestAlwaysSignal:
    name = "TEST_Always_Signal"
    
    def __init__(self):
        self.counter = 0
    
    def generate_signal(self, df):
        """
        Gera sinal em TODOS os candles (quando dados válidos).
        Alterna entre CALL e PUT para simular estratégia real.
        """
        # Verifica se há dados suficientes
        if len(df) < 30:
            return None
        
        # Verifica se último candle tem dados válidos
        last = df.iloc[-1]
        if pd.isna(last['close']) or pd.isna(last['open']):
            return None
        
        # Alterna entre CALL e PUT
        self.counter += 1
        direction = "CALL" if self.counter % 2 == 0 else "PUT"
        
        return {
            "direction": direction,
            "confidence": 99,  # Confiança máxima para teste
            "strategy": self.name,
            "reason": f"TEST MODE - Candle #{self.counter}",
            "expiry_seconds": 60
        }

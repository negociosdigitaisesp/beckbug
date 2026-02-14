"""
CandleStore - Rolling DataFrame com indicadores técnicos
"""
import logging
from typing import Dict, List, Optional, Any
import pandas as pd
import pandas_ta as ta

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import CANDLE_HISTORY_COUNT, INDICATORS

logger = logging.getLogger(__name__)


class CandleStore:
    """
    Armazena candles em rolling DataFrames (100 candles por ativo)
    Calcula indicadores técnicos usando pandas-ta
    """

    def __init__(self):
        self.dataframes: Dict[str, pd.DataFrame] = {}
        self.min_candles_for_indicators = 30  # Mínimo para calcular indicadores

    def init_from_history(self, asset: str, candles_list: List[Dict[str, Any]]):
        """
        Inicializa DataFrame com histórico de candles
        """
        if not candles_list:
            logger.warning(
                f"Lista de candles vazia",
                extra={'asset': asset, 'component': 'CandleStore'}
            )
            return

        # Criar DataFrame
        df = pd.DataFrame(candles_list)
        
        # Garantir colunas corretas
        df = df[['epoch', 'open', 'high', 'low', 'close']]
        
        # Converter epoch para datetime (index)
        df['timestamp'] = pd.to_datetime(df['epoch'], unit='s')
        df.set_index('timestamp', inplace=True)
        
        # Ordenar por timestamp
        df.sort_index(inplace=True)
        
        # Remover duplicatas (manter último)
        df = df[~df.index.duplicated(keep='last')]
        
        # Limitar ao tamanho máximo
        if len(df) > CANDLE_HISTORY_COUNT:
            df = df.tail(CANDLE_HISTORY_COUNT)
        
        self.dataframes[asset] = df
        
        logger.info(
            f"DataFrame inicializado com {len(df)} candles",
            extra={'asset': asset, 'component': 'CandleStore'}
        )

    def add_candle(self, asset: str, candle_data: Dict[str, Any]):
        """
        Adiciona candle novo ao DataFrame (rolling window)
        Remove o mais antigo se exceder limite
        """
        if asset not in self.dataframes:
            logger.warning(
                f"DataFrame não inicializado. Use init_from_history primeiro.",
                extra={'asset': asset, 'component': 'CandleStore'}
            )
            return

        df = self.dataframes[asset]
        
        # Criar nova linha
        timestamp = pd.to_datetime(candle_data['epoch'], unit='s')
        
        # Verificar se já existe (evitar duplicatas)
        if timestamp in df.index:
            # Atualizar candle existente (pode ser update do mesmo minuto)
            df.loc[timestamp] = [
                candle_data['epoch'],
                candle_data['open'],
                candle_data['high'],
                candle_data['low'],
                candle_data['close']
            ]
            return
        
        # Adicionar nova linha
        new_row = pd.DataFrame([{
            'epoch': candle_data['epoch'],
            'open': candle_data['open'],
            'high': candle_data['high'],
            'low': candle_data['low'],
            'close': candle_data['close']
        }], index=[timestamp])
        
        df = pd.concat([df, new_row])
        
        # Manter apenas últimos N candles (rolling)
        if len(df) > CANDLE_HISTORY_COUNT:
            df = df.tail(CANDLE_HISTORY_COUNT)
        
        self.dataframes[asset] = df

    def calculate_indicators(self, asset: str):
        """
        Calcula TODOS os indicadores técnicos usando pandas-ta
        """
        if asset not in self.dataframes:
            return

        df = self.dataframes[asset].copy()
        
        if len(df) < self.min_candles_for_indicators:
            return

        try:
            # CRÍTICO: Remover duplicatas antes de calcular indicadores
            # pandas-ta falha com índices duplicados
            df = df[~df.index.duplicated(keep='last')]
            
            # EMA 8 e 21
            df.ta.ema(length=8, append=True)
            df.ta.ema(length=21, append=True)
            
            # RSI 14
            df.ta.rsi(length=14, append=True)
            
            # ATR 14
            df.ta.atr(length=14, append=True)
            
            # ADX 14
            df.ta.adx(length=14, append=True)
            
            # Bollinger Bands (20, 2.0)
            df.ta.bbands(length=20, std=2.0, append=True)
            
            # Bollinger Bands Tight (20, 1.5) - usar append=False para evitar conflito
            bbands_tight = df.ta.bbands(length=20, std=1.5, append=False)
            if bbands_tight is not None and not bbands_tight.empty:
                # Renomear colunas para evitar conflito
                bbands_tight.columns = [
                    'BBL_20_1.5', 'BBM_20_1.5', 'BBU_20_1.5', 
                    'BBB_20_1.5', 'BBP_20_1.5'
                ]
                # Garantir que os índices estão alinhados
                for col in bbands_tight.columns:
                    if col not in df.columns:
                        df[col] = bbands_tight[col]
            
            # MACD (12, 26, 9)
            df.ta.macd(fast=12, slow=26, signal=9, append=True)
            
            # Stochastic (5, 3, 3)
            df.ta.stoch(k=5, d=3, smooth_k=3, append=True)
            
            # --- Indicadores customizados ---
            
            # BB Width (volatilidade)
            if 'BBU_20_2.0' in df.columns and 'BBL_20_2.0' in df.columns and 'BBM_20_2.0' in df.columns:
                df['bb_width'] = (df['BBU_20_2.0'] - df['BBL_20_2.0']) / df['BBM_20_2.0']
                
                # BB Width percentile (rolling 100)
                df['bb_width_percentile'] = df['bb_width'].rank(pct=True) * 100
            
            # ATR percentile (rolling 100)
            if 'ATRr_14' in df.columns:
                df['atr_percentile'] = df['ATRr_14'].rank(pct=True) * 100
            
            # EMA Slope (tendência)
            if 'EMA_8' in df.columns and 'EMA_21' in df.columns:
                df['ema_slope'] = (df['EMA_8'] - df['EMA_21']) / df['EMA_21'] * 100
            
            # Atualizar DataFrame
            self.dataframes[asset] = df
            
        except Exception as e:
            logger.error(
                f"Erro ao calcular indicadores: {e}",
                extra={'asset': asset, 'component': 'CandleStore'}
            )

    def get_dataframe(self, asset: str) -> Optional[pd.DataFrame]:
        """Retorna DataFrame completo com indicadores"""
        return self.dataframes.get(asset)

    def is_ready(self, asset: str) -> bool:
        """
        Verifica se tem candles suficientes para calcular indicadores
        """
        if asset not in self.dataframes:
            return False
        
        df = self.dataframes[asset]
        return len(df) >= self.min_candles_for_indicators

    def get_latest_candle(self, asset: str) -> Optional[pd.Series]:
        """Retorna o último candle com indicadores"""
        df = self.get_dataframe(asset)
        if df is None or len(df) == 0:
            return None
        
        return df.iloc[-1]

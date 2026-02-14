"""
Supabase Dispatcher - Envia sinais aprovados para o banco
"""
import logging
import os
from typing import Dict, Optional
from datetime import datetime, timedelta
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

logger = logging.getLogger(__name__)

# Flag para verificar se Supabase está disponível
SUPABASE_AVAILABLE = False

try:
    from supabase import create_client, Client
    SUPABASE_AVAILABLE = True
except ImportError:
    logger.warning("supabase-py not installed. Install with: pip install supabase")


class SupabaseDispatcher:
    """
    Envia sinais aprovados para a tabela active_signals do Supabase.
    Front-end escuta essa tabela via Realtime e executa os trades.
    """
    
    def __init__(self):
        """Inicializa conexão com Supabase"""
        self.client: Optional[Client] = None
        
        if not SUPABASE_AVAILABLE:
            logger.error("Supabase library not available - signals will NOT be dispatched!")
            return
        
        # Pegar credenciais do .env
        supabase_url = os.getenv('SUPABASE_URL')
        supabase_key = os.getenv('SUPABASE_SERVICE_ROLE_KEY')
        
        if not supabase_url or not supabase_key:
            logger.error(
                "Supabase credentials not found in .env file! "
                "Set SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY"
            )
            return
        
        try:
            self.client = create_client(supabase_url, supabase_key)
            logger.info("✅ Supabase connection initialized")
        except Exception as e:
            logger.error(f"Failed to initialize Supabase client: {e}")
            self.client = None
    
    async def dispatch_signal(self, signal: Dict) -> bool:
        """
        Envia sinal para Supabase.
        
        Args:
            signal: dict com asset, strategy, direction, confidence, etc.
        
        Returns:
            True se sucesso, False se falhou
        """
        if not self.client:
            logger.error("Supabase client not initialized - cannot dispatch signal")
            return False
        
        try:
            # Preparar payload (SEM ttl_at - tabela simplificada)
            payload = {
                'asset': signal.get('asset'),
                'strategy': signal.get('strategy'),
                'direction': signal.get('direction'),
                'confidence': signal.get('confidence'),
                'allocation': signal.get('allocation', 100),
                'regime': signal.get('regime'),
                'expiry_seconds': signal.get('expiry_seconds', 60),
            }
            
            # Insert no Supabase
            result = self.client.table('active_signals').insert(payload).execute()
            
            logger.info(
                f"📤 Signal dispatched to Supabase: {signal['asset']} {signal['direction']} "
                f"via {signal['strategy']} (conf: {signal['confidence']})"
            )
            
            return True
            
        except Exception as e:
            logger.error(f"Failed to dispatch signal to Supabase: {e}", exc_info=True)
            return False
    
    async def cleanup_expired_signals(self):
        """
        Remove sinais antigos (mais de 5 minutos).
        Deve ser chamado periodicamente (ex: a cada 2 minutos)
        """
        if not self.client:
            return
        
        try:
            # Deletar sinais com mais de 5 minutos
            cutoff_time = (datetime.utcnow() - timedelta(minutes=5)).isoformat()
            
            result = self.client.table('active_signals')\
                .delete()\
                .lt('created_at', cutoff_time)\
                .execute()
            
            if result.data:
                logger.info(f"🗑️  Cleaned up {len(result.data)} expired signals")
                
        except Exception as e:
            logger.error(f"Failed to cleanup expired signals: {e}")
    
    def get_active_signals_count(self) -> int:
        """Retorna número de sinais ativos no Supabase"""
        if not self.client:
            return 0
        
        try:
            result = self.client.table('active_signals')\
                .select('id', count='exact')\
                .execute()
            
            return result.count if result.count else 0
            
        except Exception as e:
            logger.error(f"Failed to count active signals: {e}")
            return 0

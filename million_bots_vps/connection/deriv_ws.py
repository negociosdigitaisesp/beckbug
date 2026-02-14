"""
Deriv WebSocket Manager com State Machine e Circuit Breaker
"""
import asyncio
import json
import logging
import time
from typing import Callable, Optional, Dict, Any
import websockets
from websockets.exceptions import ConnectionClosed, WebSocketException

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import (
    DERIV_WS_URL,
    DERIV_APP_ID,
    CANDLE_GRANULARITY,
    CANDLE_HISTORY_COUNT,
    HEARTBEAT_INTERVAL,
    RECONNECT_MAX_RETRIES,
    RECONNECT_BASE_DELAY,
    RECONNECT_MAX_DELAY,
    ConnectionState,
    CIRCUIT_BREAKER_FAILURES,
    CIRCUIT_BREAKER_WINDOW,
    CIRCUIT_BREAKER_COOLDOWN,
)

logger = logging.getLogger(__name__)


class DerivWebSocket:
    """
    WebSocket manager resiliente para Deriv API
    - State machine de conexão
    - Exponential backoff reconnection
    - Circuit breaker
    - Heartbeat automático
    """

    def __init__(self, on_candle_callback: Callable):
        self.ws: Optional[websockets.WebSocketClientProtocol] = None
        self.state = ConnectionState.DISCONNECTED
        self.on_candle_callback = on_candle_callback
        
        # Subscriptions tracking
        self.subscriptions: Dict[str, str] = {}  # {asset: subscription_id}
        
        # Reconnection tracking
        self.reconnect_attempts = 0
        self.failure_timestamps = []
        
        # Tasks
        self.heartbeat_task: Optional[asyncio.Task] = None
        self.receive_task: Optional[asyncio.Task] = None
        
        # Circuit breaker
        self.circuit_open_until: Optional[float] = None

    async def connect(self) -> bool:
        """Conecta ao WebSocket da Deriv"""
        if self.state == ConnectionState.CIRCUIT_OPEN:
            if time.time() < self.circuit_open_until:
                remaining = int(self.circuit_open_until - time.time())
                logger.warning(
                    f"Circuit breaker OPEN. Aguardando {remaining}s",
                    extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
                )
                return False
            else:
                # Reset circuit breaker
                logger.info(
                    "Circuit breaker CLOSED. Tentando reconectar...",
                    extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
                )
                self.state = ConnectionState.DISCONNECTED
                self.failure_timestamps.clear()

        self.state = ConnectionState.CONNECTING
        
        try:
            url = f"{DERIV_WS_URL}?app_id={DERIV_APP_ID}"
            logger.info(
                f"Conectando a {DERIV_WS_URL}...",
                extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
            )
            
            self.ws = await websockets.connect(url, ping_interval=None)
            self.state = ConnectionState.CONNECTED
            
            logger.info(
                "✅ Conectado com sucesso!",
                extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
            )
            
            # Reset reconnection counter
            self.reconnect_attempts = 0
            
            # Start heartbeat
            self.heartbeat_task = asyncio.create_task(self._heartbeat_loop())
            
            # Start message receiver
            self.receive_task = asyncio.create_task(self._receive_loop())
            
            return True
            
        except Exception as e:
            logger.error(
                f"Erro ao conectar: {e}",
                extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
            )
            self.state = ConnectionState.DISCONNECTED
            self._record_failure()
            return False

    async def subscribe_candles(self, asset: str) -> bool:
        """
        Subscreve candles de 1 minuto para um ativo
        Usa ticks_history com subscribe:1 para receber histórico + stream
        """
        if self.state not in [ConnectionState.CONNECTED, ConnectionState.STREAMING]:
            logger.warning(
                f"Não conectado. State: {self.state}",
                extra={'asset': asset, 'component': 'WebSocket'}
            )
            return False

        try:
            request = {
                "ticks_history": asset,
                "style": "candles",
                "granularity": CANDLE_GRANULARITY,
                "count": CANDLE_HISTORY_COUNT,
                "end": "latest",
                "subscribe": 1
            }
            
            logger.info(
                f"Subscrevendo candles (1min, {CANDLE_HISTORY_COUNT} históricos)...",
                extra={'asset': asset, 'component': 'WebSocket'}
            )
            
            await self.ws.send(json.dumps(request))
            self.state = ConnectionState.SUBSCRIBING
            
            return True
            
        except Exception as e:
            logger.error(
                f"Erro ao subscrever: {e}",
                extra={'asset': asset, 'component': 'WebSocket'}
            )
            return False

    async def _receive_loop(self):
        """Loop de recebimento de mensagens"""
        try:
            async for message in self.ws:
                try:
                    data = json.loads(message)
                    await self._handle_message(data)
                except json.JSONDecodeError as e:
                    logger.error(
                        f"JSON inválido: {e}",
                        extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
                    )
                except Exception as e:
                    logger.error(
                        f"Erro ao processar mensagem: {e}",
                        extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
                    )
        except ConnectionClosed:
            logger.warning(
                "Conexão fechada pelo servidor",
                extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
            )
            await self._reconnect()
        except Exception as e:
            logger.error(
                f"Erro no receive loop: {e}",
                extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
            )
            await self._reconnect()

    async def _handle_message(self, data: Dict[str, Any]):
        """Router de mensagens por msg_type"""
        msg_type = data.get('msg_type')
        
        # Ping/Pong
        if msg_type == 'ping':
            return  # Pong recebido
        
        # Histórico de candles (primeira resposta)
        if msg_type == 'candles':
            await self._on_candles_history(data)
            return
        
        # Candle novo (streaming)
        if msg_type == 'ohlc':
            await self._on_candle_stream(data)
            return
        
        # Erro
        if 'error' in data:
            logger.error(
                f"Erro da API: {data['error'].get('message', 'Unknown')}",
                extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
            )
            return
        
        # Outras mensagens (debug)
        logger.debug(
            f"Mensagem não tratada: {msg_type}",
            extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
        )

    async def _on_candles_history(self, data: Dict[str, Any]):
        """Processa histórico de candles (primeira resposta)"""
        try:
            candles_raw = data.get('candles', [])
            subscription = data.get('subscription', {})
            subscription_id = subscription.get('id')
            
            # Extrair asset do echo_req
            echo_req = data.get('echo_req', {})
            asset = echo_req.get('ticks_history', 'UNKNOWN')
            
            # Salvar subscription_id
            if subscription_id:
                self.subscriptions[asset] = subscription_id
            
            # Validar e converter candles
            candles = []
            for c in candles_raw:
                try:
                    candle = self._validate_candle(c)
                    if candle:
                        candles.append(candle)
                except Exception as e:
                    logger.warning(
                        f"Candle inválido ignorado: {e}",
                        extra={'asset': asset, 'component': 'WebSocket'}
                    )
            
            logger.info(
                f"✅ Histórico recebido: {len(candles)} candles válidos",
                extra={'asset': asset, 'component': 'WebSocket'}
            )
            
            # Callback com histórico
            await self.on_candle_callback(asset, candles, is_history=True)
            
            # Mudar state para STREAMING
            self.state = ConnectionState.STREAMING
            
        except Exception as e:
            logger.error(
                f"Erro ao processar histórico: {e}",
                extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
            )

    async def _on_candle_stream(self, data: Dict[str, Any]):
        """Processa candle novo (streaming)"""
        try:
            ohlc_raw = data.get('ohlc', {})
            
            # Extrair asset do subscription_id
            subscription = data.get('subscription', {})
            subscription_id = subscription.get('id')
            
            # Encontrar asset pelo subscription_id
            asset = None
            for a, sid in self.subscriptions.items():
                if sid == subscription_id:
                    asset = a
                    break
            
            if not asset:
                logger.warning(
                    f"Asset não encontrado para subscription {subscription_id}",
                    extra={'asset': 'UNKNOWN', 'component': 'WebSocket'}
                )
                return
            
            # Validar candle
            candle = self._validate_candle(ohlc_raw)
            if not candle:
                return
            
            # Callback com candle novo
            await self.on_candle_callback(asset, candle, is_history=False)
            
        except Exception as e:
            logger.error(
                f"Erro ao processar candle stream: {e}",
                extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
            )

    def _validate_candle(self, candle_raw: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Valida e converte candle da Deriv
        Retorna None se inválido
        """
        try:
            # Converter strings para números
            epoch = int(candle_raw.get('epoch', candle_raw.get('open_time', 0)))
            open_price = float(candle_raw.get('open', 0))
            high = float(candle_raw.get('high', 0))
            low = float(candle_raw.get('low', 0))
            close = float(candle_raw.get('close', 0))
            
            # Validações
            if epoch == 0:
                return None
            
            if open_price <= 0 or high <= 0 or low <= 0 or close <= 0:
                return None
            
            if high < low:
                return None
            
            if high < open_price or high < close:
                return None
            
            if low > open_price or low > close:
                return None
            
            return {
                'epoch': epoch,
                'open': open_price,
                'high': high,
                'low': low,
                'close': close
            }
            
        except (ValueError, TypeError) as e:
            logger.warning(f"Erro ao validar candle: {e}")
            return None

    async def _heartbeat_loop(self):
        """Envia ping a cada 30s"""
        while self.state in [ConnectionState.CONNECTED, ConnectionState.SUBSCRIBING, ConnectionState.STREAMING]:
            try:
                await asyncio.sleep(HEARTBEAT_INTERVAL)
                
                if self.ws and not self.ws.closed:
                    await self.ws.send(json.dumps({"ping": 1}))
                    logger.debug(
                        "Ping enviado",
                        extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
                    )
                    
            except Exception as e:
                logger.error(
                    f"Erro no heartbeat: {e}",
                    extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
                )
                break

    async def _reconnect(self):
        """Reconecta com exponential backoff"""
        self.state = ConnectionState.RECONNECTING
        
        while self.reconnect_attempts < RECONNECT_MAX_RETRIES:
            self.reconnect_attempts += 1
            
            # Calcular delay com exponential backoff
            delay = min(
                RECONNECT_BASE_DELAY * (2 ** (self.reconnect_attempts - 1)),
                RECONNECT_MAX_DELAY
            )
            
            logger.info(
                f"Tentativa {self.reconnect_attempts}/{RECONNECT_MAX_RETRIES} em {delay}s...",
                extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
            )
            
            await asyncio.sleep(delay)
            
            success = await self.connect()
            if success:
                # Re-subscrever todos os ativos
                for asset in list(self.subscriptions.keys()):
                    await self.subscribe_candles(asset)
                return
        
        # Máximo de tentativas atingido
        logger.error(
            f"Máximo de tentativas ({RECONNECT_MAX_RETRIES}) atingido",
            extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
        )
        self._record_failure()

    def _record_failure(self):
        """Registra falha para circuit breaker"""
        now = time.time()
        self.failure_timestamps.append(now)
        
        # Remover falhas antigas (fora da janela)
        self.failure_timestamps = [
            ts for ts in self.failure_timestamps
            if now - ts < CIRCUIT_BREAKER_WINDOW
        ]
        
        # Verificar se deve abrir circuit breaker
        if len(self.failure_timestamps) >= CIRCUIT_BREAKER_FAILURES:
            self.state = ConnectionState.CIRCUIT_OPEN
            self.circuit_open_until = now + CIRCUIT_BREAKER_COOLDOWN
            
            logger.error(
                f"🔴 CIRCUIT BREAKER OPEN! {CIRCUIT_BREAKER_FAILURES} falhas em {CIRCUIT_BREAKER_WINDOW}s. "
                f"Pausando por {CIRCUIT_BREAKER_COOLDOWN}s",
                extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
            )

    async def disconnect(self):
        """Desconecta e limpa recursos"""
        logger.info(
            "Desconectando...",
            extra={'asset': 'SYSTEM', 'component': 'WebSocket'}
        )
        
        # Cancelar tasks
        if self.heartbeat_task:
            self.heartbeat_task.cancel()
        if self.receive_task:
            self.receive_task.cancel()
        
        # Forget all subscriptions
        if self.ws and not self.ws.closed:
            try:
                await self.ws.send(json.dumps({"forget_all": "ticks"}))
            except:
                pass
        
        # Fechar WebSocket
        if self.ws:
            await self.ws.close()
        
        self.state = ConnectionState.DISCONNECTED
        self.subscriptions.clear()

    async def run_forever(self):
        """Mantém o bot rodando indefinidamente"""
        while True:
            if self.state == ConnectionState.CIRCUIT_OPEN:
                # Aguardar circuit breaker
                await asyncio.sleep(10)
                await self.connect()
            elif self.state == ConnectionState.DISCONNECTED:
                await self.connect()
            
            await asyncio.sleep(1)

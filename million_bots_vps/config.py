"""
Million Bots VPS - Configurações Centrais
"""

# Deriv WebSocket
DERIV_WS_URL = "wss://ws.derivws.com/websockets/v3"
DERIV_APP_ID = 1089  # App ID público para testes (trocar em prod)

# Ativos para monitorar (Synthetic Indices com candles 1min)
ASSETS = ["R_100", "R_75", "1HZ100V"]

# Candles
CANDLE_GRANULARITY = 60  # 1 minuto em segundos
CANDLE_HISTORY_COUNT = 100  # Rolling window

# Conexão
HEARTBEAT_INTERVAL = 30  # segundos
RECONNECT_MAX_RETRIES = 10
RECONNECT_BASE_DELAY = 1  # segundos
RECONNECT_MAX_DELAY = 60  # segundos

# State Machine estados
class ConnectionState:
    DISCONNECTED = "DISCONNECTED"
    CONNECTING = "CONNECTING"
    CONNECTED = "CONNECTED"
    SUBSCRIBING = "SUBSCRIBING"
    STREAMING = "STREAMING"
    RECONNECTING = "RECONNECTING"
    CIRCUIT_OPEN = "CIRCUIT_OPEN"

# Indicadores a calcular
INDICATORS = {
    'ema_8': {'kind': 'ema', 'length': 8},
    'ema_21': {'kind': 'ema', 'length': 21},
    'rsi_14': {'kind': 'rsi', 'length': 14},
    'atr_14': {'kind': 'atr', 'length': 14},
    'adx_14': {'kind': 'adx', 'length': 14},
    'bbands': {'kind': 'bbands', 'length': 20, 'std': 2.0},
    'bbands_tight': {'kind': 'bbands', 'length': 20, 'std': 1.5},
    'macd': {'kind': 'macd', 'fast': 12, 'slow': 26, 'signal': 9},
    'stoch': {'kind': 'stoch', 'k': 5, 'd': 3, 'smooth_k': 3},
}

# Circuit Breaker
CIRCUIT_BREAKER_FAILURES = 5  # Falhas consecutivas
CIRCUIT_BREAKER_WINDOW = 120  # 2 minutos
CIRCUIT_BREAKER_COOLDOWN = 300  # 5 minutos de pausa

# Logging
LOG_FORMAT = "[%(asctime)s] [%(asset)s] [%(component)s] %(message)s"
LOG_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

-- Million Bots VPS - Supabase Schema
-- Tabela de sinais ativos para o front-end consumir

CREATE TABLE IF NOT EXISTS active_signals (
    id BIGSERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    asset TEXT NOT NULL,
    strategy TEXT NOT NULL,
    direction TEXT NOT NULL CHECK (direction IN ('CALL', 'PUT')),
    confidence SMALLINT NOT NULL CHECK (confidence BETWEEN 0 AND 100),
    allocation SMALLINT NOT NULL DEFAULT 100,
    regime TEXT NOT NULL,
    expiry_seconds SMALLINT DEFAULT 60,
    ttl_at TIMESTAMPTZ DEFAULT (NOW() + INTERVAL '2 minutes')
);

-- Index para cleanup eficiente
CREATE INDEX IF NOT EXISTS idx_signals_ttl ON active_signals (ttl_at);

-- Index para queries por ativo
CREATE INDEX IF NOT EXISTS idx_signals_asset ON active_signals (asset, created_at DESC);

-- Habilitar Row Level Security
ALTER TABLE active_signals ENABLE ROW LEVEL SECURITY;

-- Policy: Leitura para usuários autenticados
CREATE POLICY IF NOT EXISTS "read_signals" ON active_signals 
    FOR SELECT 
    USING (auth.role() = 'authenticated');

-- Policy: Escrita apenas com service_role_key (VPS Python)
-- (não precisa de policy explícita - service_role bypassa RLS)

-- Habilitar Realtime para o front-end escutar
ALTER PUBLICATION supabase_realtime ADD TABLE active_signals;

-- Comentários
COMMENT ON TABLE active_signals IS 'Sinais de trading gerados pelo VPS Python e consumidos pelo front-end';
COMMENT ON COLUMN active_signals.asset IS 'Símbolo do ativo (R_100, R_75, 1HZ100V)';
COMMENT ON COLUMN active_signals.strategy IS 'Nome da estratégia (grind_master, momentum_rider, spike_scalper, breakout_hunter)';
COMMENT ON COLUMN active_signals.direction IS 'Direção do trade (CALL ou PUT)';
COMMENT ON COLUMN active_signals.confidence IS 'Score de confiança 0-100';
COMMENT ON COLUMN active_signals.allocation IS 'Percentual do stake (50, 75, 100)';
COMMENT ON COLUMN active_signals.regime IS 'Regime detectado (ex: MOD_VOL_TRENDING_UP)';
COMMENT ON COLUMN active_signals.expiry_seconds IS 'Duração do contrato em segundos';
COMMENT ON COLUMN active_signals.ttl_at IS 'Timestamp de expiração do sinal (cleanup automático)';

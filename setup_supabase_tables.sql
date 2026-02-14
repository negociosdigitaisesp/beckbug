-- ============================================
-- Million Bots - Supabase Infrastructure Setup
-- ============================================
-- Tabela active_signals: sinais em tempo real
-- Tabela regime_log: histórico de regimes de mercado
-- ============================================

-- 1. Criar tabela active_signals
CREATE TABLE IF NOT EXISTS public.active_signals (
    id BIGSERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ DEFAULT NOW() NOT NULL,
    asset TEXT NOT NULL,
    strategy TEXT NOT NULL,
    direction TEXT NOT NULL CHECK (direction IN ('CALL', 'PUT')),
    confidence SMALLINT NOT NULL CHECK (confidence BETWEEN 0 AND 100),
    allocation SMALLINT NOT NULL DEFAULT 100 CHECK (allocation BETWEEN 0 AND 100),
    regime TEXT NOT NULL,
    expiry_seconds SMALLINT NOT NULL DEFAULT 60,
    extra JSONB DEFAULT '{}'::jsonb
);

-- 2. Index para cleanup automático
CREATE INDEX IF NOT EXISTS idx_signals_created ON public.active_signals (created_at DESC);

-- 3. Habilitar RLS (Row Level Security)
ALTER TABLE public.active_signals ENABLE ROW LEVEL SECURITY;

-- 4. Policy: Clientes autenticados podem LER
DROP POLICY IF EXISTS "Authenticated users can read signals" ON public.active_signals;
CREATE POLICY "Authenticated users can read signals"
ON public.active_signals
FOR SELECT
TO authenticated
USING (true);

-- 5. Habilitar Realtime para active_signals
ALTER PUBLICATION supabase_realtime ADD TABLE public.active_signals;

-- 6. Função de cleanup (limpar sinais > 2 minutos)
CREATE OR REPLACE FUNCTION public.cleanup_old_signals()
RETURNS void
LANGUAGE sql
AS $$
    DELETE FROM public.active_signals
    WHERE created_at < NOW() - INTERVAL '2 minutes';
$$;

-- 7. Criar tabela regime_log (histórico para dashboard)
CREATE TABLE IF NOT EXISTS public.regime_log (
    id BIGSERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ DEFAULT NOW() NOT NULL,
    asset TEXT NOT NULL,
    macro_regime TEXT NOT NULL,
    micro_regime TEXT NOT NULL,
    atr_percentile SMALLINT,
    adx_value REAL,
    active_strategies TEXT[] DEFAULT '{}'
);

-- 8. Indexes para regime_log
CREATE INDEX IF NOT EXISTS idx_regime_log_created ON public.regime_log (created_at DESC);
CREATE INDEX IF NOT EXISTS idx_regime_log_asset ON public.regime_log (asset, created_at DESC);

-- 9. Habilitar RLS para regime_log
ALTER TABLE public.regime_log ENABLE ROW LEVEL SECURITY;

-- 10. Policy: Clientes autenticados podem LER regime_log
DROP POLICY IF EXISTS "Authenticated users can read regime_log" ON public.regime_log;
CREATE POLICY "Authenticated users can read regime_log"
ON public.regime_log
FOR SELECT
TO authenticated
USING (true);

-- 11. Habilitar Realtime para regime_log
ALTER PUBLICATION supabase_realtime ADD TABLE public.regime_log;

-- ============================================
-- Setup completo!
-- ============================================

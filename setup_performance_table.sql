-- Tabela de performance das estratégias (Shadow Mode)
CREATE TABLE IF NOT EXISTS strategy_performance (
    id BIGSERIAL PRIMARY KEY,
    strategy_name TEXT NOT NULL UNIQUE,
    wins INTEGER DEFAULT 0,
    losses INTEGER DEFAULT 0,
    win_rate NUMERIC DEFAULT 0.0,
    total_trades INTEGER DEFAULT 0,
    last_updated TIMESTAMPTZ DEFAULT NOW()
);

-- Index para lookups rápidos
CREATE INDEX IF NOT EXISTS idx_perf_strategy ON strategy_performance (strategy_name);

-- Force enable RLS (optional, good practice)
ALTER TABLE strategy_performance ENABLE ROW LEVEL SECURITY;

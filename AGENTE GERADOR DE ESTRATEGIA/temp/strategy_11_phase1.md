# 📋 FASE 1: GERAÇÃO (IA como Quant Trader) - ESTRATÉGIA #11

## CRIAÇÃO DE ESTRATÉGIA #11 - Bollinger Squeeze Scalp

**Quant Trader Sênior - Perfil: SCALPING (5-8/h)**

---

## DADOS DA MATRIZ
- **ID:** 11
- **Nome:** Bollinger Squeeze Scalp
- **Categoria:** Scalping (Volatility)
- **Frequência alvo:** 8 sinais/hora
- **Win rate alvo:** 64%
- **Tier:** 3 (Aggressive)
- **Regime ideal:** Volatile
- **Asset:** V75
- **PERFIL:** SCALPING (5-8/h)

---

## 1. NOME & DESCRIÇÃO
- **Nome:** Bollinger Band Blast V1.0
- **Descrição:** Explora a explosão de volatilidade no V75. Não espera o "squeeze" perfeito (que é raro), mas opera qualquer expansão rápida das bandas (Bandwidth Expansion) onde o preço fura a banda superior/inferior com momentum. Foca em capturar a *continuação* imediata do breakout, "surfando" a volatilidade alta típica do V75.

---

## 2. INDICADORES (máx 3 - PERFIL SCALPING)
1. **Bollinger Bands(20, 2.0)** — Padrão, mas usado para medir volatilidade relativa.
2. **Bandwidth (BBW)** — (Upper - Lower) / Middle. Usado para detectar expansão.
3. **RSI(7)** — Momentum Filter. Verifica se o breakout tem força real (não exaustão imediata).
4. **Volume/Tick Count** — (Opcional) Confirmação de atividade.

---

## 3. REGRAS DE ENTRADA CALL
Condições (AND):
1. **Breakout:** Preço (Close) fecha ACIMA da Upper Band.
2. **Volatilidade:** BBW está crescendo (BBW atual > BBW anterior).
3. **Momentum:** RSI(7) > 60 (mas < 80 para evitar exaustão imediata).
4. **Gatilho:** Close > Open (Candle Verde de força).
5. **Re-Entry (Tier 3):** Se já estiver fora da banda, permite entrada se High renovar máxima recente.

---

## 4. REGRAS DE ENTRADA PUT
Condições (AND):
1. **Breakout:** Preço (Close) fecha ABAIXO da Lower Band.
2. **Volatilidade:** BBW está crescendo.
3. **Momentum:** RSI(7) < 40 (mas > 20).
4. **Gatilho:** Close < Open (Candle Vermelho de força).
5. **Re-Entry (Tier 3):** Se já estiver fora da banda, permite entrada se Low renovar mínima recente.

---

## 5. EXPIRATION
- **1 minuto (60 segundos)**
- Justificativa: Breakouts de volatilidade em V75 são violentos mas efêmeros. 60s captura o impulso imediato. Qualquer coisa maior risca reversão à média.

---

## 6. FREQUENCY TUNING (PARA ATINGIR 8 SINAIS/HORA)

**Perfil SCALPING (5-8/h):**
- **Dilema:** "Squeeze" clássico gera 1 sinal a cada 2-3 horas.
- **Solução:** **"Band Walking"**.
- A estratégia não opera só o primeiro breakout, mas *qualquer* fechamento forte fora das bandas enquanto o BBW expande.
- Em uma tendência forte (comum no V75), o preço fecha fora das bandas 3-4 vezes seguidas.
- A estratégia tenta pegar todas essas oportunidades (com cooldown curto).
- **Estimativa:** V75 faz "runs" fora da banda ~2x por hora, cada run tem 3-4 candles. Total ~6-8 sinais.

---

## 7. FILTROS POR TIER 3 (AGGRESSIVE)
- **Regime filter:** Nenhum (opera Volatility).
- **Volatility filter:** BBW precisa estar *acima* de uma média móvel curta? Não, apenas *crescendo*.
- **Time filter:** Nenhum.
- **Min confidence:** 0.60 (Bem agressivo para bater 8/h).
- **Nota:** Aceita drawdown maior em troca de frequência. Stop loss (mental) se o preço voltar para dentro das bandas.

---

## 8. CONFIDENCE SCORE (0-100)
```
Base: 50
+20: Breakout inicial (primeiro candle a fechar fora após período dentro)
+15: BBW explodindo (> 10% aumento sobre candle anterior)
+10: RSI não saturado (entre 60-75 no Call)
+5:  Candle sem wick contrário (Marubozu)
-10: RSI extremo (> 80 ou < 20) - risco de reversão
-10: Candle doji ou wick grande de rejeição
-15: BBW estagnado ou contraindo (Fakeout)

Threshold: Executar se score >= 60
```

---

## 9. BACKTESTING MENTAL
- **Win rate em regime ideal (Volatile Breakout):** 65-70%
- **Win rate fora do regime (Choppy/Fakeout):** 40-45%
- **Win rate médio ponderado:** ~59-62% (Tier 3 aceita)
- **Profit factor estimado:** 1.25
- **Max losing streak:** 8 (Fakeouts consecutivos em range largo)
- **Frequência real esperada:** 7-9/h (depende da tolerância a re-entries)

---

## 10. PONTOS FRACOS
1. **Falha quando:** "Bart Simpson Pattern" ou "Fakeout" - preço rompe e volta imediatamente para dentro.
2. **Falha quando:** Volatilidade cai repentinamente.
3. **Mitigação:** Exigir que BBW esteja *aumentando*. Se BBW parar de subir, parar de operar.

---

## 11. JUSTIFICATIVA TÉCNICA
**Edge capturado:** Volatility Clustering & Fat Tails.
O V75 tem caudas gordas na distribuição de retornos. Quando rompe 2 desvios padrão (BB), a probabilidade não é de reversão imediata (como na normal), mas de continuação (feedback loop de volatilidade). O momento de maior edge é quando a banda se "abre" (boca de jacaré), indicando fluxo direcional intenso.

---

## 12. PSEUDOCÓDIGO ESTRUTURADO
```python
class Strategy_11_BollingerSqueezeScalp:
    def __init__(self):
        self.id = 11
        self.name = "Bollinger Squeeze Scalp" # Ou "Blast"
        self.tier = 3
        self.target_frequency = 8
        self.ideal_regime = "Volatile"
        self.asset = "V75"
        
        # Params
        self.bb_period = 20
        self.bb_dev = 2.0
        self.rsi_period = 7
        
        self.cooldown_seconds = 40 # Curto para pegar sequências
        self.min_confidence = 0.60

    def check_entry(self, candles, market_state):
        if len(candles) < 30: return None
        
        # Ind
        middle, upper, lower = self._calc_bb(candles, 20, 2.0)
        rsi = self._calc_rsi(candles, 7)
        bbw = (upper - lower) / middle
        
        # Prev Ind (para comparar BBW)
        prev_mid, prev_up, prev_low = self._calc_bb(candles[:-1], 20, 2.0)
        prev_bbw = (prev_up - prev_low) / prev_mid
        
        close = candles[-1]['close']
        
        # Trigger
        is_call = close > upper
        is_put = close < lower
        
        # Filter: Bandwidth expanding?
        is_expanding = bbw > prev_bbw
        
        if is_call and is_expanding and 55 < rsi < 80:
             return Signal(CALL)
             
        if is_put and is_expanding and 20 < rsi < 45:
             return Signal(PUT)
             
        return None
```

---

**⚡ STATUS: FASE 1 COMPLETA — Pronta para Fase 2**

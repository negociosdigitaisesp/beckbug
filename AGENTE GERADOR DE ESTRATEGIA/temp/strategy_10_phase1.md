# 📋 FASE 1: GERAÇÃO (IA como Quant Trader) - ESTRATÉGIA #10

## CRIAÇÃO DE ESTRATÉGIA #10 - EMA Micro Trend

**Quant Trader Sênior - Perfil: SCALPING (5-8/h)**

---

## DADOS DA MATRIZ
- **ID:** 10
- **Nome:** EMA Micro Trend
- **Categoria:** Scalping (Trend Following)
- **Frequência alvo:** 6 sinais/hora
- **Win rate alvo:** 67%
- **Tier:** 3 (Aggressive)
- **Regime ideal:** Trending
- **Asset:** V50 (Volatility 50 Index)
- **PERFIL:** SCALPING (5-8/h)

---

## 1. NOME & DESCRIÇÃO
- **Nome:** EMA Micro Trend Scalper V1.0
- **Descrição:** Captura movimentos explosivos de curta duração (micro-tendências) usando cruzamento rápido de EMAs e momentum do RSI. Foca em entrar a favor do fluxo imediato quando o preço "descola" da média lenta, explorando a inércia de movimento do V50.

---

## 2. INDICADORES (máx 3 - PERFIL SCALPING)
1. **EMA(9)** — Média rápida para sinal de gatilho e suporte dinâmico imediato.
2. **EMA(21)** — Média lenta para definição de trend bias de curto prazo.
3. **RSI(7)** — Momentum rápido (período curto) para confirmar força da tendência (não reversão).
4. **ADX(10)** — Filtro de força de tendência (opcional/implícito no RSI).

---

## 3. REGRAS DE ENTRADA CALL
Condições (AND):
1. **Primária:** EMA(9) > EMA(21) (Trend de alta estabelecida).
2. **Gatilho:** Preço (Close) fecha ACIMA da EMA(9) após ter tocado ou violado a EMA(9) no candle anterior (pullback & go).
3. **Filtro Momentum:** RSI(7) > 55 E RSI(7) < 75 (Momentum forte, mas não exausto).
4. **Confirmação:** Candle atual é verde (Close > Open).

---

## 4. REGRAS DE ENTRADA PUT
Condições (AND):
1. **Primária:** EMA(9) < EMA(21) (Trend de baixa estabelecida).
2. **Gatilho:** Preço (Close) fecha ABAIXO da EMA(9) após ter tocado ou violado a EMA(9) no candle anterior (pullback & go).
3. **Filtro Momentum:** RSI(7) < 45 E RSI(7) > 25 (Momentum forte, mas não exausto).
4. **Confirmação:** Candle atual é vermelho (Close < Open).

---

## 5. EXPIRATION
- **1-2 minutos (60-120 segundos)**
- Justificativa: Micro-tendências em V50 são rápidas. O objetivo é pegar a continuação imediata (inércia) do movimento. 2 minutos oferece margem contra ruído de 1 candle.

---

## 6. FREQUENCY TUNING (PARA ATINGIR 6 SINAIS/HORA)

**Perfil SCALPING (5-8/h):**
- **Thresholds:** Agressivos
  - RSI range: 55-75 (Call) / 25-45 (Put) é amplo o suficiente para capturar a maioria das pernas de tendência.
  - EMA Crossover: Respeitado, mas gatilho "pullback & go" acontece frequentemente em tendências fortes.
- **Confirmação:** Candle color apenas.
- **Cooldown:** 60 segundos (permite pegar múltiplos sinais na mesma tendência se houver pausa).

**Como atingir 6/h:**
- V50 tende a fazer "corridas" de 5-10 candles.
- O sistema busca reentradas na tendência (pullbacks para a média).
- Em uma hora típica de trend, ocorrem 3-4 pullbacks. Em range, ocorrem falsos cruzamentos (filtrados pelo RSI).
- Estimativa: ~5-7 sinais/hora em regime misto.

---

## 7. FILTROS POR TIER 3 (AGGRESSIVE)
- **Regime filter:** Leve (ADX não obrigatório > 25, mas RSI range atua como proxy).
- **Volatility filter:** Loose (ATR multiplier 0.5x - 3.0x).
- **Time filter:** Nenhum.
- **Min confidence:** 0.65.
- **Nota:** Aceita entradas em início de reversão (cruzamento recente) ou continuação.

---

## 8. CONFIDENCE SCORE (0-100)
```
Base: 50
+15: EMA(9) inclinação forte (slope > thres)
+10: ADX(10) > 25 (Tendência confirmada)
+10: RSI entre 60-70 (Sweet spot de momentum alta) ou 30-40 (baixa)
+8:  Candle de força (Body > 60% do range)
+5:  Volume crescente (se disponível)
-10: RSI muito próximo de extremos (>75 ou <25) - risco de exaustão
-10: EMAs flat (distância entre elas < ATR) - consolidação
-5:  Wicks grandes contra a tendência

Threshold: Executar se score >= 65
```

---

## 9. BACKTESTING MENTAL
- **Win rate em regime ideal (Trending):** 70-75%
- **Win rate fora do regime (Ranging):** 45-50% (EMA cross sofre em range)
- **Win rate médio ponderado:** ~62-65%
- **Profit factor estimado:** 1.35
- **Max losing streak:** 6 (em ranges laterais estreitos)
- **Frequência real esperada:** 5-7/h

---

## 10. PONTOS FRACOS
1. **Falha quando:** "Whipsaw" markets (cruzamentos falsos repetidos de EMA).
2. **Falha quando:** Tendência parabólica (preço se afasta muito da EMA e não faz pullback, ou faz reversão em V agudíssima).
3. **Mitigação:** RSI não pode estar em extremo (evita comprar topo) e EMAs devem ter separação mínima.

---

## 11. JUSTIFICATIVA TÉCNICA
**Edge capturado:** Momentum Inertia.
A lei da inércia aplicada ao preço: um movimento em curso tende a continuar até encontrar força oposta significativa.
- EMAs alinham a direção (Física: Vetor velocidade).
- RSI(7) mede a aceleração (não pode estar desacelerando nem sobre-estendido).
- Gatilho "Touch & Go" na EMA(9) explora o comportamento de algoritmos HFT que defendem médias móveis em tendências.

---

## 12. PSEUDOCÓDIGO ESTRUTURADO
```python
class Strategy_10_EMAMicroTrend:
    def __init__(self):
        self.id = 10
        self.name = "EMA Micro Trend"
        self.version = "1.0"
        self.tier = 3
        self.category = "Scalping"
        self.target_frequency = 6
        self.ideal_regime = "Trending"
        self.asset = "V50"
        
        # Params
        self.ema_fast = 9
        self.ema_slow = 21
        self.rsi_period = 7
        self.atr_period = 14
        
        # Thresholds (Tier 3)
        self.rsi_min_bull = 55
        self.rsi_max_bull = 75
        self.rsi_min_bear = 25
        self.rsi_max_bear = 45
        
        self.min_confidence = 0.65
        self.cooldown_seconds = 60
        self.last_signal_time = 0

    def check_entry(self, candles, market_state):
        if len(candles) < 30: return None
        
        # Indicators
        ema9 = self._calc_ema(candles, 9)
        ema21 = self._calc_ema(candles, 21)
        rsi = self._calc_rsi(candles, 7)
        atr = self._calc_atr(candles, 14)
        close = candles[-1]['close']
        
        # Cooldown
        if time_check(): return None
        
        # CALL
        if ema9 > ema21:
            if self.rsi_min_bull < rsi < self.rsi_max_bull:
                if close > ema9: # Price above fast MA
                    # Logic: Pullback validation (low touched EMA recently?)
                    if self._check_pullback(candles, 'CALL'):
                         return Signal(CALL)
                         
        # PUT
        if ema9 < ema21:
            if self.rsi_min_bear < rsi < self.rsi_max_bear:
                if close < ema9:
                    if self._check_pullback(candles, 'PUT'):
                        return Signal(PUT)
                        
        return None
```

---

**⚡ STATUS: FASE 1 COMPLETA — Pronta para Fase 2**

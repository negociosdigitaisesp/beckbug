# 📋 FASE 2: ATAQUE (Devil's Advocate) - ESTRATÉGIA #10

## DESTRUIÇÃO CRÍTICA - ESTRATÉGIA #10: EMA Micro Trend

**Trader Cético Especializado em Encontrar Falácias**

---

## ⚠️ CALIBRAÇÃO POR PERFIL
- **Perfil:** SCALPING (5-8/h)
- **Frequência alvo:** 6/h
- **Win Rate alvo:** 67% (Tier 3 aceita 58-63%, então 67% é ambicioso)
- **Threshold de aprovação:** Score ≥ 6

---

## ANÁLISE CRÍTICA (8 TESTES)

### 1. TESTE DA FALÁCIA DO APOSTADOR
A estratégia opera a favor da tendência estabelecida (EMA 9 > 21) e momentum (RSI). Não assume reversão ("subiu muito, vai cair"), pelo contrário, assume inércia ("subiu, vai subir mais").

**[✅] NÃO — Lógica de inércia é válida**

---

### 2. TESTE DE OVERFITTING
EMA(9) e EMA(21) são períodos clássicos. RSI(7) para scalping é padrão. Sem parâmetros exóticos.

**[✅] NÃO — Parâmetros universais robustos**

---

### 3. TESTE DE CURVE FITTING
- EMA(9/21) → EMA(10/20): Funciona igual.
- RSI(7) → RSI(9): Leve atraso, mas mantém lógica.
- Thresholds 55/75 → 60/80: Reduz frequência.

**[✅] ROBUSTO — Tolera variações**

---

### 4. TESTE DE FREQUÊNCIA REALISTA
- **Alvo:** 6 sinais/hora
- **Lógica proposta:** Pullback na EMA(9) em tendência definida.
- **Realidade V50:**
  - Tendências claras acontecem ~30-40% do tempo.
  - Em range, EMAs cruzam frequente mas RSI filtra.
  - O gatilho "Touch & Go" na EMA(9) é restritivo. Exige que o preço *toque* a média e volte. Em tendências fortes, preço *não* toca a média (fica "flutuando" acima).
  - **Risco:** Perder as melhores tendências por esperar toque perfeito.
  - **Estimativa:** 3-4 sinais/hora com regra de toque rígida.

**[⚠️] BAIXA FREQUÊNCIA — Gatilho de toque na EMA pode ser muito restritivo. Sugestão: Usar "proximidade" ou Price Action puro (candle de força a favor da trend).**

---

### 5. TESTE DE TIER ADEQUACY
- **Tier:** 3 (Aggressive)
- **Win Rate esperado:** 67%
- Tier 3 espera WR 58-63%. A estratégia promete 67%. Se entregar 60%, já cumpre o Tier. Adequado.

**[✅] CORRETO — Tier 3 OK**

---

### 6. TESTE DE LÓGICA ECONÔMICA
**Edge:** Momentum e Inércia.
V50 é um ativo volátil que tende a formar clusters de volatilidade direcional. Seguir a inércia de curto prazo (EMA 9) filtrada pela tendência média (EMA 21) explora essa autocorrelação serial positiva dos retornos.

**[✅] TEM LÓGICA — Edge estatístico real em momentum**

---

### 7. TESTE DE EXECUTION REALITY
- **Latência:** EMA Cross e RSI são calculados no fechamento. Sem repaint.
- **Slippage:** V50 tem liquidez ok. Binary Options fixa spread na entrada.
- **Timing:** Entrada no *open* do candle seguinte ao sinal. Critical: garantir que o sinal de "cross" ou "touch" seja confirmado no fechamento.

**[✅] REALISTA**

---

### 8. TESTE DE CORRELAÇÃO
- Diferente das anteriores (Reversion), esta é Trend Following puro em timeframe curto.
- Complementar à Strategy #9 (Bounce/Reversion).

**[✅] DECORRELACIONADA**

---

## SCORE FINAL DE VIABILIDADE

| Critério | Score |
|----------|-------|
| Originalidade | 6/10 |
| Robustez | 8/10 |
| Realismo | 8/10 |
| Adequação ao Tier | 9/10 |
| **Média** | **7.75/10** |

---

## VEREDICTO

### [✅] APROVADA COM MODIFICAÇÕES (Score 7.75 ≥ 6)

**Modificações obrigatórias para frequência 6/h:**

1. **Gatilho de Entrada:** Relaxar a exigência de "toque" físico na EMA(9).
   - **Novo Gatilho:** Candle de força (corpo > 50% do range) a favor da tendência (EMA 9 > 21) ENQUANTO RSI mostra momentum (mas não extremo).
   - Isso permite entrar em "breakouts" de continuação, não só pullbacks.
   
2. **Filtro ADX:** Introduzir ADX(14) > 20 como filtro de Trend *mínima* (para evitar o "chop" lateral onde EMAs cruzam e descruzam). Isso protege o Tier 3.

3. **RSI Range:** Ampliar levemente para 50-75 (Call) e 25-50 (Put). Permitir entrada logo que passa de 50 confirma força.

**Versão Revisada:**
- **Indicadores:** EMA(9), EMA(21), RSI(7), ADX(14)
- **Call:** EMA9 > EMA21 AND ADX > 20 AND RSI > 50 AND Close > Open (Green Candle) AND Close > EMA9
- **Put:** EMA9 < EMA21 AND ADX > 20 AND RSI < 50 AND Close < Open (Red Candle) AND Close < EMA9
- **Cooldown:** 60s (mantido).

---

**⚡ STATUS: FASE 2 COMPLETA — APROVADA COM MODIFICAÇÕES → Pronta para Fase 3**

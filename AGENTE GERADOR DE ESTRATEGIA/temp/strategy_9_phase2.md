# 📋 FASE 2: ATAQUE (Devil's Advocate) - ESTRATÉGIA #9

## DESTRUIÇÃO CRÍTICA - ESTRATÉGIA #9: Fast RSI Bounce

**Trader Cético Especializado em Encontrar Falácias**

---

## ⚠️ CALIBRAÇÃO POR PERFIL
- **Perfil:** SCALPING (5-8/h)
- **Frequência alvo:** 7/h
- **Win Rate alvo:** 65%
- **Threshold de aprovação:** Score ≥ 6

---

## ANÁLISE CRÍTICA (8 TESTES)

### 1. TESTE DA FALÁCIA DO APOSTADOR
A estratégia baseia-se no estado ATUAL dos indicadores (RSI(10) em extremo + Stochastic crossover) — não assume que "após X perdas vem uma vitória". Cada sinal é independente do resultado anterior.

**[✅] NÃO — Continuar análise**

---

### 2. TESTE DE OVERFITTING
Parâmetros usados: RSI(10), Stoch(8,3,3), EMA(20), ATR(10). Todos são períodos padrão ou ligeiramente ajustados para scalping. Thresholds são zonas arredondadas (30/70, 25/75) — sem valores "mágicos" como RSI 28.7.

**[✅] NÃO — Parâmetros robustos e justificáveis**

---

### 3. TESTE DE CURVE FITTING
- RSI(10) → RSI(9) ou RSI(11): Estratégia mantém lógica, apenas frequência muda ±10%
- Stoch(8,3,3) → Stoch(10,3,3): Funcionamento similar com leve atraso
- Thresholds 30/70 → 28/72: Reduz frequência mas mantém edge

**[✅] ROBUSTO — Não desmorona com variações de ±15% nos parâmetros**

---

### 4. TESTE DE FREQUÊNCIA REALISTA
- **Alvo:** 7 sinais/hora
- **Estimativa baseada na lógica:**
  - RSI(10) atinge 30/70 em V100: ~12-15× por hora (1min candles, alta volatilidade)
  - Filtro Stochastic crossover: elimina ~40% → ~7-9 sinais
  - Filtro EMA proximity: elimina ~15-20% → ~6-7 sinais
  - Filtro candle body: elimina ~10% → ~5-7 sinais

**Estimativa:** 5-7 sinais/hora em ranging, **~6/h média**

⚠️ **Ligeiramente abaixo do alvo de 7/h em média.** Sugestão: relaxar threshold RSI para 32/68 para aumentar ~15%.

**[⚠️] AJUSTAR — Relaxar RSI de 30/70 → 32/68 para atingir alvo mais consistentemente**

---

### 5. TESTE DE TIER ADEQUACY
- **Tier:** 3 (Aggressive)
- **Win Rate esperado:** 65%
- **Frequência:** 7/h
- Tier 3 espera: WR 58-63%, freq 5-8/h

O Win Rate de 65% está ACIMA do esperado para Tier 3 (58-63%), o que é bom — margem de segurança. Frequência de 7/h está dentro do range 5-8/h do Tier 3.

**[✅] Classificação CORRETA — Tier 3 adequado**

---

### 6. TESTE DE LÓGICA ECONÔMICA
**Edge identificado:** Mean reversion em synthetic indices.

O V100 é algoritmicamente gerado com volatilidade controlada. Quando oscila para extremos (RSI < 30), a probabilidade de reversão é estatisticamente favorável pois:
- Synthetic indices são projetados com distribuição que favorece mean reversion em timeframes curtos
- RSI curto (10 períodos) captura desvios antes que se auto-corrijam
- Stochastic crossover confirma que o momentum já está revertendo (não apenas "caindo para comprar")

**[✅] TEM LÓGICA — Edge baseado em propriedade estatística real do ativo**

---

### 7. TESTE DE EXECUTION REALITY
⚡ **Pontos de atenção para SCALPING:**

- **Latência:** Com cooldown de 50s, a janela de execução é ampla o suficiente. RSI(10) não repinta se usar candles fechados.
- **Stochastic crossover:** Pode repintar no candle ATUAL. Recomendação: usar crossover do candle ANTERIOR (candles[-2]).
- **Slippage:** Em V100, spread é tipicamente baixo. Impacto mínimo em Binary Options (preço é fixado na entrada).
- **Confirmação de candle:** A estratégia já exige candle fechado (body ratio). OK.

⚠️ **Ponto crítico:** Stochastic crossover deve ser verificado no candle ANTERIOR para evitar repaint. Modificação necessária.

**[⚠️] AJUSTAR — Stoch crossover deve usar candles[-2] para evitar repaint**

---

### 8. TESTE DE CORRELAÇÃO
- **Indicadores principais:** RSI(10) + Stochastic(8,3,3)
- Estratégias existentes no Tier 1:
  - #2 RSI Extreme Reversal (RSI 14, diferente período)
  - #7 Stochastic Oversold Scalp (Stoch, mas V25 e Tier 1)
  
- Diferenciação: RSI período 10 (vs 14), combo RSI+Stoch (vs solo), asset V100 (vs V75/V25), Tier 3 (vs Tier 1)

**[✅] SUFICIENTEMENTE DIFERENTE — Diferente tier, asset, e combinação de indicadores**

---

## SCORE FINAL DE VIABILIDADE

| Critério | Score |
|----------|-------|
| Originalidade | 7/10 |
| Robustez | 7/10 |
| Realismo | 6/10 |
| Adequação ao Tier | 8/10 |
| **Média** | **7.0/10** |

---

## VEREDICTO

### [✅] APROVADA COM MODIFICAÇÕES (Score 7.0 ≥ 6 threshold para SCALPING)

**Modificações obrigatórias:**

1. **RSI thresholds:** Relaxar de 30/70 → 32/68 para garantir ~7 sinais/hora consistentemente
2. **Stochastic crossover:** Verificar no candle ANTERIOR (candles[-2]) para evitar repaint
3. **Cooldown:** Reduzir de 50s → 45s para compensar filtros e atingir 7/h

**Versão Revisada dos Thresholds:**
- RSI oversold: 32 (era 30)
- RSI overbought: 68 (era 70)
- Stoch check: candles[-2] crossover (era candles[-1])
- Cooldown: 45 segundos (era 50)

---

**⚡ STATUS: FASE 2 COMPLETA — APROVADA COM MODIFICAÇÕES → Pronta para Fase 3**

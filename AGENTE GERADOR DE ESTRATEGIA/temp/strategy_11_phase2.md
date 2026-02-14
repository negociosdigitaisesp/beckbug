# 📋 FASE 2: ATAQUE (Devil's Advocate) - ESTRATÉGIA #11

## DESTRUIÇÃO CRÍTICA - ESTRATÉGIA #11: Bollinger Squeeze Scalp

**Trader Cético Especializado em Encontrar Falácias**

---

## ⚠️ CALIBRAÇÃO POR PERFIL
- **Perfil:** SCALPING (5-8/h)
- **Frequência alvo:** 8/h (MUITO ALTA)
- **Win Rate alvo:** 64% (Tier 3 aceita 58-63%)
- **Threshold de aprovação:** Score ≥ 6

---

## ANÁLISE CRÍTICA (8 TESTES)

### 1. TESTE DA FALÁCIA DO APOSTADOR
A estratégia opera "continuação de momento" (Breakout).
**Risco:** "Comprou topo". Em V75 1-min, reversões à média são brutais.
Comprar *após* fechar fora da banda é estatisticamente perigoso se a volatilidade não se sustentar.
**Defesa:** O filtro de Bandwidth Crescent (Expanding) mitiga isso. Só entra se a "boca do jacaré" estiver abrindo.

**[✅] NÃO — Lógica de expansão de volatilidade válida**

---

### 2. TESTE DE OVERFITTING
BB(20, 2) é padrão. RSI(7) ajustado para scalping.
Nada suspeito.

**[✅] NÃO**

---

### 3. TESTE DE FREQUÊNCIA REALISTA
- **Alvo:** 8 sinais/hora.
- **Lógica:** Fechamento fora da banda + BBW crescendo.
- **Realidade V75:**
  - Quantas vezes fecha fora da banda? Em tendências fortes, 5-10 candles seguidos.
  - Se entrar em TODOS eles (re-entries), atinge 8/h fácil.
  - Mas isso expõe a "Sequência de Perdas" na reversão.
  - Se entrar só no PRIMEIRO breakout: ~2-3/h (muito pouco).
  - **Dilema:** Para bater 8/h, precisa operar a continuação (re-entries). Isso aumenta risco.

**[⚠️] ALERTA DE RISCO — Necessário permitir re-entries (continuação) para bater meta de frequência, mas com proteção extra.**

---

### 4. TESTE DE EXECUTION REALITY
- **Slippage:** Breakouts violentos têm slippage. Mas em Binary Options, o preço de entrada é o atual. O risco é a latência da corretora em momentos de alta volatilidade.
- **Wicks:** O maior perigo é comprar um candle que fechou fora mas deixou um pavio enorme (rejeição). A estratégia precisa filtrar isso.

**[⚠️] AJUSTAR — Filtro de Wick obrigatório.**

---

### 5. TESTE DE TIER ADEQUACY
- **Tier:** 3 (Aggressive)
- **Win Rate esperado:** 64%
- Tier 3 aceita WR menor (58%). Estratégia de breakout em V75 costuma ter WR bimodal (excelente em trend, terrível em range). Média ~60%.
- Adequado ao perfil agressivo.

**[✅] CORRETO**

---

## SCORE FINAL DE VIABILIDADE

| Critério | Score |
|----------|-------|
| Originalidade | 6/10 |
| Robustez | 7/10 |
| Realismo | 7/10 |
| Adequação ao Tier | 9/10 |
| **Média** | **7.25/10** |

---

## VEREDICTO

### [✅] APROVADA COM MODIFICAÇÕES (Score 7.25 ≥ 6)

**Modificações obrigatórias para viabilidade e frequência 8/h:**

1. **Filtro de Rejeição (Wick):**
   - Proibir entrada se o Wick (pavio a favor do trade) for > 40% do corpo.
   - Exemplo Call: Close fora da banda, mas High muito acima do Close. Indica pressão vendedora.
   - Gatilho: `(High - Close) < 0.4 * (Close - Open)` (para Call).

2. **Bandwidth Expansion Ratio:**
   - Exigir que BBW atual seja pelo menos 1.05x o BBW anterior (5% de expansão). Evita "drifts" lentos para fora da banda.

3. **Re-Entry Logic (Tier 3):**
   - Permitir re-entrada no candle seguinte se:
     - Close ainda fora da banda.
     - Wick Filter passar.
     - RSI não estiver extremo (Call < 80, Put > 20).
     - **Limite:** Máximo 3 trades consecutivos na mesma direção (para evitar pegar a exaustão).

**Versão Revisada:**
- **Frequência:** Alta (permite surfar a onda).
- **Proteção:** Wick Filter e RSI Cap e Max Streak.

---

**⚡ STATUS: FASE 2 COMPLETA — APROVADA COM MODIFICAÇÕES → Pronta para Fase 3**

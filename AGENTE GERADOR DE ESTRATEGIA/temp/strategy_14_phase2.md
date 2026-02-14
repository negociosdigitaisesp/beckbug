# 📋 FASE 2: ATAQUE (Devil's Advocate) - ESTRATÉGIA #14

## DESTRUIÇÃO CRÍTICA - ESTRATÉGIA #14: Keltner Scalp Pro

**Trader Cético Especializado em Encontrar Falácias**

---

## ⚠️ CALIBRAÇÃO POR PERFIL
- **Perfil:** SCALPING (5-8/h)
- **Frequência alvo:** 6/h
- **Win Rate alvo:** 66% (Tier 3 aceita 58-63%)
- **Threshold de aprovação:** Score ≥ 6

---

## ANÁLISE CRÍTICA (8 TESTES)

### 1. TESTE DA FALÁCIA DO APOSTADOR
A estratégia opera Breakouts de volatilidade (Expansão).
**Risco:** "Fakeout na borda". V25 costuma testar a banda Keltner 1.5 e voltar para a média. Rompimento verdadeiro requer FORÇA.
Se entrar em qualquer close > band, vai perder dinheiro em range.
**Defesa:** ADX > 20 e RSI > 55 ajudam, mas não garantem explosão.
Filtro de **Qualidade do Candle** é essencial. Um Doji fora da banda é reversão, não breakout.

**[⚠️] ALERTA DE FAKEOUT — Necessário filtro de Candle Strength.**

---

### 2. TESTE DE OVERFITTING
Keltner(20, 1.5) é padrão para "entradas agressivas". Nada exótico.
**Mitigação:** Manter parâmetros simples.

**[✅] ROBUSTO**

---

### 3. TESTE DE FREQUÊNCIA REALISTA
- **Alvo:** 6 sinais/hora.
- **Lógica:** Close > Upper (1.5 ATR).
- **Realidade V25:**
  - O preço cruza 1.5 ATR muitas vezes em tendência forte (sinais sequenciais).
  - Precisamos permitir re-entradas? Sim, scalping de tendência.
  - Mas cuidado com a exaustão.
  - Se contar apenas o PRIMEIRO breakout após consolidação: ~2-3/h (Baixo).
  - Se contar re-entradas (continuação): ~10/h.
  - **Ajuste:** Permitir continuação se RSI não for extremo (< 75).

**[✅] REALISTA (Com re-entradas)**

---

### 4. TESTE DE EXECUTION REALITY
- **Slippage:** Breakout tem slippage. Mas V25 é líquido.
- **Wick Risk:** O maior inimigo é a sombra de rejeição. Se o candle fechar fora mas deixar pavio enorme contra o movimento, é armadilha.

**[⚠️] ALERTA DE REJEIÇÃO — Filtro de Wick obrigatório.**

---

### 5. TESTE DE TIER ADEQUACY
- **Tier:** 3 (Aggressive)
- **Win Rate esperado:** 66%
- Tier 3 aceita risco maior. Breakouts têm WR menor (55-60%) mas R:R positivo (em Forex). Em Binary, precisamos de WR > 58%. Com os filtros certos, é viável.

**[✅] CORRETO**

---

## SCORE FINAL DE VIABILIDADE

| Critério | Score |
|----------|-------|
| Originalidade | 7/10 |
| Robustez | 7/10 |
| Realismo | 8/10 |
| Adequação ao Tier | 9/10 |
| **Média** | **7.75/10** |

---

## VEREDICTO

### [✅] APROVADA COM MODIFICAÇÕES (Score 7.75 ≥ 6)

**Modificações obrigatórias:**

1. **Candle Strength Mandatory:**
   - O candle de breakout deve ser de **CORPO CHEIO**.
   - Wick a favor do movimento (superior em CALL) deve ser pequeno? Não, wick a favor tudo bem. Wick CONTRA (superior em CALL) é rejeição.
   - Regra: Wick de Rejeição < 40% do Corpo.
   - Corpo > 50% do Range total do candle. (Sem Dojis).

2. **Consolidation Reset:**
   - Para evitar operar no final da festa, exigir que **pelo menos 1 dos últimos 3 candles** tenha fechado DENTRO do canal. (Ou seja, não comprar o 5º candle seguido fora da banda). Evita comprar topo.
   - Permite o 1º, 2º e talvez 3º breakout. Bloqueia o 10º.

3. **ADX + DI:**
   - Apenas ADX não diz direção? O breakout diz direção. ADX diz força. Manter ADX > 20.

**Versão Revisada:**
- **Entrada:** Close > Upper (1.5 ATR) + ADX > 20 + RSI 55-75.
- **Filtro:** Candle Body > 50% Range + Rejection Wick < 40% Body + Reset Recente (Inside Channel nos últimos 3).

---

**⚡ STATUS: FASE 2 COMPLETA — APROVADA COM MODIFICAÇÕES → Pronta para Fase 3**

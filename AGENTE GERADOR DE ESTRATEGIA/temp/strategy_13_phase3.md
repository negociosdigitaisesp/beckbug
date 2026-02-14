# 📋 FASE 3: VALIDAÇÃO (Risk Manager) - ESTRATÉGIA #13

## VALIDAÇÃO FINAL - ESTRATÉGIA #13: RSI-ADX Rapid Fire

**Risk Manager de Hedge Fund - Thresholds SCALPING**

---

## DADOS
- **Perfil:** SCALPING (5-8/h)
- **Frequência alvo:** 5/h
- **Win Rate alvo:** 68%
- **Tier:** 3 (Aggressive)
- **Asset:** Boom1000
- **Modificações da Fase 2 aplicadas:** Spike Filter (3 min), ADX > 20, RSI > 80.

---

## ANÁLISE DE RISCO

### 1. Win Rate Realista
- **Claim:** 68%
- **Avaliação conservadora:** 63% (Drift Bias é quase absoluto, mas o "Timing" do Spike é o risco)
- **Threshold TIER 3:** Win Rate mínimo 58%
- **Decisão:** TIER 3 aceita. **APROVADO (63% > 58%)**

### 2. Profit Factor
```
Payout: 90% (Estimado para Boom1000 PUTs)
Avg Win = +$9
Avg Loss = -$10
Win Rate = 63%
PF = (9 × 0.63) / (10 × 0.37)
PF = 5.67 / 3.70
PF = 1.53
```
- **Threshold TIER 3:** PF > 1.05 → **✅ APROVADO (1.53)**

### 3. Max Drawdown Teórico
```
Losing streak Tier 3: 15 trades (Cluster de Spikes)
Position size: 1%
DD = 15%
```
- **Threshold TIER 3:** DD < 18% → **✅ APROVADO (15%)**

### 4. Sharpe Ratio Estimado
```
PF = 1.53
Trades/dia = 5/h × 24h = 120
SR ≈ (1.53 - 1) × √120 / 1.5
SR ≈ 0.53 × 10.9 / 1.5
SR ≈ 3.8
```
- **Threshold SCALPING:** SR > 1.2 → **✅ APROVADO (3.8 - Excepcional devido ao Drift Bias)**

### 5. Frequência vs Perfil
- **Alvo:** 5/h
- **Estimativa:** 5-8/h
- **✅ DENTRO DO RANGE**

### 6. Asset Adequacy
- **Asset:** Boom1000
- **Regime:** Trending (Drift Down)
- **RSI-ADX** explora a tendência natural de queda. Risco de Spike mitigado.
- **✅ ASSET ADEQUADO**

---

## CHECKLIST FINAL

- [x] Win rate ≥ 58% (threshold TIER 3): 63% ✅
- [x] Profit factor ≥ 1.05: 1.53 ✅
- [x] Sharpe ≥ 1.0: 3.8 ✅
- [x] Frequência 5-8/h: ~6/h ✅
- [x] Spike Filter protege contra volatilidade excessiva ✅

---

## DECISÃO FINAL

### [✅] APROVAR PARA PRODUÇÃO

**Recomendações:**
1. **SOMENTE PUTS.** (Hardcoded na estratégia).
2. Stop Loss vigoroso se houver 2 spikes consecutivos (mudança de regime para Alta Explosiva).

---

## CÓDIGO PYTHON FINAL

**Ver arquivo:** `strategies/tier3/strategy_13_rsi_adx_rapid_fire.py`

---

**⚡ STATUS: FASE 3 COMPLETA — ✅ APROVADA PARA PRODUÇÃO**

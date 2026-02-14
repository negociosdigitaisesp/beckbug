# 📋 FASE 1: GERAÇÃO (IA como Quant Trader) - ESTRATÉGIA #12

## CRIAÇÃO DE ESTRATÉGIA #12 - Stoch Fast Cross

**Quant Trader Sênior - Perfil: SCALPING (5-8/h)**

---

## DADOS DA MATRIZ
- **ID:** 12
- **Nome:** Stoch Fast Cross
- **Categoria:** Scalping (Reversion/Momentum)
- **Frequência alvo:** 7 sinais/hora
- **Win rate alvo:** 65%
- **Tier:** 3 (Aggressive)
- **Regime ideal:** Universal
- **Asset:** Crash1000 (Comportamento assimétrico)
- **PERFIL:** SCALPING (5-8/h)

---

## 1. NOME & DESCRIÇÃO
- **Nome:** Crash1000 Recovery Scalper V1.0
- **Descrição:** Especializada no Crash1000. Este ativo tem uma "deriva positiva" constante (ticks pequenos para cima) interrompida por "crashes" violentos (ticks enormes para baixo). A estratégia opera a favor da deriva (CALLs) usando Stochastics rápidos para identificar o fim de pequenas correções ou o início da recuperação pós-crash. **NÃO OPERA PUTs** (risco de ruína contra a deriva matemática ou timing impossível do crash).

---

## 2. INDICADORES (máx 3 - PERFIL SCALPING)
1. **Stochastic Oscillator(5, 3, 3)** — Configuração rápida para capturar micro-correções na tendência de alta.
2. **EMA(50)** — Filtro de tendência principal. Só opera a favor da tendência macro se estiver acima da EMA, ou recuperação se estiver muito abaixo.
3. **RSI(2)** — (Connors RSI ou RSI curto) para pinçar o fundo exato da correção.

---

## 3. REGRAS DE ENTRADA CALL (SÓ CALL EM CRASH1000)
Condições (AND):
1. **Filtro de Crash Recente:** Verifica se houve um drop > 200 pips nos últimos 5 candles. Se sim, entra em modo "Recovery".
2. **Modo Normal (Tendência):**
   - Preço > EMA(50).
   - Stochastic %K cruza ACIMA de %D.
   - Stochastic %K < 40 (Oversold na tendência).
   - RSI(2) < 10 (Confirmação de fundo curto).
3. **Modo Recovery (Pós-Crash):**
   - Preço < EMA(50) (provavelmente).
   - Candle anterior foi verde (o primeiro sinal de estabilização).
   - Stochastic %K cruza ACIMA de 20.

---

## 4. REGRAS DE ENTRADA PUT
- **DESATIVADO.**
- Justificativa: Tentar prever o Crash em M1 é impossível com indicadores lagging. Operar "contra a deriva" (apostar na queda lenta) tem edge negativo estatístico no Crash1000. O edge estocástico está na compra (CALL).

---

## 5. EXPIRATION
- **3 minutos (3 candles)**
- Justificativa: Após um sinal de entrada, o Crash1000 tende a fazer sequências de 5-10 ticks de alta (drifts). 3 minutos dá tempo para o drift superar o spread/ruído e fechar positivo.

---

## 6. FREQUENCY TUNING (PARA ATINGIR 7 SINAIS/HORA)

**Perfil SCALPING (5-8/h):**
- O Crash1000 corrige frequentemente (pequenos pullbacks de 2-3 candles vermelhos).
- Com Stoch(5,3,3), esses pullbacks geram sinais de "Cross" na zona inferior.
- Focando apenas em CALLs, precisamos de limiares levemente mais soltos para bater 7/h.
- **Ajuste:** Permitir Stoch Cross até o nível 50 (não apenas 20) se estivermos em tendência forte acima da EMA(50).

---

## 7. FILTROS POR TIER 3 (AGGRESSIVE)
- **Filtro de Crash:** Evita entrar na faca caindo. Espera 1 candle verde após drop grande.
- **Time filter:** Nenhum.
- **Min confidence:** 0.65.
- **Nota:** Aceita risco de ser atingido por um novo crash durante o trade (risco inerente do ativo), mas maximiza o "win rate do drift".

---

## 8. CONFIDENCE SCORE (0-100)
```
Base: 50
+20: Stoch Cross na zona < 20 (Strong Reversal)
+15: RSI(2) < 5 (Extremamente sobrevendido)
+10: Preço acima da EMA(50) (Tendência saudável)
+10: Pós-Crash Recovery (1º candle verde após spike)
-20: Preço entre EMA(20) e EMA(50) (Zona no-trade/chop)
-30: Detectado "Mini-Crash" no candle atual (Close < Open enorme)

Threshold: Executar se score >= 65
```

---

## 9. BACKTESTING MENTAL
- **Win rate esperado:** 70-75% (Drift é muito forte).
- **Risco:** 1 Loss pode ser grande se pegar um crash? Em Binary Options, perda é fixa (100%). O perigo é uma sequência de crashes.
- **Profit factor estimado:** 1.50
- **Frequência real esperada:** ~6-8/h (Apenas Calls)

---

## 10. PONTOS FRACOS
1. **O Cisne Negro:** Um crash acontece EXATAMENTE após a entrada. (Inevitable bad luck).
2. **Crash em Cascata:** Entra no "Recovery", mas vem um segundo crash imediato.
3. **Mitigação:** Stop loss diário rigoroso. E filtro "Wait for Green Candle" após crash.

---

## 11. JUSTIFICATIVA TÉCNICA
**Edge capturado:** Drift Bias + Mean Reversion.
Crash1000 é desenhado algoritmicamente para subir lentamente. A cada N ticks, ocorre um drop. A estratégia aposta na retomada do comportamento padrão (subida) após qualquer desvio (Stoch Oversold). Estatisticamente, P(Up) >> P(Down) em qualquer candle aleatório que não seja um crash.

---

## 12. PSEUDOCÓDIGO ESTRUTURADO
```python
class Strategy_12_StochFastCross:
    def __init__(self):
        self.id = 12
        self.asset = "Crash1000"
        self.tier = 3
        # ...
        self.stoch_k = 5
        self.stoch_d = 3
        self.ema_trend = 50
        
    def check_entry(self, candles, market_state):
        # Calc Ind
        k, d = stoch(candles, 5, 3, 3)
        ema = ema(candles, 50)
        close = candles[-1]['close']
        
        # Crash Protection: Last candle was a crash? (> 5x avg body down)
        if self._is_crashing(candles[-1]):
             return None # Danger
             
        # CALL Only
        # Cross logic
        cross_up = k > d and prev_k <= prev_d
        
        # Condition A: Trend Pullback
        if close > ema and cross_up and k < 50:
             return CALL
             
        # Condition B: Recovery (High Risk/High Reward)
        if close < ema and cross_up and k < 20:
             # Must have green candle confirmation
             if close > open:
                 return CALL
                 
        return None
```

---

**⚡ STATUS: FASE 1 COMPLETA — Pronta para Fase 2**

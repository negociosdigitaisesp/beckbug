# 📋 FASE 1: GERAÇÃO (IA como Quant Trader) - ESTRATÉGIA #13

## CRIAÇÃO DE ESTRATÉGIA #13 - RSI-ADX Rapid Fire

**Quant Trader Sênior - Perfil: SCALPING (5-8/h)**

---

## DADOS DA MATRIZ
- **ID:** 13
- **Nome:** RSI-ADX Rapid Fire
- **Categoria:** Scalping (Trend Following)
- **Frequência alvo:** 5 sinais/hora
- **Win rate alvo:** 68%
- **Tier:** 3 (Override do User, Matrix diz Tier 1)
- **Regime ideal:** Trending
- **Asset:** Boom1000 (Assimétrico: Drift Down / Spike Up)
- **PERFIL:** SCALPING (5-8/h)

---

## 1. NOME & DESCRIÇÃO
- **Nome:** Boom1000 Drift Sniper V1.0
- **Descrição:** Especializada no Boom1000. Ao contrário do Crash, o Boom desce lentamente (Drift Down) e explode para cima (Spike). A estratégia opera **EXCLUSIVAMENTE PUTs** (a favor da tendência natural de baixa dos ticks), usando ADX para confirmar a força da queda e RSI(2) para entrar nos micro-pullbacks (ticks de alta ou pausas) antes da retomada da queda.

---

## 2. INDICADORES (máx 3 - PERFIL SCALPING)
1. **ADX(14)** — Filtro de Tendência. Só opera se houver força vendedora (ADX > 20).
2. **RSI(2)** — Connors RSI ou RSI curto. Detecta micro-respiros (overbought relatico) na tendência de baixa para melhor entrada.
3. **EMA(50)** — Filtro Macro. Preço deve estar ABAIXO da EMA.

---

## 3. REGRAS DE ENTRADA PUT (SÓ PUT EM BOOM1000)
Condições (AND):
1. **Tendência:** Preço < EMA(50).
2. **Força:** ADX(14) > 20 (Tendência de baixa ativa).
3. **Gatilho:** RSI(2) > 75 (Micro-pullback/pausa na queda).
4. **Filtro de Spike:** Candle anterior NÃO pode ser um Spike (Corpo > 5x média). Espera a poeira baixar.

---

## 4. REGRAS DE ENTRADA CALL
- **DESATIVADO.**
- Justificativa: Caçar spikes (CALLs) em Boom1000 requer estratégia de reversão probabilística complexa. "Rapid Fire" sugere operar a frequência alta dos ticks de baixa.

---

## 5. EXPIRATION
- **1-2 minutos (Drift Scalp)**
- Justificativa: O drift é contínuo. 1 minuto costuma ter 30 ticks de baixa e 0 de alta (se não houver spike). É a aposta estatística mais segura.

---

## 6. FREQUENCY TUNING (PARA ATINGIR 5 SINAIS/HORA)

**Perfil SCALPING:**
- O drift do Boom1000 é constante.
- O RSI(2) oscila muito rápido (Rapid Fire).
- Para limitar a 5/h e não 50/h, usamos o ADX e um limiar alto de RSI (> 75 ou > 90), pegando apenas os "melhores" pontos de entrada onde o preço parou de cair momentaneamente.
- Cooldown de 60s ajuda a distribuir os trades.

---

## 7. FILTROS POR TIER 3 (AGGRESSIVE)
- **Spike Filter:** Se houve spike nos últimos 2 minutos, CUIDADO. A volatilidade pode trazer outro spike.
- **Time filter:** Nenhum.
- **Min confidence:** 0.70 (Alta, pois um loss = 1 spike = strike full).

---

## 8. CONFIDENCE SCORE (0-100)
```
Base: 50
+20: RSI(2) > 90 (Pullback ideal para vender)
+15: ADX(14) > 40 (Tendência de queda fortíssima)
+10: Preço muito abaixo da EMA(50)
-30: Spike recente detectado (High volatility warning)

Threshold: Executar se score >= 70
```

---

## 9. BACKTESTING MENTAL
- **Win rate esperado:** 80-85% (Ticks de baixa são a norma).
- **Risco:** Pegar um Spike.
- **Profit factor estimado:** 1.80
- **Frequência real esperada:** Depende da sensibilidade do RSI. Ajustável para 5/h.

---

## 10. PONTOS FRACOS
1. **Cluster de Spikes:** Boom1000 às vezes entra em "modo subida" com vários spikes seguidos. O filtro EMA(50) deve bloquear isso.
2. **Baixa Volatilidade:** Se o drift for muito lento, ADX < 20 bloqueia. (Bom).

---

## 11. JUSTIFICATIVA TÉCNICA
**Edge capturado:** Drift Bias Inverso.
Boom1000 cai 99% do tempo. A estratégia aposta no evento mais provável (queda) filtrando os momentos de incerteza (ADX baixo) e otimizando a entrada (RSI alto).

---

## 12. PSEUDOCÓDIGO ESTRUTURADO
```python
class Strategy_13_RSIADX_RapidFire:
    def __init__(self):
        self.id = 13
        self.asset = "Boom1000"
        self.tier = 3
        
    def check_entry(self, candles, market_state):
        # Only PUTs
        ema = ema(candles, 50)
        adx = adx(candles, 14)
        rsi = rsi(candles, 2)
        close = candles[-1]['close']
        
        # Trend Filter
        if close > ema: return None
        if adx < 20: return None
        
        # Spike Protection
        if self._was_spike(candles[-1]): return None
        
        # Signal
        if rsi > 75: # Micro-pullback
             # Confirm red candle bias? 
             # No, enters on the pause/green tick to catch next red.
             return PUT
             
        return None
```

---

**⚡ STATUS: FASE 1 COMPLETA — Pronta para Fase 2**

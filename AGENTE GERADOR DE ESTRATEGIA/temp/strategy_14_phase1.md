# 📋 FASE 1: GERAÇÃO (IA como Quant Trader) - ESTRATÉGIA #14

## CRIAÇÃO DE ESTRATÉGIA #14 - Keltner Scalp Pro

**Quant Trader Sênior - Perfil: SCALPING (5-8/h)**

---

## DADOS DA MATRIZ
- **ID:** 14
- **Nome:** Keltner Scalp Pro
- **Categoria:** Scalping (Volatility Breakout)
- **Frequência alvo:** 6 sinais/hora
- **Win rate alvo:** 66%
- **Tier:** 3 (Aggressive)
- **Regime ideal:** Volatile
- **Asset:** V25 (Volatility 25 Index) - Ativo balanceado entre range e tendência.
- **PERFIL:** SCALPING (5-8/h)

---

## 1. NOME & DESCRIÇÃO
- **Nome:** V25 Keltner Burst-Fire V1.0
- **Descrição:** Explora explosões de volatilidade no V25. Diferente das Bollinger Bands (que medem desvio padrão), os Canais de Keltner (ATR-based) filtram melhor o ruído e identificam movimentos genuínos de expansão de range. A estratégia entra a favor do rompimento (Breakout) quando o preço fecha FORA do canal com confirmação de momentum (ADX).

---

## 2. INDICADORES (máx 3 - PERFIL SCALPING)
1. **Keltner Channels(20, 1.5)** — EMA 20 +/- 1.5*ATR(10). Multiplicador 1.5 ajustado para maior frequência em Scalping (padrão 2.0 é muito lento para M1).
2. **ADX(14)** — Medidor de força da tendência. Breakouts sem ADX são armadilhas.
3. **RSI(7)** — Momentum rápido. Garante que o breakout não está exausto (Overbought extremo).

---

## 3. REGRAS DE ENTRADA CALL
Condições (AND):
1. **Breakout:** Preço de Fechamento > Upper Keltner Channel.
2. **Força:** ADX(14) > 20 e < 50 (Tendência saudável, não exausta).
3. **Momentum:** RSI(7) > 55 (Viés de alta) e < 75 (Espaço para subir).
4. **Candle:** Corpo do candle deve ser de alta (Close > Open).

---

## 4. REGRAS DE ENTRADA PUT
Condições (AND):
1. **Breakout:** Preço de Fechamento < Lower Keltner Channel.
2. **Força:** ADX(14) > 20 e < 50.
3. **Momentum:** RSI(7) < 45 (Viés de baixa) e > 25 (Espaço para cair).
4. **Candle:** Corpo do candle deve ser de baixa (Close < Open).

---

## 5. EXPIRATION
- **1 minuto (1 candle)**
- Justificativa: Breakouts de Keltner em V25 (1.5 ATR) costumam gerar continuidade imediata de 1-2 candles antes do pullback. Scalping puro.

---

## 6. FREQUENCY TUNING (PARA ATINGIR 6 SINAIS/HORA)

**Perfil SCALPING:**
- ATR Multiplier 2.0 gera ~2 sinais/hora.
- ATR Multiplier 1.5 gera ~6-8 sinais/hora.
- V25 respeita bem o 1.5 ATR como zona de "Start of Run".
- Filtro RSI < 75/ > 25 evita comprar o topo do breakout.

---

## 7. FILTROS POR TIER 3 (AGGRESSIVE)
- **Instant Entry:** Entra no fechamento do candle de rompimento. Não espera pullback.
- **Stop Loss:** Se o candle seguinte voltar para dentro do canal, considera-se falha (mas em Binary já foi executado).
- **Min confidence:** 0.65.

---

## 8. CONFIDENCE SCORE (0-100)
```
Base: 50
+15: Breakout com candle de corpo grande (> 1.5x média)
+10: ADX subindo (ADX atual > ADX anterior)
+10: RSI não extremo (60-70 ou 30-40)
-20: RSI Divergência (High price, Lower RSI) - Difícil medir em M1 rápido, ignorado.
-20: Sombra longa contra o movimento (Rejeição na borda do canal)

Threshold: Executar se score >= 65
```

---

## 9. BACKTESTING MENTAL
- **Win rate esperado:** 65-70% (Se ADX filtrar o chop).
- **Risco:** Reversão à média (Fakeout). O Canal de Keltner 1.5 é estreito.
- **Profit factor estimado:** 1.40
- **Frequência real esperada:** Alta.

---

## 10. PONTOS FRACOS
1. **Mercado Lateral Estreito:** O preço pode oscilar em torno da banda 1.5 gerando múltiplos sinais falsos.
2. **ADX Lag:** ADX demora a subir. O breakout pode acontecer antes do ADX confirmar.
3. **Mitigação:** Usar ADX Threshold baixo (20) e confiar no Price Action do candle de rompimento.

---

## 11. JUSTIFICATIVA TÉCNICA
**Edge capturado:** Volatility Expansion.
V25 alterna compressão e expansão. Keltner 1.5 captura o início da expansão mais cedo que Bollinger. RSI limita a entrada em exaustão.

---

## 12. PSEUDOCÓDIGO ESTRUTURADO
```python
class Strategy_14_KeltnerScalpPro:
    def __init__(self):
        self.kc_mult = 1.5
        self.ema_len = 20
        self.atr_len = 10
        
    def check_entry(self, candles, market_state):
        upper, lower = eltner(candles, 20, 1.5)
        adx = adx(candles, 14)
        rsi = rsi(candles, 7)
        close = candles[-1]['close']
        
        if adx < 20: return None
        
        # Call
        if close > upper:
            if 55 < rsi < 75 and close > open:
                return CALL
                
        # Put
        if close < lower:
            if 25 < rsi < 45 and close < open:
                return PUT
                
        return None
```

---

**⚡ STATUS: FASE 1 COMPLETA — Pronta para Fase 2**

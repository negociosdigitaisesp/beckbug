# 📋 FASE 1: GERAÇÃO (IA como Quant Trader) - ESTRATÉGIA #15

## CRIAÇÃO DE ESTRATÉGIA #15 - MACD Histogram Flash

**Quant Trader Sênior - Perfil: SCALPING (5-8/h)**

---

## DADOS DA MATRIZ
- **ID:** 15
- **Nome:** MACD Histogram Flash
- **Categoria:** Scalping (Momentum/Acceleration)
- **Frequência alvo:** 8 sinais/hora
- **Win rate alvo:** 64%
- **Tier:** 3 (Aggressive)
- **Regime ideal:** Universal
- **Asset:** Step Index (Alta Volatilidade, movimentos em degraus)
- **PERFIL:** SCALPING (5-8/h)

---

## 1. NOME & DESCRIÇÃO
- **Nome:** Step Index Momentum Flash V1.0
- **Descrição:** Focada na Aceleração do Momentum do Step Index. O Step Index se move em "bursts" rápidos. O MACD Histogram é a derivada do MACD, e sua expansão rápida ("Flash") sinaliza a entrada de volume agressivo. A estratégia entra na segunda barra de expansão do histograma, capturando a energia do movimento antes da exaustão.

---

## 2. INDICADORES (máx 3 - PERFIL SCALPING)
1. **MACD(12, 26, 9)** — Foco no **Histograma**. Mede a distância entre MACD e Signal (aceleração).
2. **EMA(50)** — Filtro de Tendência obrigatório para Step Index.
3. **ATR(14)** — Filtro de Volatilidade. Só opera se o mercado estiver "acordado" (ATR > X).

---

## 3. REGRAS DE ENTRADA CALL
Condições (AND):
1. **Flash de Momentum:** Histograma > 0 E (Histograma Atual > Histograma Anterior * 1.3). Crescimento de 30% em 1 candle.
2. **Tendência:** Preço > EMA(50).
3. **Consistência:** Candle atual é Verde (Close > Open).
4. **Volume/Volatilidade:** ATR(14) acima da média recente (Mercado ativo).

---

## 4. REGRAS DE ENTRADA PUT
Condições (AND):
1. **Flash de Momentum:** Histograma < 0 E (Histograma Atual < Histograma Anterior * 1.3). (Valores negativos, mais negativo).
2. **Tendência:** Preço < EMA(50).
3. **Consistência:** Candle atual é Vermelho.
4. **Volume/Volatilidade:** ATR(14) ativo.

---

## 5. EXPIRATION
- **1 minuto (Scalp Puro)**
- Justificativa: O "Flash" de momentum no Step Index dura poucos ticks antes de uma consolidação/degrau. A entrada deve ser explosiva.

---

## 6. FREQUENCY TUNING (PARA ATINGIR 8 SINAIS/HORA)

**Perfil SCALPING:**
- O multiplicador de expansão (1.3x) calibra a frequência.
- 1.5x (50%) é muito restritivo. 1.3x (30%) pega o início da aceleração.
- Step Index produz muitos candles direcionais seguidos.
- **Re-Entry:** Permitir entrar em múltiplos flashes seguidos na mesma tendência? Sim, mas com limite (Max 3).

---

## 7. FILTROS POR TIER 3 (AGGRESSIVE)
- **Zero Cross Ignored:** Não espera cruzar o zero. Opera a expansão em qualquer nível (desde que a favor da EMA50).
- **Early Exit:** Não aplicável em Binary.
- **Min confidence:** 0.60.

---

## 8. CONFIDENCE SCORE (0-100)
```
Base: 50
+20: Expansão > 50% (Histograma explodindo, Flash forte)
+10: Afastamento da EMA(50) saudável (nem colado, nem esticado demais)
+10: Candle Marubozu (Corpo cheio)
-20: Divergência de MACD (Preço sobe, Histograma desce) - Filtro Crítico.
-30: ATR muito baixo (Mercado Morto)

Threshold: Executar se score >= 60
```

---

## 9. BACKTESTING MENTAL
- **Win rate esperado:** 60-65% (Agressivo).
- **Risco:** Ruído. Histograma cresce e retrai no mesmo candle?
- **Defesa:** Ler o valor no FECHAMENTO do candle (tick final).
- **Profit factor estimado:** 1.30.
- **Frequência real esperada:** Alta.

---

## 10. PONTOS FRACOS
1. **Whipsaw do MACD:** Em range, histograma oscila +/- sem direção.
2. **Filtro EMA:** Bloqueia trades contra a tendência macro, essencial.
3. **Lag:** MACD é lagging. O Flash tenta antecipar a continuidade, mas se for o final do movimento, loss.

---

## 11. JUSTIFICATIVA TÉCNICA
**Edge capturado:** Momentum Acceleration.
Lei de Newton aplicada ao mercado: Um objeto (preço) em aceleração tende a permanecer em movimento até que uma força oposta atue. O Histograma mostra a aceleração líquida.

---

## 12. PSEUDOCÓDIGO ESTRUTURADO
```python
class Strategy_15_MACDFlash:
    def __init__(self):
        self.expansion_threshold = 1.3
        
    def check_entry(self, candles, market_state):
        macd, signal, hist = macd(candles)
        ema = ema(candles, 50)
        
        # Trend
        if price > ema:
             # Call Logic
             if hist[-1] > 0 and hist[-2] > 0:
                 if hist[-1] > hist[-2] * 1.3:
                      return CALL
                      
        # Put Logic
        # ...
        
        return None
```

---

**⚡ STATUS: FASE 1 COMPLETA — Pronta para Fase 2**

# 📋 FASE 1: GERAÇÃO (Quant Trader) - ESTRATÉGIA #4

## CRIAÇÃO DE ESTRATÉGIA #4 - Double Top Sniper

**Quant Trader Sênior - Especialista em Price Action & Synthetic Indices**

---

### DADOS DA MATRIZ:
- **ID**: 4
- **Nome**: Double Top Sniper
- **Categoria**: Reversal
- **Frequência alvo**: 2 sinais/hora
- **Win rate alvo**: 71%
- **Tier**: 1 (Conservative)
- **Regime ideal**: Universal
- **Asset**: Boom1000

---

## 1. NOME & DESCRIÇÃO

**Nome**: Double Top Sniper V1.0

**Descrição**: Identifica padrões clássicos de "Topo Duplo" (M-pattern) e "Fundo Duplo" (W-pattern) com alta precisão no Boom1000, utilizando Fractal Highs/Lows para definição de estrutura e RSI para confirmação de divergência no segundo toque.

---

## 2. INDICADORES (máx 4)

1. **Fractals** (Bill Williams) - Para identificar topos e fundos swing points
2. **RSI(14)** - Para detectar divergência no segundo topo/fundo
3. **Bollinger Bands(20, 2.5)** - Para confirmar extremos de preço
4. **Volume (Tick)** - Para validar rejeição no segundo toque (se disponível)

---

## 3. REGRAS DE ENTRADA CALL (DOUBLE BOTTOM)

**Condições EXATAS:**

- **Estrutura**: Preço forma um Fractal Low (Fundo 1), sobe, e retorna para testar a mesma região.
- **Zona de Teste**: Preço atual toca a zona do Fundo 1 (tolerância de +/- 5 pips ou 0.1% do preço).
- **Filtro de Rejeição**: Candle atual mostra rejeição (wick inferior) ao tocar a zona.
- **Confirmação RSI**: RSI(14) no segundo fundo é MAIOR que no primeiro fundo (Divergência Bullish).
- **Gatilho**: Fechamento de candle de reversão (Hammer, Bullish Engulfing) na zona de suporte.

---

## 4. REGRAS DE ENTRADA PUT (DOUBLE TOP)

**Condições EXATAS:**

- **Estrutura**: Preço forma um Fractal High (Topo 1), desce, e retorna para testar a mesma região.
- **Zona de Teste**: Preço atual toca a zona do Topo 1 (tolerância de +/- 5 pips ou 0.1% do preço).
- **Filtro de Rejeição**: Candle atual mostra rejeição (wick superior) ao tocar a zona.
- **Confirmação RSI**: RSI(14) no segundo topo é MENOR que no primeiro topo (Divergência Bearish).
- **Gatilho**: Fechamento de candle de reversão (Shooting Star, Bearish Engulfing) na zona de resistência.

---

## 5. EXPIRATION

**Expiration**: 3 a 5 minutos (180-300 segundos)

**Justificativa**: Padrões de reversão estrutural (Double Top/Bottom) no Boom1000 levam tempo para completar o "neckline break" ou a rejeição inicial. Uma expiração muito curta (1 min) pode sofrer com a volatilidade do teste de nível. 3-5 minutos permite que a reversão se afaste da zona de perigo.

---

## 6. FREQUENCY TUNING (PARA ATINGIR 2 SINAIS/HORA)

**Perfil**: CONSERVATIVE (2 sinais/hora)

**Ajustes implementados:**

- **Fractal Lookback**: Usar últimos 50 candles para identificar o Topo/Fundo 1 relevante.
- **Tolerância de Zona**: Estrita (+/- 3 pips). Se o preço não tocar ou romper muito, ignora. Isso reduz drasticamente os sinais, focando na precisão "Sniper".
- **Divergência Obrigatória**: O filtro de RSI elimina "testes fracos" onde o momentum ainda é forte na direção do rompimento.
- **Filtro de Bandas**: O segundo toque deve furar ou tocar a BB(2.5) para garantir que é um extremo estatístico.

**Estimativa de Frequência**: O Boom1000 faz estruturas de reversão claras. Com a exigência de divergência e toque na BB, esperamos filtrar 80% dos topos duplos "comuns", deixando apenas os de alta probabilidade. ~1.5 a 2.5 sinais/hora é realista.

---

## 7. FILTROS POR TIER

**TIER 1 (CONSERVATIVE) - Implementação:**

✅ **Regime filter (Universal)**: Funciona bem lateralizado (range trading) e em reversões de tendência. Evitar apenas tendências fortíssimas sem pausas (o filtro de divergência já ajuda aqui).
✅ **Volatility filter**: Evitar momentos de baixíssima volatilidade (flat market) onde os padrões falham por falta de interesse. ATR mínimo exigido.
✅ **RSI Divergence**: OBRIGATÓRIO (Tier 1). Sem divergência, é apenas um teste de resistência "cego". Com divergência, é exaustão.
✅ **Pattern Quality**: O segundo topo/fundo não pode romper o primeiro por mais de X pips (stop hunt falso rompimento é aceitável se voltar rápido, mas rompimento real cancela).
✅ **Min confidence**: 0.85 (Muito alta exigência).

---

## 8. CONFIDENCE SCORE (0-100)

**Sistema de pontuação:**

```
Base: 50

ADIÇÕES (+):
+20: Divergência de RSI Clara (diferença > 5 pontos)
+15: Padrão de Candle Perfeito no 2º Toque (Pinbar/Engulfing)
+10: Segundo Toque é um "Falso Rompimento" (wick fura, corpo fecha dentro) - Liquidity Grab
+10: Toque na Bollinger Band Superior/Inferior (2.5 desvios)
+5: Nível de Suporte/Resistência coincide com número redondo (psychological level)

PENALIDADES (-):
-20: Sem Divergência (Dealbreaker para Tier 1, zera o score ou reduz drasticamente)
-10: Segundo toque muito tímido (não chega perto o suficiente)
-10: Consolidação feia no meio do padrão (estrutura suja)
-5: Contra tendência macro muito forte (EMA 200)

Threshold: Executar se score >= 85
```

---

## 9. BACKTESTING MENTAL

**Análise estatística baseada em propriedades do Boom1000:**

- **Win rate esperado**: 70-75% nos setups "Sniper" (com divergência e rejeição).
- **Risco**: Entrar contra a tendência é sempre perigoso no Boom1000 (spikes). O "Double Top" (PUT) é mais seguro que o "Double Bottom" (CALL) se estivermos falando de evitar os Spikes explosivos contra a posição, mas no Boom1000 os Spikes são pra CIMA.
  - **Atenção Crítica**: Calls no Boom1000 pegam a favor dos Spikes? Não necessariamente. Mas Puts jogam contra os Spikes.
  - **Estratégia Sniper**: Devemos ter cuidado extra com PUTs no Boom1000. Um spike pode estourar o topo duplo instantaneamente.
  - **Mitigação**: Talvez focar mais em CALLs (Double Bottom) aproveitando a natureza "Buy" do Boom, ou usar um stop loss virtual (sair se um spike ocorrer)?
  - **Revisão Estratégica**: O padrão funciona para ambos, mas a expiração de 3-5 min absorve pequenos spikes contra, desde que a estrutura segure.

- **Frequência**: Baixa, mas alta qualidade.

---

## 10. PONTOS FRACOS

1. **Rompimento de momentum**: Se o preço vier com muita força (news, big player), ele ignora o topo anterior e rompe direto. **Mitigação**: Divergência RSI é a chave para evitar isso.
2. **Repintura de Fractal**: Fractals só se confirmam após 2 candles. **Mitigação**: Usar o Fractal "passado" (já confirmado) como referência de nível, não o atual.
3. **Spikes do Boom1000**: Operar PUT (venda) no Boom implica risco de Spike. **Mitigação**: Aceitar o risco estatístico ou focar em setups onde o spike já aconteceu e o preço está revertendo (exaustão).

---

## 11. JUSTIFICATIVA TÉCNICA

O padrão de Topo/Fundo Duplo é uma representação visual da psicologia de mercado: "Tentativa falha de renovar máximas/mínimas". Quando combinado com Divergência de RSI (perda de força intrínseca) e Rejeição de Bollinger (extremo estatístico), temos um cenário de alta probabilidade de reversão à média ou início de nova tendência oposta. No Boom1000, níveis de suporte e resistência são muito respeitados algoritimamente.

---

## 12. PSEUDOCÓDIGO ESTRUTURADO

```python
class Strategy_4_DoubleTopSniper:
    def __init__(self):
        self.id = 4
        self.name = "Double Top Sniper"
        self.tier = 1
        self.asset = "Boom1000"
        self.target_freq = 2
        
        # Params
        self.fractal_lookback = 5 # Padrao
        self.rsi_period = 14
        self.bb_period = 20
        self.bb_std = 2.5
        self.search_window = 50 # Candles para buscar o 1o topo/fundo
        
    def check_entry(self, candles, market):
        # 1. Identificar Estrutura
        # Buscar Fractal High/Low recente (dentro da janela de 50 candles, mas nao muito recente Ex: > 10 candles atras)
        
        last_fractal_high = self.find_last_fractal_high(candles, min_age=10, max_age=50)
        
        # Lógica PUT (Double Top)
        if last_fractal_high:
            current_price = candles[-1].close
            level = last_fractal_high.price
            
            # Preco esta na zona?
            if abs(current_price - level) < self.calculate_tolerance(candles):
                # Filtro 1: BB Touch
                if not self.touched_bb_upper(candles[-1]): return None
                
                # Filtro 2: Candle Rejection (Wick)
                if not self.has_upper_wick_rejection(candles[-1]): return None
                
                # Filtro 3: Divergencia RSI (CRUCIAL)
                rsi_now = calc_rsi(candles)[-1]
                rsi_prev = last_fractal_high.rsi_value
                
                if rsi_now < rsi_prev: # Divergencia Bearish (Preco igual/alto, RSI menor)
                    # Gatilho
                    if self.is_bearish_reversal_candle(candles[-1]):
                         return SIGNAL_PUT
                         
        # Lógica CALL (Double Bottom) - similar, invertida
        # ...
        
        return None
```

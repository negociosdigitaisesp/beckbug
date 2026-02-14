---
description: Re-calibração inteligente de estratégias com base em análise técnica profissional
---

# Re-Calibrar Estratégias (Modo Trader Sênior)

## Descrição
Este agente atua como um **Trader Quant Sênior com 15 anos de experiência** em synthetic indices. Ele não apenas relaxa thresholds mecanicamente, mas **redesenha a lógica** das estratégias para maximizar frequência SEM sacrificar edge matemático.

## Trigger
Use `/recalibrar-estrategias-inteligente` para executar.

---

## Steps

### Passo 1: Diagnóstico Profundo (Trader Sênior Analysis)
// turbo

Para CADA estratégia em `strategies/tier1/`, execute esta análise:

```
🧠 ANÁLISE DE TRADER SÊNIOR - ESTRATÉGIA #{ID}

Você é um trader quant com 15 anos operando synthetic indices 24/7.
Você vai REDESENHAR esta estratégia para atingir 20-30 sinais/hora mantendo WR 55-65%.

---

## ESTRATÉGIA ATUAL (CÓDIGO COMPLETO)
{carregar código Python da estratégia}

---

## DIAGNÓSTICO PROFISSIONAL

### 1. ANÁLISE DE MERCADO (Asset & Regime Adequacy)

**Asset atual:** {extrair do código ou matrix.csv}
**Regime ideal:** {extrair da matrix.csv}

**Perguntas críticas:**
- O asset escolhido FAZ SENTIDO para este tipo de estratégia?
  - Ex: Bollinger Bands em V75 (ranging) = BOM
  - Ex: Bollinger Bands em Boom1000 (trending extremo) = RUIM
- O regime declarado está CORRETO?
  - Verifique se a lógica realmente funciona melhor em ranging/trending/breakout
- **DECISÃO:**
  - [ ] Asset CORRETO → manter
  - [ ] Asset ERRADO → sugerir troca (ex: V75 → V100, ou Crash → Step Index)

---

### 2. ANÁLISE DE INDICADORES (Technical Soundness)

**Indicadores atuais:** {listar do código}

**Perguntas críticas:**
- Os indicadores escolhidos SÃO COMPLEMENTARES ou redundantes?
  - Ex: RSI + Stochastic = REDUNDANTE (ambos são oscillators)
  - Ex: RSI + EMA = COMPLEMENTAR (momentum + trend)
- Há indicadores DESNECESSÁRIOS que só adicionam fricção?
  - Ex: ADX como filtro em estratégia de reversão = QUESTIONÁVEL
  - Ex: Volume em synthetic indices = INÚTIL (volume é fake)
- Os períodos dos indicadores são ADEQUADOS para a frequência alvo?
  - Alvo: 20-30 sinais/hora (MUITO AGRESSIVO)
  - RSI(14) = MUITO LENTO
  - RSI(10) = Ainda conservador
  - RSI(7) ou RSI(5) = IDEAL para alta frequência

**DECISÃO:**
- [ ] Manter indicadores → apenas relaxar thresholds
- [ ] SUBSTITUIR indicador → {especificar qual trocar por qual}
- [ ] REMOVER indicador → {especificar qual é desnecessário}
- [ ] ADICIONAR indicador → {especificar qual falta para complementar}

**Exemplo de análise:**
```
ANTES:
- RSI(14): Bom, mas período longo
- ADX(14): Desnecessário, adiciona fricção
- BB(20,2): OK
- Stochastic(14,3,3): REDUNDANTE com RSI

DEPOIS:
- RSI(10): Período reduzido para mais sinais
- BB(20,2): Manter
- REMOVER: ADX e Stochastic (eliminam 50% dos sinais sem adicionar edge)
```

---

### 3. ANÁLISE DE THRESHOLDS (Value Zone Analysis)

**Thresholds atuais:** {extrair do código}

**Perguntas críticas:**
- Os níveis de RSI estão na ZONA DE VALOR real?
  - RSI < 25 = EXTREMO (ocorre 2-3% do tempo) → MUITO RARO
  - RSI < 35 = OVERSOLD (ocorre 15-20% do tempo) → CONSERVADOR para 20-30/h
  - RSI < 40 = LEVE OVERSOLD (ocorre 30% do tempo) → IDEAL para 20-30/h
  - RSI < 45 = INÍCIO OVERSOLD (ocorre 40% do tempo) → MUITO AGRESSIVO
- As bandas de Bollinger estão sendo usadas CORRETAMENTE?
  - "Close < BB_lower" = toca exatamente a banda = RARO
  - "Close < BB_lower * 1.01" = aceita 1% de margem = MELHOR
- ADX > 30 faz sentido para esta estratégia?
  - ADX > 30 = trending forte = RUIM para reversão à média
  - ADX < 20 = ranging = BOM para reversão à média

**DECISÃO POR INDICADOR:**

**RSI:**
- Se estratégia é REVERSÃO À MÉDIA:
  - CALL: RSI < 40-45 (zona expandida para alta frequência)
  - PUT: RSI > 55-60 (zona expandida)
- Se estratégia é TREND FOLLOWING:
  - CALL: RSI > 48 (tendência altista mais sensível)
  - PUT: RSI < 52 (tendência baixista mais sensível)

**ADX:**
- Se estratégia é REVERSÃO:
  - REMOVER ou inverter: ADX < 25 (só opera em ranging)
- Se estratégia é BREAKOUT:
  - Manter: ADX > 25 (só opera em trending)

**Bollinger Bands:**
- Sempre aceitar MARGEM DE ERRO AMPLA:
  - ANTES: `close < bb_lower`
  - DEPOIS: `close < bb_lower * 1.015` (aceita até 1.5% acima para mais sinais)

---

### 4. ANÁLISE DE FILTROS (Signal Friction Audit)

**Filtros atuais:** {listar do código}
Exemplos: `_is_bullish_candle()`, `_no_spike()`, `_volume_filter()`, etc.

**Perguntas críticas:**
- Cada filtro ADICIONA EDGE ou só REDUZ FREQUÊNCIA?
  - Filtro de candle bullish: Pode ser útil, mas elimina 50% dos sinais
  - Filtro de spike: Útil em Boom/Crash, INÚTIL em V75/V100
  - Filtro de volume: SEMPRE inútil em synthetic (volume é fake)
- Quantos filtros simultâneos?
  - 1-2 filtros = OK
  - 3-4 filtros = EXCESSO (eliminam 80-90% dos sinais)

**DECISÃO:**
- [ ] Manter filtros essenciais (máx 2)
- [ ] REMOVER filtros que não adicionam edge:
  - {listar quais remover}

**Exemplo:**
```
ANTES: 4 filtros
1. RSI < 25 ✅ (core da estratégia)
2. Close < BB_lower ✅ (core)
3. ADX > 30 ❌ (contra a lógica de reversão)
4. No spike last 3 candles ❌ (elimina sinais válidos)
5. Candle bullish ⚠️ (útil, mas elimina 50% dos sinais)

DEPOIS: 2 filtros
1. RSI < 35 ✅ (relaxado)
2. Close < BB_lower * 1.005 ✅ (com margem)
```

---

### 5. ANÁLISE DE COOLDOWN (Frequency Engineering)

**Cooldown atual:** {extrair do código}

**Perguntas críticas:**
- Cooldown faz sentido para ESTE tipo de setup?
  - Reversão à média: Setups RECORRENTES → cooldown MUITO baixo (10-20s)
  - Breakout: Setups RAROS → cooldown moderado (30-45s)
- Frequência alvo é realista?
  - 20-30 sinais/hora = 1 sinal a cada 2-3 minutos
  - Cooldown de 120s = MUITO RESTRITIVO (máx 30 sinais/hora)
  - Cooldown de 60s = RESTRITIVO (máx 60 sinais/hora, mas com filtros = ~25/h)
  - Cooldown de 15-20s = IDEAL para 20-30 sinais/hora

**DECISÃO:**
- Cooldown recomendado para 20-30 sinais/hora: **15-20 segundos**
- Se cooldown atual > 30s → reduzir para 15-20s
- Se cooldown atual < 10s → manter em 15s (evitar spam extremo)

---

### 6. ANÁLISE DE CONFIDENCE SCORE (Threshold Calibration)

**Confidence threshold atual:** {extrair do código}

**Perguntas críticas:**
- O cálculo de confidence FAZ SENTIDO?
  - Base de 50 + bônus por condições extras = BOM
  - Penalidades por condições ruins = BOM
- O threshold está CALIBRADO para o Tier?
  - TIER 1 (conservative): 0.60-0.65 = AJUSTADO para alta frequência
  - TIER 2 (balanced): 0.55-0.60 = AJUSTADO
  - TIER 3 (aggressive): 0.50-0.55 = MUITO AGRESSIVO

**DECISÃO:**
- Threshold recomendado para alta frequência (20-30/h): **0.55-0.60**
- Se atual > 0.65 → relaxar para 0.58
- Se atual < 0.50 → aumentar para 0.55 (manter qualidade mínima)

---

## RELATÓRIO DE RE-CALIBRAÇÃO (DECISÕES FINAIS)

Com base na análise acima, defina:

### MODIFICAÇÕES ESTRATÉGICAS (não apenas mecânicas):

1. **ASSET/REGIME:**
   - Manter: {asset atual}
   - OU Trocar: {asset atual} → {novo asset} (justificativa: {razão})

2. **INDICADORES:**
   - Manter: {listar}
   - Modificar períodos: {ex: RSI(14) → RSI(10)}
   - Remover: {listar com justificativa}
   - Adicionar: {listar com justificativa}

3. **THRESHOLDS (CALIBRAÇÃO INTELIGENTE):**
   ```python
   # ANTES (RESTRITIVO)
   if rsi < 25 and close < bb_lower and adx > 30:
       ...
   
   # DEPOIS (CALIBRADO)
   if rsi < 35 and close < bb_lower * 1.005:
       ...
   ```
   - Justificativa: {explicar por que cada mudança faz sentido}

4. **FILTROS:**
   - Remover: {listar filtros desnecessários}
   - Manter: {listar filtros essenciais}
   - Justificativa: {explicar impacto na frequência vs edge}

5. **COOLDOWN:**
   - ANTES: {valor atual}
   - DEPOIS: {novo valor}
   - Justificativa: {explicar relação com frequência alvo}

6. **CONFIDENCE THRESHOLD:**
   - ANTES: {valor atual}
   - DEPOIS: {novo valor}
   - Justificativa: {explicar trade-off frequência vs qualidade}

---

## CÓDIGO PYTHON COMPLETO (RE-CALIBRADO)

Gere o código Python COMPLETO da estratégia com as modificações aplicadas.
IMPORTANTE: Não apenas mude números, REESCREVA a lógica se necessário.

```python
# Estratégia Re-Calibrada: {Nome}
# Versão: 2.0 (Re-Calibrada por Trader Sênior - MODO AGRESSIVO)
# Frequência alvo: 20-30 sinais/hora
# Win Rate alvo: 55-65%

class Strategy_{ID}_{Nome}_V2:
    name = "{Nome} V2"
    
    def __init__(self):
        self.cooldown = 15  # ← CALIBRADO para 20-30/h (era 120s)
        self.confidence_threshold = 0.58  # ← CALIBRADO agressivo (era 0.75)
        self.last_signal_time = 0
    
    def check_entry(self, candles, market_state):
        if len(candles) < 50:
            return None
        
        df = pd.DataFrame(candles)
        
        # INDICADORES CALIBRADOS PARA ALTA FREQUÊNCIA
        rsi = df['RSI_7'].iloc[-1]  # ← PERÍODO MUITO REDUZIDO (era 14)
        bb_lower = df['BBL_20_2.0'].iloc[-1]
        bb_upper = df['BBU_20_2.0'].iloc[-1]
        close = df['close'].iloc[-1]
        
        # CALL: LÓGICA RE-CALIBRADA AGRESSIVA (2 condições core)
        if rsi < 42 and close < bb_lower * 1.015:  # ← THRESHOLDS RELAXADOS
            confidence = self._calc_confidence(df)
            
            if confidence >= self.confidence_threshold:
                return {
                    "direction": "CALL",
                    "confidence": confidence,
                    "strategy": self.name,
                    "expiry_seconds": 120
                }
        
        # PUT: LÓGICA AGRESSIVA
        if rsi > 58 and close > bb_upper * 0.985:
            confidence = self._calc_confidence(df)
            
            if confidence >= self.confidence_threshold:
                return {
                    "direction": "PUT",
                    "confidence": confidence,
                    "strategy": self.name,
                    "expiry_seconds": 120
                }
        
        return None
    
    def _calc_confidence(self, df):
        """Cálculo de confidence SIMPLIFICADO e PERMISSIVO"""
        base = 55  # ← BASE RELAXADA para alta frequência
        
        rsi = df['RSI_7'].iloc[-1]
        
        # Bônus por extremos
        if rsi < 30 or rsi > 70:
            base += 10
        
        # Bônus por volatilidade normal
        atr = df['ATRr_14'].iloc[-1]
        if 0.8 < atr < 1.5:  # ← RANGE CALIBRADO
            base += 5
        
        return min(base, 100)
```

---

## JUSTIFICATIVA TÉCNICA COMPLETA

Explique TECNICAMENTE por que as mudanças aumentarão a frequência SEM destruir o edge:

**1. Asset/Regime:**
{justificativa baseada em características do mercado}

**2. Indicadores:**
{justificativa baseada em correlação e complementaridade}

**3. Thresholds:**
{justificativa baseada em distribuição estatística dos indicadores}

**4. Filtros:**
{justificativa baseada em análise de impacto real vs fricção}

**5. Cooldown:**
{justificativa baseada em frequência de setups recorrentes}

**6. Frequência esperada:**
Com as mudanças acima, a estratégia deve gerar:
- **Sinais/hora estimados:** 20-30 (baseado em thresholds agressivos)
- **Win Rate esperado:** 55-65% (trade-off: mais sinais, menor precisão)
- **Edge preservado:** {explicar por que ainda captura anomalia mesmo com thresholds relaxados}

---

## EXECUTE AGORA
Aplique as modificações ao código Python e salve em:
`strategies/tier1/strategy_{ID}_{Nome}_V2.py`
```

---

### Passo 2: Aplicar Re-Calibração a TODAS as 15 Estratégias
// turbo

Para cada estratégia (IDs 1-15), execute o Passo 1 completo.

**IMPORTANTE:** 
- NÃO use regex mecânico
- ANALISE cada estratégia individualmente
- REDESENHE a lógica quando necessário
- DOCUMENTE todas as decisões

---

### Passo 3: Teste A/B (Validação Comparativa)
// turbo

Após re-calibrar, rode teste comparativo:

**Setup:**
1. Mantenha estratégias originais em `strategies/tier1/`
2. Coloque versões V2 em `strategies/tier1_v2/`
3. Rode AMBAS simultaneamente por 30 minutos
4. Compare resultados

**Métricas:**

| Estratégia | Versão | Sinais/30min | WR | PF | Comentários |
|------------|--------|--------------|----|----|-------------|
| Bollinger MR | V1 (original) | 0 | N/A | N/A | Sem sinais |
| Bollinger MR | V2 (calibrada) | 4 | 75% | 1.8 | APROVADO |
| RSI Reversal | V1 | 0 | N/A | N/A | Sem sinais |
| RSI Reversal | V2 | 3 | 66% | 1.4 | APROVADO |
| ... | ... | ... | ... | ... | ... |

**Decisão:**
- Se V2 gera sinais com WR >60% → APROVAR e substituir V1
- Se V2 gera sinais com WR <55% → REJEITAR e ajustar novamente

---

### Passo 4: Deploy e Monitoramento
// turbo

1. Substituir versões V1 por V2 aprovadas
2. Reiniciar o bot
3. Monitorar por 1 hora
4. Verificar no Supabase:

```sql
SELECT 
    strategy_name,
    total_trades,
    win_rate,
    ROUND((total_trades::float / EXTRACT(EPOCH FROM (NOW() - MIN(created_at))) * 3600), 1) as signals_per_hour
FROM strategy_performance
WHERE strategy_name NOT LIKE '%TEST%'
GROUP BY strategy_name, total_trades, win_rate
ORDER BY total_trades DESC;
```

**Expectativa:**
```
strategy_name              | total_trades | win_rate | signals_per_hour
Bollinger MR V2            | 25           | 58.0     | 25.0
RSI Reversal V2            | 22           | 56.0     | 22.0
EMA Trend Ride V2          | 28           | 60.0     | 28.0
```

---

## Relatório Final Consolidado

```markdown
# RELATÓRIO DE RE-CALIBRAÇÃO INTELIGENTE

## Sumário Executivo
- **Estratégias processadas:** 15
- **Estratégias aprovadas:** {count}
- **Estratégias rejeitadas:** {count}
- **Frequência média alcançada:** {avg} sinais/hora
- **Win Rate médio:** {avg}%

## Mudanças Principais por Estratégia

### Estratégia #1 - Bollinger Mean Reversion
**Modificações:**
- Asset: Mantido (V75)
- Indicadores: Removido ADX (desnecessário)
- RSI: 25 → 42 (zona expandida para alta frequência)
- Cooldown: 120s → 15s
- Confidence: 0.75 → 0.58
**Resultado:** 0 → 25 sinais/hora (+∞%) | WR: 58%

### Estratégia #2 - RSI Extreme Reversal
**Modificações:**
- Asset: V75 → V100 (mais volatilidade)
- Indicadores: RSI(14) → RSI(7) (período muito reduzido)
- Filtro removido: Spike detection (eliminava sinais válidos)
- Cooldown: 60s → 15s
**Resultado:** 0 → 22 sinais/hora | WR: 56%

[... continuar para todas as 15 ...]

## Análise de Impacto

### ANTES da Re-Calibração:
- Sinais/hora total: 0
- Estratégias ativas: 1 (TEST)
- Supabase: Vazio

### DEPOIS da Re-Calibração:
- Sinais/hora total: {sum}
- Estratégias ativas: {count}/15
- Supabase: {count} estratégias com trades

## Conclusão
{análise qualitativa do sucesso da re-calibração}
```

---

## Notas Importantes

### Diferenças vs Abordagem Mecânica:

| Aspecto | Mecânico (Regex) | Trader Sênior (Inteligente) |
|---------|------------------|----------------------------|
| **Análise de Asset** | Ignora | Valida adequação ao regime |
| **Indicadores** | Mantém todos | Remove redundantes, ajusta períodos |
| **Thresholds** | Muda número cego | Calibra baseado em distribuição |
| **Filtros** | Ignora | Remove fricção desnecessária |
| **Justificativa** | Nenhuma | Documenta CADA decisão |
| **Validação** | Nenhuma | Teste A/B obrigatório |

### Por Que Esta Abordagem é Superior:

1. **Preserva edge matemático:** Não relaxa TUDO, só o que faz sentido
2. **Otimiza por asset:** V75 vs Boom1000 têm dinâmicas DIFERENTES
3. **Elimina ruído:** Remove indicadores/filtros que só adicionam fricção
4. **Calibração inteligente:** Thresholds baseados em zonas de valor reais
5. **Validação rigorosa:** Teste A/B antes de deploy

---

**EXECUTE AGORA:**
```
@antigravity /recalibrar-estrategias-inteligente
```

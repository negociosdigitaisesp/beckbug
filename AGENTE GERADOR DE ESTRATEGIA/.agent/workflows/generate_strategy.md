# Generate Trading Strategy Workflow

## Description
Automated 3-phase strategy generation system based on "FRAMEWORK OTIMZADO".
Creates validated trading strategies through Quant Trader → Devil's Advocate → Risk Manager pipeline.

## Trigger
Use `/generate-strategy [ID] [TIER]` to start

## Steps

### Step 1: Load Strategy Blueprint from Matrix
// turbo
- Read `matrix.csv` file
- Extract strategy data for ID [ID]
- Load: Name, Category, Freq/h, WR Est., Tier, Regime, Asset

### Step 2: Phase 1 - Quant Trader (Generation)
// turbo
Execute prompt:
```
📋 FASE 1: GERAÇÃO (IA como Quant Trader) - OTIMIZADA
Para CADA estratégia da matriz (execute 45x):
CRIAÇÃO DE ESTRATÉGIA #[ID] - [Nome]

Você é um quant trader sênior especializado em synthetic indices.

DADOS DA MATRIZ:
- ID: {ID}
- Nome: {Nome}
- Categoria: {Categoria}
- Frequência alvo: {Freq/h} sinais/hora
- Win rate alvo: {WR Est.}%
- Tier: {Tier}
- Regime ideal: {Regime}
- Asset: {Asset}

CONTEXTO:
- Mercado: Synthetic indices 24/7
- Timeframe: 1min candles
- Contratos: Higher/Lower, Rise/Fall (payout ~80%)
- Objetivo final: Sistema com 45 estratégias gerando 80-120 sinais/hora

RESTRIÇÕES OBRIGATÓRIAS:
❌ NÃO usar martingale ou gestão progressiva
❌ NÃO basear em padrões de dígitos/sequências passadas
❌ NÃO usar >4 indicadores
✅ DEVE atingir frequência alvo {Freq/h} sinais/hora
✅ DEVE funcionar primariamente em regime {Regime}
✅ DEVE ter lógica matemática/estatística sólida

FORMATO DE RESPOSTA:
1. NOME & DESCRIÇÃO:
   - Nome: [Nome técnico V1.0]
   - Descrição: [1 frase - qual edge captura]

2. INDICADORES (máx 4):
   - Nome - ex: BB(20, 2)
   - Nome
   - [opcional]
   - [opcional]

3. REGRAS DE ENTRADA CALL:
   Condições EXATAS (use operadores lógicos AND/OR):
   - Primária: [ex: close < BB_lower]
   - Secundária: [ex: RSI < 30]
   - Terciária (filtro): [ex: ADX < 25]
   - Confirmação: [ex: candle fecha no terço superior]

4. REGRAS DE ENTRADA PUT:
   [mesmo formato acima]

5. EXPIRATION:
   [1min / 2min] - Justifique a escolha

6. FREQUENCY TUNING (PARA ATINGIR {Freq/h} SINAIS/HORA):
   A. Se alvo é 2-3 sinais/hora (CONSERVATIVE):
      - Thresholds: Tight (ex: RSI <25 não <30)
      - Confirmação obrigatória: SIM
      - Cooldown: 120-180s
   B. Se alvo é 4-5 sinais/hora (BALANCED):
      - Thresholds: Moderate (ex: RSI <30)
      - Confirmação: Recomendada
      - Cooldown: 60-90s
   C. Se alvo é 6-8 sinais/hora (AGGRESSIVE):
      - Thresholds: Loose (ex: RSI <35)
      - Confirmação: Opcional
      - Cooldown: 0-30s
   Como você vai atingir {Freq/h} sinais/hora?
   [Explique ajustes nos thresholds]

7. FILTROS POR TIER:
   - Se TIER 1 (CONSERVATIVE):
     Regime filter: OBRIGATÓRIO (só opera em {Regime})
     Volatility filter: Strict (ATR 0.8x-1.3x média)
     Time filter: Evitar Asian session
     Min confidence: 0.80
   - Se TIER 2 (BALANCED):
     Regime filter: Recomendado
     Volatility filter: Moderate (ATR 0.7x-1.8x)
     Time filter: Opcional
     Min confidence: 0.70
   - Se TIER 3 (AGGRESSIVE):
     Regime filter: Ignorar (opera sempre)
     Volatility filter: Loose (ATR 0.5x-2.5x)
     Time filter: Nenhum
     Min confidence: 0.65
   Baseado no TIER {Tier}, implemente:
   [Liste filtros específicos]

8. CONFIDENCE SCORE (0-100):
   Base: 50
   +15: [condição adicional - ex: volume >média]
   +10: [condição - ex: múltiplos indicadores concordam]
   +10: [condição - ex: próximo de S/R]
   -10: [penalidade - ex: regime não ideal]
   -15: [penalidade - ex: volatilidade anômala]
   Threshold: Executar se score >= [TIER 1: 80 | TIER 2: 70 | TIER 3: 65]

9. BACKTESTING MENTAL:
   - Win rate em regime ideal: [%]
   - Win rate fora do regime: [%]
   - Profit factor estimado: [1.X]
   - Max losing streak: [N] trades
   - Frequência real esperada: [X] sinais/hora

10. PONTOS FRACOS:
    - Falha quando: [situação específica]
    - Falha quando: [situação específica]
    - Deve pausar se: [condição de mercado]

11. JUSTIFICATIVA TÉCNICA:
    Por que essa estratégia captura edge?
    [Explicação matemática/estatística - não aceitar "porque funciona"]

12. PSEUDOCÓDIGO ESTRUTURADO:
    See "FRAMEWORK OTIMZADO.MD" logic for reference.

EXECUTE AGORA: Crie estratégia #{ID} completa e estruturada.
```

- Save output to `temp/strategy_{ID}_phase1.md`

### Step 3: Phase 2 - Devil's Advocate (Attack)
// turbo
- Load `temp/strategy_{ID}_phase1.md`
- Execute prompt:
```
📋 FASE 2: ATAQUE (Devil's Advocate) - OTIMIZADA

DESTRUIÇÃO CRÍTICA - ESTRATÉGIA #{ID}
Você é um trader cético especializado em encontrar FALÁCIAS em estratégias.
Sua missão: DESTRUIR a estratégia abaixo ou APROVÁ-LA com modificações.

ESTRATÉGIA PROPOSTA:
{content from phase1}

ANÁLISE CRÍTICA (8 TESTES):

1. TESTE DA FALÁCIA DO APOSTADOR:
   Assume que eventos independentes influenciam o futuro?
   Ex: "Após 3 vermelhos, maior chance de verde"
   [ ] SIM - REJEITAR imediatamente
   [ ] NÃO - Continuar análise

2. TESTE DE OVERFITTING:
   Parâmetros muito específicos sem justificativa?
   Ex: RSI exatamente em 28.7, BB(19.5, 2.13)
   [ ] SIM - REJEITAR ou simplificar
   [ ] NÃO - OK

3. TESTE DE CURVE FITTING:
   Funciona se mudar 1 parâmetro?
   Ex: BB(20,2) → BB(21,2) = desmorona?
   [ ] FRÁGIL - Precisa ajustar
   [ ] ROBUSTO - OK

4. TESTE DE FREQUÊNCIA REALISTA:
   Alvo: {Freq/h} sinais/hora
   Estimativa sua baseado na lógica: [Y] sinais/hora
   [ ] Muito distante (>50% diferença) - AJUSTAR thresholds
   [ ] Próximo (±20%) - OK

5. TESTE DE TIER ADEQUACY:
   Estratégia classificada como TIER {Tier}
   Win rate esperado: {WR Est.}%
   Frequência: {Freq/h}/hora
   Isso faz sentido?
   TIER 1: WR >68%, freq 2-4/h
   TIER 2: WR 63-68%, freq 3-5/h
   TIER 3: WR 58-63%, freq 5-8/h
   [ ] Classificação errada - Sugerir novo TIER
   [ ] Classificação correta - OK

6. TESTE DE LÓGICA ECONÔMICA:
   Edge capturado tem fundamento matemático/estatístico?
   Ou é só pattern matching?
   [ ] SÓ PATTERN - REJEITAR
   [ ] TEM LÓGICA - Explicar qual

7. TESTE DE EXECUTION REALITY:
   Considera delay de execução?
   Indicadores podem repintar?
   Confirmação de candle evita isso?
   [ ] UTÓPICO - Ajustar
   [ ] REALISTA - OK

8. TESTE DE CORRELAÇÃO:
   Essa estratégia é suficientemente DIFERENTE das outras no TIER?
   Indicadores principais: [listar]
   Se já existe similar: REJEITAR
   Se nova: OK

SCORE FINAL DE VIABILIDADE (0-10):
- Originalidade: [0-10]
- Robustez: [0-10]
- Realismo: [0-10]
- Adequação ao TIER: [0-10]
- Média: [X]/10

VEREDICTO:
[ ] APROVADA (score ≥7) - Pode ir pra Fase 3
[ ] APROVADA COM MODIFICAÇÕES (score 5-6) - Liste mudanças:
    - [Modificação específica]
    - [Modificação específica]
[ ] REJEITADA (score <5) - Motivos:
    - [Motivo crítico]
    - [Motivo crítico]

Se REJEITADA: Sugira UMA modificação que salvaria.
```

- Parse output:
  - If REJEITADA: Stop workflow, log reason
  - If APROVADA COM MODIFICAÇÕES: Apply changes and re-run Phase 1
  - If APROVADA: Continue to Phase 3

- Save to `temp/strategy_{ID}_phase2.md`

### Step 4: Phase 3 - Risk Manager (Validation)
// turbo
- Load `temp/strategy_{ID}_phase2.md`
- Execute prompt:
```
📋 FASE 3: VALIDAÇÃO (Risk Manager) - OTIMIZADA

VALIDAÇÃO FINAL - ESTRATÉGIA #{ID}
Você é risk manager de hedge fund gerenciando sistema de 45 estratégias.
Estratégia #{ID} passou no Devil's Advocate. Validar para produção.

ESTRATÉGIA (versão aprovada/modificada):
{content from phase2}

ANÁLISE DE RISCO:

1. WIN RATE REALISTA:
   Claim da estratégia: {WR Est.}%
   Sua avaliação conservadora: [Y]%
   (Sempre reduza 3-5% do claim)
   Se sua avaliação:
   TIER 1: <68% = REJEITAR
   TIER 2: <63% = REJEITAR
   TIER 3: <58% = REJEITAR

2. PROFIT FACTOR:
   Assumir payout 80%:
   Avg Win = +$8 (stake $10)
   Avg Loss = -$10
   Win Rate = [Y]% (sua avaliação)
   PF = (8 × WR) / (10 × (1-WR))
   PF = [calcule]
   Threshold:
   TIER 1: PF >1.6 = OK
   TIER 2: PF >1.4 = OK
   TIER 3: PF >1.3 = OK

3. MAX DRAWDOWN TEÓRICO:
   Assumir losing streak de:
   TIER 1: 12 trades consecutivos perdidos
   TIER 2: 15 trades
   TIER 3: 20 trades
   Com position size 1%:
   DD = [calcule]%
   Threshold:
   TIER 1: DD <8% = OK
   TIER 2: DD <12% = OK
   TIER 3: DD <18% = OK

4. SHARPE RATIO ESTIMADO:
   Fórmula simplificada:
   SR ≈ (PF - 1) × √(trades/dia) / volatility_factor
   Assumir volatility_factor = 1.5
   Trades/dia = {Freq/h} × 12h = [X]
   SR = [calcule]
   Threshold:
   TIER 1: SR >1.5 = OK
   TIER 2: SR >1.2 = OK
   TIER 3: SR >1.0 = OK

5. FREQUÊNCIA vs TIER:
   Alvo: {Freq/h} sinais/hora
   Tier: {Tier}
   Valida:
   TIER 1: 2-4/h = OK
   TIER 2: 3-5/h = OK
   TIER 3: 5-8/h = OK
   Se fora do range: RECLASSIFICAR tier

6. CORRELAÇÃO COM PORTFOLIO:
   No mesmo TIER, já temos:
   [Liste estratégias similares]
   Se >3 estratégias muito parecidas no TIER: REJEITAR
   Se decorrelacionada: OK

7. ASSET ADEQUACY:
   Asset: {Asset}
   Regime ideal: {Regime}
   Esse asset faz sentido para o regime?
   V75/V100: Ranging/Universal
   Crash/Boom: Volatile/Breakout
   Step Index: Trending

8. STRESS TEST:
   Como estratégia se comporta em:
   Volatilidade extrema (ATR 3x média): [perde/ganha/neutra]
   Trending forte (ADX >40): [comportamento]
   Flat market (range <0.5% por hora): [comportamento]

CHECKLIST FINAL:
[ ] Win rate ≥ threshold do TIER
[ ] Profit factor ≥ threshold
[ ] Max DD ≤ limite do TIER
[ ] Sharpe ≥ threshold
[ ] Frequência dentro do range
[ ] Decorrelacionada no TIER
[ ] Asset adequado ao regime
[ ] Lógica sólida (não gambler's fallacy)

DECISÃO FINAL:
[ ] ✅ APROVAR PARA PRODUÇÃO
[ ] ⚠️ MODIFICAR E RE-VALIDAR:
    Mudanças necessárias:
    - [Específica]
    - [Específica]
[ ] ❌ REJEITAR:
    Motivos críticos:
    - [Motivo]
    - [Motivo]

Se APROVAR:
Gere documentação final em Python (código completo, não pseudo).
```

- Parse decision:
  - If APROVAR: Continue to Step 5
  - If MODIFICAR: Loop back to Phase 1 with changes
  - If REJEITAR: Stop, log reason

- Save to `temp/strategy_{ID}_phase3.md`

### Step 5: Generate Python Code
// turbo
- Execute final prompt for code generation:
```
Estratégia aprovada:
{content from phase3}

Gere código Python COMPLETO para a estratégia {Nome} (ID: {ID}).
O código deve seguir a estrutura de classes padrão do projeto e incluir todos os métodos de ciclo de vida e cálculo de indicadores.
Implemente `check_entry(self, candles, market_state)` e `_calc_confidence(self, candles)` conforme definido.
```

- Save to `strategies/tier{Tier}/strategy_{ID}_{Nome}.py`

### Step 6: Update Progress Tracker
// turbo
- Append to `progress.csv`:
```csv
{ID},{Nome},{Tier},✅,✅,✅,Approved,{timestamp}
```

### Step 7: Summary
- Print summary:
```
✅ Strategy #{ID} - {Nome} completed!
📁 Saved to: strategies/tier{Tier}/strategy_{ID}_{Nome}.py
⏱️ Time: {elapsed_time}
📊 Status: {status}
```

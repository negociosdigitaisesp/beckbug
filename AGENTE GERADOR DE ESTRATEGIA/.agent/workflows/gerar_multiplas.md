# Gerar Múltiplas Estratégias em Sequência

## Descrição
Gera múltiplas estratégias automaticamente, uma após a outra, com intervalo de espera entre cada execução.

## Trigger
Use `/gerar-multiplas [IDs] [TIER]` para executar.

Exemplo: `/gerar-multiplas 1,2,3,4,5 1` (gera estratégias 1-5 do Tier 1)

## Steps

### Passo 1: Validar Input
// turbo
- Extrair lista de IDs do parâmetro [IDs] (separados por vírgula)
- Validar que todos os IDs existem na `matrix.csv`
- Contar total de estratégias a processar

### Passo 2: Loop de Geração
// turbo
Para cada ID na lista:

1. **Executar workflow completo**:
   ```
   @antigravity /gerar-estrategia {ID} {TIER}
   ```

2. **Aguardar conclusão (BLOQUEANTE)**:
   - 🛑 **CRÍTICO: NÃO iniciar a próxima até que a atual termine 100%.**
   - O comando `/gerar-estrategia` inclui um teste ao vivo de 5 minutos na Deriv.
   - **Você DEVE esperar** até que o arquivo de relatório final exista: `temp/deriv_test_strategy_{ID}.txt`
   - Verifique também se o código Python foi criado: `strategies/tier{TIER}/strategy_{ID}_*.py`

3. **Intervalo entre estratégias**:
   - Aguardar 30 segundos ADICIONAIS após a conclusão
   - Motivo: Garantir desconexão limpa da API antes da próxima strat

4. **Log de progresso**:
   ```
   📊 Progresso: {current}/{total} estratégias concluídas
   ⏱️ Tempo decorrido: {elapsed}
   ⏳ Próxima estratégia em 30s...
   ```

### Passo 3: Relatório Final Consolidado
// turbo
Após processar todas as estratégias:

```
✅ GERAÇÃO EM LOTE CONCLUÍDA!

📊 Estatísticas:
   - Total processado: {total}
   - Sucesso: {success_count}
   - Falhas: {failure_count}
   - Tempo total: {total_time}

📁 Arquivos gerados:
{list_of_generated_files}

❌ Falhas (se houver):
{list_of_failed_strategies}
```

---

## Exemplo de Uso

### Gerar estratégias 1-5 (Tier 1):
```
@antigravity /gerar-multiplas 1,2,3,4,5 1
```

### Gerar todas as estratégias Tier 1 (IDs 1-15):
```
@antigravity /gerar-multiplas 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15 1
```

### Gerar estratégias Tier 2 (IDs 16-30):
```
@antigravity /gerar-multiplas 16,17,18,19,20,21,22,23,24,25,26,27,28,29,30 2
```

---

## Notas Importantes

- **Tempo estimado**: ~8-10 minutos por estratégia (incluindo teste Deriv de 5min)
- **Intervalo entre estratégias**: 30 segundos
- **Execução totalmente automatizada**: Não requer intervenção manual
- **Logs salvos**: Cada estratégia gera seus próprios logs em `temp/`

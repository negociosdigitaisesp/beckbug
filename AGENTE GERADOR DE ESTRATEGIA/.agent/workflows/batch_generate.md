# Batch Generate All 45 Strategies

## Description
Processes entire matrix and generates all 45 strategies sequentially.

## Trigger
Use `/batch-generate-all` to start

## Steps

### Step 1: Load Matrix
// turbo
- Read `matrix.csv`
- Count total strategies (should be 45)

### Step 2: Generate TIER 1 (IDs 1-15)
// turbo
For each ID in 1-15:
  - Execute `/generate-strategy {ID} 1`
  - Wait for completion
  - Log progress

### Step 3: Generate TIER 2 (IDs 16-33)
// turbo
For each ID in 16-33:
  - Execute `/generate-strategy {ID} 2`
  - Wait for completion
  - Log progress

### Step 4: Generate TIER 3 (IDs 34-45)
// turbo
For each ID in 34-45:
  - Execute `/generate-strategy {ID} 3`
  - Wait for completion
  - Log progress

### Step 5: Generate Summary Report
// turbo
- Count approved strategies
- Count rejected strategies
- Calculate total time
- Generate `FINAL_REPORT.md`:

```markdown
# Strategy Generation Report

## Summary
- Total strategies: 45
- Approved: {count}
- Rejected: {count}
- Total time: {hours}h {minutes}m

## TIER 1 (Conservative)
- Generated: {count}/15
- Avg frequency: {avg} signals/hour
- Avg win rate: {avg}%

[... similar for TIER 2 and 3 ...]

## Failed Strategies
- #{ID} - {Name}: {reason}
[...]
```

### Step 6: Correlation Analysis
// turbo
- Run Python script to check correlation matrix
- Flag any strategies with correlation >0.5
- Save to `correlation_matrix.csv`

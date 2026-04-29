---
name: forecast-accuracy-tracking
description: Track forecast accuracy over time — measure forecast vs actuals, identify systematic biases, improve forecasting processes, and build a culture of accountability.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, FP&A, Forecast Accuracy, Variance Analysis, Forecasting, Continuous Improvement]
    related_skills:
      - revenue-forecasting
      - budget-creation-management
      - cash-forecasting
      - scenario-planning
      - board-reporting
---

# Forecast Accuracy Tracking

Measure how good the company's forecasts actually are. Track forecast vs actuals over time, identify where and why we're consistently wrong, and improve the forecasting process. Goal: forecasts get more accurate over time, not less, and the business learns from its mistakes.

## When to use

- "How accurate were our forecasts?"
- "Track forecast vs actuals over time"
- "Why were we off last quarter?"
- "Improve our forecasting process"
- "What's our forecast track record?"
- "Analyze forecast bias"

## Key Metrics

### Forecast Error (FE)

```
Forecast Error = Actual - Forecast
```

Sign matters: positive = we underestimated (conservative), negative = we overestimated (optimistic).

### Absolute Percentage Error (APE)

```
APE = |Actual - Forecast| / |Actual|
```

### Mean Absolute Percentage Error (MAPE)

```
MAPE = Average of APEs across all periods / categories
```

- **MAPE < 10%**: excellent forecasting
- **MAPE 10-25%**: decent — room for improvement
- **MAPE 25-50%**: concerning — systematic issues likely
- **MAPE > 50%**: forecasting is essentially guessing

### Forecast Bias

```
Bias = Average of (Forecast - Actual) / Actual
```

- **Bias > 0**: consistently overestimating (optimistic)
- **Bias < 0**: consistently underestimating (conservative)
- **Target**: bias close to 0, with random (not systematic) errors

## Workflow

### 1. Collect Historical Forecasts

For each forecasting exercise, record:
- What was forecast (revenue, costs, cash, headcount, specific metric).
- When it was forecast (date).
- What period it covers (month, quarter, year).
- The forecast value.
- The actual value (once known).

### 2. Calculate Accuracy by Horizon

Forecasts get worse the further out they look:

| Forecast Horizon | MAPE (Revenue) | MAPE (Costs) | MAPE (Cash) |
|---|---|---|---|
| 1 month out | 5% | 3% | 2% |
| 3 months out | 15% | 10% | 12% |
| 6 months out | 25% | 18% | 22% |
| 12 months out | 40% | 30% | 35% |

### 3. Identify Systematic Errors

Where are we consistently wrong?

| Category | Bias Direction | Magnitude | Root Cause Hypothesis |
|---|---|---|---|
| New logo revenue | Overestimate | ~30% too high | Overly optimistic pipeline conversion rates |
| Churn | Underestimate | ~20% too low | Not factoring in seasonal churn patterns |
| Engineering hiring | Overestimate | ~40% too high | Assuming hiring happens at plan, but it's always slower |
| AWS costs | Underestimate | ~15% too low | Growth-driven usage increasing faster than modeled |

### 4. Root Cause Analysis

For each material variance (>10% or >$10k):

1. **Was the assumption wrong, or was there an unforeseeable event?**
2. **Structural issue** (the model is wrong) or **execution issue** (the model was right but we didn't execute)?
3. **Did we ignore a known risk** that materialized?

### 5. Process Improvements

Based on findings, recommend changes:

| Finding | Recommendation |
|---|---|
| New logo forecast consistently 30% too high | Reduce pipeline conversion rates by 25% across all stages in the model |
| Churn always worse than forecast | Add a 1-2% "unexpected churn" buffer to every forecast |
| Hiring always slower than plan | Cap hiring at 70% of plan for forecasting purposes |
| Enterprise sales cycles getting longer | Update cycle time assumptions quarterly, not annually |

### 6. Build the Accuracy Dashboard

A rolling 12-month view:

```
===== FORECAST ACCURACY DASHBOARD =====

Revenue Forecast Accuracy (MAPE, last 12 months):
  This month: 8%  |  Q avg: 12%  |  Trend: IMPROVING ↓

Cost Forecast Accuracy (MAPE, last 12 months):
  This month: 5%  |  Q avg: 7%  |  Trend: STABLE →

Cash Forecast Accuracy (MAPE, last 3 months):
  This month: 3%  |  Q avg: 4%  |  Trend: IMPROVING ↓

Current Bias:
  Revenue: -5% (conservative) ✓
  Costs: +2% (slightly optimistic) −
  Headcount: +25% (overly optimistic) ✗

Top Improvement This Quarter:
  Adjusted pipeline model → revenue MAPE improved from 18% to 12%
```

## Outputs

- Forecast accuracy dashboard (MAPE by metric, by horizon)
- Bias analysis (where we're consistently wrong)
- Root cause for top 3 largest variances
- Process improvement recommendations
- Trend: is forecasting getting better or worse?

## Heuristics

- **The goal isn't perfect forecasts — it's improving forecasts**: a 15% MAPE that's trending down is better than a 10% MAPE that's trending up.
- **Track at multiple horizons**: the 1-month forecast tells you about operational execution. The 12-month forecast tells you about strategic planning.
- **Separate structural from random errors**: don't change the model for one-time events. Do change it for patterns.
- **Build forecast ranges, not point estimates**: "Revenue will be $1.2-1.4M" with 80% confidence is better than "Revenue will be $1.3M."

## Edge cases

- **Very early stage with no track record**: can't measure accuracy yet. Just document assumptions and revisit.
- **Major business model change**: historical accuracy is irrelevant. Old forecast patterns don't apply. Reset the baseline.
- **External shocks** (COVID, SVB): don't let one event distort the analysis. Exclude it or flag it separately.

## Linked skills

- Revenue forecast creation → `revenue-forecasting`
- Budget creation → `budget-creation-management`
- Cash forecast → `cash-forecasting`
- Scenario planning (accuracy of ranges) → `scenario-planning`
- Board reporting (what to say about variances) → `board-reporting`

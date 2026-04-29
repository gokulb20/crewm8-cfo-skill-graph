---
name: scenario-planning
description: Run multi-scenario financial planning — best/base/worst case, sensitivity analysis, trigger events, and contingency planning for startup financial resilience.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, FP&A, Scenario Planning, Sensitivity Analysis, Best Case Worst Case, Contingency Planning]
    related_skills:
      - revenue-forecasting
      - budget-creation-management
      - cash-forecasting
      - unit-economics-analysis
      - forecast-accuracy-tracking
      - risk-management
---

# Scenario Planning

Build and compare multiple financial scenarios — best case, base case, and worst case. Run sensitivity analyses on key drivers, define trigger events that signal a scenario shift, and prepare contingency plans. Goal: the company is never surprised by the future because it's already modeled the possibilities.

## When to use

- "Run scenario planning for next year"
- "Model best case / worst case / base case"
- "What if revenue drops 20%?"
- "Sensitivity analysis on growth rate"
- "When should we switch to our contingency plan?"
- "How much runway does each scenario give us?"

## Inputs

1. **Base case model** — the "most likely" forecast from `revenue-forecasting` and `budget-creation-management`.
2. **Key drivers** — revenue growth rate, churn rate, hiring velocity, gross margin, sales efficiency.
3. **External factors** — market conditions, competitive dynamics, regulatory changes.
4. **Cost structure** — fixed vs variable cost split, to understand what flexes and what doesn't.

## Scenario Definitions

### Three Core Scenarios

| Scenario | Probability | Revenue | Costs | When it Applies |
|---|---|---|---|---|
| **Base case** | 55% | Plan | Plan | Business as expected |
| **Upside case** | 20% | +20–30% vs plan | +10–15% (mostly variable) | Key deals close faster, product goes viral, market tailwind |
| **Downside case** | 25% | −20–50% vs plan | −5–20% (only variable/flex costs) | Recession, competitor launch, key customer loss, funding market freeze |

### Key Drivers to Vary

| Driver | Base Case | Upside | Downside | Impact |
|---|---|---|---|---|
| Revenue growth rate | 10% MoM | 12% MoM | 5% MoM | High |
| Gross margin | 80% | 82% | 75% | Medium |
| Sales rep ramp time | 6 months | 4 months | 9 months | High |
| New hire acceptance rate | 70% | 85% | 50% | Medium |
| Enterprise sales cycle | 90 days | 60 days | 150 days | High |
| Logo churn (monthly) | 2% | 1.5% | 4% | High |

## Workflow

### 1. Build the Scenario Models

For each scenario, produce:
- Revenue forecast (monthly, 24 months)
- OpEx forecast (monthly, by department)
- Cash flow forecast (weekly for 13 weeks, monthly after)
- Runway projection
- Key metrics dashboard

### 2. Sensitivity Analysis

For each key driver, calculate the impact on the most important numbers:

| Driver | Change | Impact on Year-End ARR | Impact on Cash at Year-End | Impact on Runway |
|---|---|---|---|---|
| Growth rate | ±1% MoM | ±$X | ±$Y | ±Z months |
| Churn rate | ±0.5% | ±$A | ±$B | ±C months |
| Gross margin | ±1% | ±$D | ±$E | ±F months |
| S&M spend | ±10% | ±$G | ±$H | ±I months |

Present as a tornado chart (the most impactful drivers at the top).

### 3. Contingency Triggers

Define specific, measurable triggers that would cause a shift to the downside scenario:

| Trigger | Threshold | Action |
|---|---|---|
| Revenue misses plan 2 months in a row | < 80% of plan | Freeze all non-essential hiring |
| Churn > 3% for 3 months | > 3% monthly | Emergency churn intervention taskforce |
| Cash runway drops below 9 months | < 9 months | Implement 20% cost reduction plan |
| Key customer churns | Top 3 customer leaves | 10% immediate OpEx cut |
| Fundraising market freezes | — | Cut burn to extend runway to 24+ months |

### 4. Contingency Plans

Pre-build cost reduction plans at 3 levels:

**Level 1: Trim (5-10% reduction)**
- Pause non-critical hiring
- Cut travel & events
- Renegotiate top 5 SaaS subscriptions
- No impact on core operations

**Level 2: Reduce (10-20% reduction)**
- Hiring freeze (except backfills for critical roles)
- Marketing spend cut 30%
- Contractor reduction
- Delay office expansion
- Start to feel it, but survivable

**Level 3: Survive (20-30% reduction)**
- Layoffs
- Major program cancellations
- Salary cuts
- Office closure / sublease
- Existential — only if the alternative is death

### 5. Compare & Recommend

Side-by-side comparison:

| Metric | Upside | Base | Downside (no cuts) | Downside (with L2 cuts) |
|---|---|---|---|---|
| Year-End ARR | $5.2M | $4.1M | $2.8M | $2.5M |
| Year-End Cash | $8.3M | $5.1M | $1.2M | $2.8M |
| Runway (months) | 36+ | 24 | 8 | 15 |
| Zero Cash Date | — | — | Mar 2027 | Aug 2027 |

## Outputs

- Three scenario P&L and cash flow models
- Sensitivity tornado chart
- Trigger dashboard: which triggers are currently "active"?
- Contingency plans at 3 levels
- Decision framework: which scenario are we in RIGHT NOW?

## Heuristics

- **"What's the worst that could happen, and can we survive it?":** the primary purpose of scenario planning. If the answer is no, reduce risk.
- **Downside scenarios are more important than upside ones**: the upside takes care of itself. Focus planning energy on the downside.
- **Triggers must be specific and measurable**: "if revenue looks weak" is useless. "If revenue is below 80% of plan for 2 consecutive months" is actionable.
- **Pre-negotiate the cuts**: the worst time to decide which 20% to cut is during the crisis. Decide now, execute if needed.

## Edge cases

- **"Black swan" events** (pandemic, banking crisis): too rare to model precisely. Instead of modeling the event, model the effect: "What if revenue drops 50% overnight?" Test the plan against that.
- **Correlated risks**: a recession means lower revenue AND harder fundraising AND higher churn. Don't model them independently.
- **Good scenarios that require investment**: what if demand spikes? Do you have the cash and hiring capacity to capture it? That's a good problem to have, but still a problem.

## Linked skills

- Base case revenue → `revenue-forecasting`
- Base case costs → `budget-creation-management`
- Cash impact of scenarios → `cash-forecasting`
- Unit economics under stress → `unit-economics-analysis`
- How good is the base case anyway? → `forecast-accuracy-tracking`
- Risk management broader → `risk-management`

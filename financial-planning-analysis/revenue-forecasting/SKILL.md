---
name: revenue-forecasting
description: Build revenue forecasts — cohort-based, pipeline-driven, or SaaS metric-driven. Top-down and bottom-up models, growth scenarios, and revenue composition analysis.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, FP&A, Revenue Forecasting, SaaS Metrics, Cohort Analysis, Pipeline, Growth]
    related_skills:
      - budget-creation-management
      - unit-economics-analysis
      - scenario-planning
      - cash-forecasting
      - forecast-accuracy-tracking
      - accounts-receivable-management
---

# Revenue Forecasting

Build robust revenue forecasts — the foundation of every other financial model. Use multiple methods (cohort, pipeline, SaaS metrics), project by segment, and model growth levers. Goal: a revenue forecast that the CEO trusts, the board believes, and the team can execute against.

## When to use

- "Build our revenue forecast"
- "Model revenue growth for next year"
- "Forecast ARR by cohort"
- "Project enterprise pipeline revenue"
- "What growth rate is realistic?"
- "Model expansion revenue vs new logo revenue"

## Inputs

1. **Historical revenue** — monthly MRR/ARR, broken out by: new logos, expansion, churn/contraction. At least 12 months.
2. **Customer acquisition data** — new customers per month, by segment/channel.
3. **Pipeline data** — for enterprise sales: qualified pipeline by stage, historical win rates, average deal size, cycle time.
4. **Churn data** — logo churn and revenue churn by segment and cohort.
5. **Expansion data** — NRR trends, upsell rates, price increase schedule.
6. **Seasonality patterns** — historical QoQ variations.

## Forecasting Methods

Use at least 2 methods and reconcile them.

### Method 1: Cohort-Based (Bottom-Up)

Most accurate for SaaS. Model each monthly cohort:

```
For each month (M0, M1, M2...):
  New ARR acquired = f(marketing spend, sales capacity, growth rate assumption)
  Churned ARR from this cohort = cohort ARR × cohort churn rate
  Expansion ARR from this cohort = cohort ARR × expansion rate
  Net ARR from this cohort = Starting + New - Churn + Expansion
```

Cohort retention curves by segment:

| Month | Enterprise Retention | Mid-Market Retention | SMB Retention |
|---|---|---|---|
| 0 | 100% | 100% | 100% |
| 1 | 99% | 97% | 95% |
| 3 | 97% | 94% | 90% |
| 6 | 95% | 90% | 82% |
| 12 | 93% | 85% | 72% |

### Method 2: Top-Down (Market / Growth Rate)

```
Next Year ARR = Current ARR × (1 + growth rate)
```

Use when historical growth is steady. Adjust growth rate by:
- Market maturity (growth decelerates naturally)
- Law of large numbers (harder to grow 100% from $10M than from $1M)
- Planned investments (hiring sales team, new product launch)

### Method 3: Pipeline-Based (Enterprise)

```
Quarterly new ARR = (Pipeline created × Win rate) × Avg deal size

Stages:
  Pipeline created → Qualified → Proposal → Negotiation → Closed Won
```

| Stage | Conversion | Cumulative |
|---|---|---|
| Pipeline created → Qualified | 40% | 40% |
| Qualified → Proposal | 50% | 20% |
| Proposal → Negotiation | 60% | 12% |
| Negotiation → Closed Won | 70% | 8.4% |

Bottom-up: multiply each deal's value by its stage probability. Sum for the total risk-adjusted pipeline.

## Workflow

### 1. Revenue Composition Analysis

Break down revenue growth:

```
Net New ARR = New Logo ARR + Expansion ARR - Churned ARR - Contraction ARR

Growth Rate = (Ending ARR - Starting ARR) / Starting ARR
```

| Component | Current Quarter | Next Q Estimate | Next Year Estimate |
|---|---|---|---|
| Starting ARR | $1,000,000 | $1,200,000 | $1,500,000 |
| + New Logo ARR | $300,000 | $350,000 | $600,000 |
| + Expansion ARR | $50,000 | $60,000 | $120,000 |
| - Churn/Contraction | ($150,000) | ($110,000) | ($80,000) |
| = Ending ARR | $1,200,000 | $1,500,000 | $2,140,000 |
| Growth Rate | — | 25% QoQ | ~43% YoY |

### 2. Build the Forecast

For each of the next 12-36 months:

1. Project new logos by segment (using historical trend + planned investment).
2. Apply cohort retention curves to existing customers.
3. Apply expansion/renewal uplift assumptions.
4. Sum to total revenue.

### 3. Growth Driver Sensitivity

Model the impact of changing key drivers:

| Driver | Change | ARR Impact (Year 1) |
|---|---|---|
| New logo acquisition rate | +20% | +$X |
| Logo churn rate | -1% | +$Y |
| NRR | +5% | +$Z |
| Sales cycle time | -15 days | Pulls revenue forward |

### 4. Sanity Checks

- Is growth rate consistent with market benchmarks? (Seed: 10-20% MoM, Series A: 8-15%, Series B+: 4-10%)
- Does NRR make sense? (>100% is good, >120% is exceptional, <100% is trouble)
- Are assumptions getting more conservative over time? (They should — forecasting gets harder the further out you go.)

## Outputs

- Revenue forecast (monthly for 24-36 months)
- Revenue composition waterfall (new, expansion, churn, contraction)
- Key assumptions register
- Growth rate trajectory chart data
- Top-line summary for the CEO: "ARR goes from $X to $Y in 12 months, driven by Z"

## Heuristics

- **NRR > 120% = best-in-class**: means you could stop selling and still grow 20%.
- **Logo churn < 2%/month for SMB, < 1%/month for enterprise**: above that, you're leaking faster than you can fill.
- **Growth naturally decelerates**: a company growing 150% at $1M ARR will likely grow 80-100% at $3M, 50-70% at $10M. Don't forecast constant growth rates.
- **The most common forecasting error**: overestimating new logo acquisition and underestimating churn. Be pessimistic on both.

## Edge cases

- **Usage-based pricing** (e.g., API, AI models): forecast based on usage growth and price per unit, not fixed subscriptions.
- **Marketplace / take rate models**: forecast GMV, then apply the take rate.
- **Professional services revenue**: less predictable, lower margin. Keep it separate from SaaS revenue. Investors discount it.
- **Channel / partner revenue**: slower ramp, less control. Use a separate, more conservative forecast.
- **New product launch**: zero revenue until proven. A separate "new product" line item until it has 6+ months of traction.

## Linked skills

- OpEx plan to support revenue → `budget-creation-management`
- CAC / LTV / efficiency detail → `unit-economics-analysis`
- Alternative scenarios → `scenario-planning`
- Cash flow from revenue → `cash-forecasting`
- Track how well we forecast → `forecast-accuracy-tracking`
- Collection timing → `accounts-receivable-management`

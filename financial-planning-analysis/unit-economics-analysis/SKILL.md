---
name: unit-economics-analysis
description: Analyze startup unit economics — CAC, LTV, payback period, contribution margin by segment, cohort profitability, and efficiency metrics.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, FP&A, Unit Economics, CAC, LTV, Payback Period, Contribution Margin, Cohort Analysis]
    related_skills:
      - revenue-forecasting
      - budget-creation-management
      - scenario-planning
      - profitability-analysis
      - pricing-strategy-advisory
      - business-case-modeling
---

# Unit Economics Analysis

Analyze the fundamental economics of the business — what it costs to acquire a customer, what that customer is worth, and how long it takes to earn back the acquisition cost. Break down by segment, channel, and cohort. Goal: understand which customers are profit-generating engines and which are destroying value.

## When to use

- "What's our CAC?"
- "Calculate LTV / CAC ratio"
- "Analyze payback period by segment"
- "Which customer segments are most profitable?"
- "Unit economics deep dive"
- "Are we making money on each customer?"

## Core Metrics

### CAC (Customer Acquisition Cost)

```
Blended CAC = Total S&M spend in period / New customers acquired in period

Fully loaded CAC = (S&M salaries + marketing spend + tools + overhead allocation) / New customers

Paid CAC = Marketing + ads spend only / New customers from paid channels
```

**Segment CAC**: always calculate by segment. A blended CAC hides the real story.

| Segment | New Customers (Q) | S&M Spend (Q) | Blended CAC |
|---|---|---|---|
| Enterprise | 12 | $480,000 | $40,000 |
| Mid-Market | 25 | $375,000 | $15,000 |
| SMB | 80 | $160,000 | $2,000 |
| **Total** | **117** | **$1,015,000** | **$8,675** |

### LTV (Customer Lifetime Value)

```
LTV = (ARPU × Gross Margin %) / Monthly Churn Rate

Alternative: LTV = ARPU × Gross Margin × Average Customer Lifetime (months)
```

**ARPU** = Average Revenue Per User/Customer per month.
**Gross margin** = (Revenue - COGS) / Revenue. For SaaS, typically 70-85%.
**Monthly churn** = % of customers who cancel per month.

| Segment | ARPU | Gross Margin | Monthly Churn | Avg Lifetime (mo) | LTV |
|---|---|---|---|---|---|
| Enterprise | $5,000 | 82% | 0.8% | 125 | $512,500 |
| Mid-Market | $1,200 | 80% | 1.5% | 67 | $64,320 |
| SMB | $150 | 78% | 4.0% | 25 | $2,925 |

### LTV / CAC Ratio

```
LTV / CAC = Lifetime Value / Customer Acquisition Cost
```

| Ratio | Meaning |
|---|---|
| > 5x | Excellent — invest more in growth |
| 3-5x | Healthy — sustainable |
| 1-3x | Marginal — need to improve CAC or LTV |
| < 1x | Losing money on every customer — existential |

### CAC Payback Period

```
CAC Payback (months) = CAC / (ARPU × Gross Margin %)
```

The number of months it takes a customer's gross profit to cover the cost of acquiring them.

| Segment | CAC | Monthly GP per Customer | Payback (months) |
|---|---|---|---|
| Enterprise | $40,000 | $4,100 | 9.8 |
| Mid-Market | $15,000 | $960 | 15.6 |
| SMB | $2,000 | $117 | 17.1 |

- **< 12 months**: good
- **12-18 months**: acceptable (but watch cash)
- **> 18 months**: cash flow problem — you're funding customer acquisition

## Workflow

### 1. Gather Input Data

- Revenue by customer by month (for ARPU and churn)
- COGS by customer or segment (for gross margin)
- S&M spend by channel and segment (for CAC)
- Customer acquisition data (new logos by segment, source)

### 2. Calculate Segment-Level Metrics

For each meaningful segment (industry, size, channel, geography):

| Metric | Enterprise | Mid-Market | SMB |
|---|---|---|---|
| ARPU | | | |
| Gross Margin % | | | |
| Monthly Churn % | | | |
| Avg Lifetime (months) | | | |
| LTV | | | |
| CAC | | | |
| LTV / CAC | | | |
| CAC Payback (months) | | | |

### 3. Channel / Source Analysis

Same metrics, but by how the customer was acquired:

| Channel | New Customers | Spend | CAC | ARPU | LTV | LTV/CAC | Payback |
|---|---|---|---|---|---|---|---|
| Inbound / organic | | | | | | | |
| Paid search | | | | | | | |
| Outbound sales | | | | | | | |
| Partners | | | | | | | |
| Events | | | | | | | |

### 4. Cohort Profitability

Track a cohort's cumulative gross profit vs its acquisition cost over time:

| Month | Cohort Size | Cumulative Revenue | Cumulative COGS | Cumulative GP | Cumulative CAC | Net (GP - CAC) |
|---|---|---|---|---|---|---|
| 0 | 25 | $0 | $0 | $0 | $375,000 | −$375,000 |
| 3 | 23 | $82,800 | $16,560 | $66,240 | $375,000 | −$308,760 |
| 6 | 21 | $158,760 | $31,752 | $127,008 | $375,000 | −$247,992 |
| 12 | 20 | $300,000 | $60,000 | $240,000 | $375,000 | −$135,000 |
| 18 | 18 | $388,800 | $77,760 | $311,040 | $375,000 | −$63,960 |
| 24 | 17 | $448,800 | $89,760 | $359,040 | $375,000 | −$15,960 |
| 30 | 15 | $472,500 | $94,500 | $378,000 | $375,000 | **+$3,000** ← Breakeven |

### 5. Improvement Levers

For each underperforming segment, identify the lever:

| Segment | Problem | Lever | Potential Impact |
|---|---|---|---|
| Mid-Market | CAC payback 15.6 months | Improve sales efficiency (ramp time, win rate) | Reduce payback to 10-12 months |
| SMB | LTV too low at $2,925 | Price increase, expansion revenue playbook | Increase LTV to $5,000+ |

## Outputs

- Segment unit economics dashboard
- Channel efficiency comparison
- Cohort profitability timeline
- Improvement roadmap (which levers to pull, ranked by impact)
- Benchmark comparison (how do we compare to SaaS industry averages?)

## Heuristics

- **LTV is a prediction, not a fact**: churn rates change, ARPU changes. Use conservative assumptions (higher churn, lower ARPU) for planning.
- **Most startups underestimate CAC and overestimate LTV**: be the honest voice in the room.
- **Blended metrics lie**: segment-level analysis is where the truth lives.
- **CAC payback < 12 months is a good rule of thumb**: above that, you're financing customer growth, which burns cash.
- **Paid CAC should be a fraction of blended CAC**: if it's not, your organic/word-of-mouth growth isn't working.

## Edge cases

- **Pre-product-market-fit**: unit economics don't matter. Focus on PMF. Once you have it, THEN measure.
- **Marketplace businesses**: two-sided CAC (acquire both buyers and sellers). Both sides matter.
- **Freemium models**: CAC to paid conversion is the key metric, not CAC to signup. Track the entire funnel.
- **Very high NRR (>130%)**: the LTV formula breaks because churn is near zero and expansion is massive. Use a cohort model instead.
- **Enterprise with very long sales cycles (6-12 months)**: you're spending CAC for months before revenue starts. This creates a significant cash trough.

## Linked skills

- Revenue forecast inputs → `revenue-forecasting`
- Cost structure inputs → `budget-creation-management`
- Scenarios where churn or CAC spikes → `scenario-planning`
- Segment profitability → `profitability-analysis`
- Pricing changes → `pricing-strategy-advisory`
- ROI of acquisition channels → `business-case-modeling`

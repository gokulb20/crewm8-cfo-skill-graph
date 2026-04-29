---
name: profitability-analysis
description: Analyze profitability by dimension — product line, customer segment, channel, geography, cohort. Identify profit drivers and margin improvement opportunities.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Strategy, Profitability, Margin Analysis, Segmentation, Product P&L, Channel Economics]
    related_skills:
      - unit-economics-analysis
      - pricing-strategy-advisory
      - cost-optimization
      - revenue-forecasting
      - business-case-modeling
---

# Profitability Analysis

Analyze profitability across every dimension of the business — by product, customer segment, channel, geography, and cohort. Identify what's making money, what's losing money, and where to focus. Goal: the company invests in its profit engines and fixes or kills its loss-makers.

## When to use

- "Which products / customers / segments are most profitable?"
- "Analyze profitability by [dimension]"
- "Where are we losing money?"
- "Profitability deep dive"
- "Should we keep selling to SMB / that segment / that geography?"
- "Channel profitability analysis"

## Inputs

1. **Revenue data** — revenue by customer, product, channel, geography.
2. **Cost data** — COGS and OpEx with allocation keys (headcount by team, infrastructure by product, S&M by channel).
3. **Customer data** — segment labels, ARPU, churn rates.
4. **Headcount data** — employees by team, by product, by function.

## Profitability Dimensions

### 1. By Customer Segment

| ($ in 000s, annualized) | Enterprise | Mid-Market | SMB | Total |
|---|---|---|---|---|
| Revenue | $2,400 | $1,800 | $600 | $4,800 |
| Direct COGS (hosting, support allocation by tickets) | ($288) | ($270) | ($150) | ($708) |
| **Gross Profit** | **$2,112** (88%) | **$1,530** (85%) | **$450** (75%) | **$4,092** (85%) |
| Sales & Marketing allocation (by team/segment) | ($720) | ($540) | ($240) | ($1,500) |
| **Contribution Margin** | **$1,392** (58%) | **$990** (55%) | **$210** (35%) | **$2,592** (54%) |
| Shared R&D allocation | ($480) | ($360) | ($120) | ($960) |
| Shared G&A allocation | ($360) | ($270) | ($90) | ($720) |
| **Segment Profit (fully loaded)** | **$552** (23%) | **$360** (20%) | **$0** (0%) | **$912** (19%) |

### 2. By Product / Product Line

| Product | ARR | Gross Margin | Team Cost | Contribution | % of Total Profit |
|---|---|---|---|---|---|
| Core Platform | $3,200 | 85% | ($960) | $1,760 | 68% |
| Analytics Add-on | $1,000 | 80% | ($400) | $400 | 16% |
| API / Developer | $400 | 70% | ($200) | $80 | 3% |
| Professional Services | $200 | 40% | ($160) | ($80) | −3% |
| *Professional Services is losing money — fix or kill.* | | | | | |

### 3. By Customer Acquisition Channel

| Channel | ARR Acquired (12mo) | CAC (total) | 12-Month GP | Net (GP - CAC) | Payback (mo) |
|---|---|---|---|---|---|
| Inbound / Organic | $600,000 | $60,000 | $480,000 | $420,000 | 1.5 |
| Outbound Sales | $800,000 | $400,000 | $640,000 | $240,000 | 7.5 |
| Paid Search | $200,000 | $150,000 | $160,000 | $10,000 | 11.3 |
| Events | $100,000 | $80,000 | $80,000 | $0 | 12.0 |
| Partners | $150,000 | $30,000 | $120,000 | $90,000 | 3.0 |
| *Events and paid search are marginal. Outbound is good but expensive.* | | | | | |

### 4. By Geography

| Region | Revenue | Headcount | Other Costs | Profit | Margin % |
|---|---|---|---|---|---|
| North America | $3,500 | ($1,200) | ($700) | $1,600 | 46% |
| Europe | $800 | ($400) | ($200) | $200 | 25% |
| APAC | $300 | ($250) | ($150) | ($100) | −33% |
| *APAC is losing money — under-scale. Either invest to grow or pare back.* | | | | | |

### 5. Cohort Profitability

Track profit by the customer's vintage:

| Cohort (by quarter acquired) | Q Acquired ARR | Current ARR | NRR | Cumulative GP | Total CAC | Net Cumulative |
|---|---|---|---|---|---|---|
| Q1 2025 | $50,000 | $80,000 | 160% | $320,000 | ($75,000) | $245,000 |
| Q2 2025 | $80,000 | $110,000 | 138% | $280,000 | ($120,000) | $160,000 |
| Q3 2025 | $120,000 | $140,000 | 117% | $200,000 | ($180,000) | $20,000 |
| Q4 2025 | $150,000 | $145,000 | 97% | $80,000 | ($225,000) | ($145,000) |
| *Q4 2025 cohort is shrinking! Diagnose churn immediately.* | | | | | | |

## Workflow

1. **Choose the dimension(s)** to analyze based on the business question.
2. **Allocate costs** using reasonable drivers:
   - Hosting costs → usage data (compute hours, storage GB, API calls).
   - Support costs → ticket volume by customer / product.
   - S&M costs → headcount by segment + channel spend attribution.
   - R&D costs → headcount by product team.
   - G&A → headcount allocation or revenue share.
3. **Calculate profitability** at each level (gross, contribution, fully loaded).
4. **Identify the 20% driving 80% of profit** (and the tail that's destroying value).
5. **Recommend**: what to double down on, what to fix, what to kill.

## Outputs

- Profitability heatmap (green = profit engine, red = loss-maker)
- Segment / product / channel P&L
- Profit concentration analysis ("3 customers = 45% of total profit")
- Kill / Fix / Invest framework applied to the portfolio
- 3-5 concrete recommendations with estimated financial impact

## Heuristics

- **80/20 of profit**: typically 20% of customers/products/channels generate 80%+ of profit. The tail is usually unprofitable.
- **Fully loaded is the honest answer**, but **contribution margin is the decision metric**: if a segment covers its direct costs + contributes to shared costs, it might be worth keeping even if fully loaded looks bad.
- **Most startups don't know their real profitability**: they look at blended gross margin and assume everything is fine. Segment-level analysis usually reveals ugly truths.
- **Unprofitable segments aren't always wrong**: sometimes you invest in a channel or geography for strategic reasons. Just do it knowingly, not accidentally.

## Edge cases

- **Early-stage companies** with few customers: the data is too noisy. Focus on unit economics per customer rather than segment averages.
- **Network effects businesses**: some customers create value even if individually unprofitable (they bring other customers). Don't kill value-creators.
- **Cost allocation debates**: every department head will argue their allocation is unfair. Use simple, transparent drivers. Don't over-engineer it.
- **Strategic investments**: losing money in a new geography for 2-3 years can be fine. Set a clear timeline and investment cap.

## Linked skills

- Customer-level economics → `unit-economics-analysis`
- Pricing changes to fix margin → `pricing-strategy-advisory`
- Cost reduction → `cost-optimization`
- Revenue forecast impact → `revenue-forecasting`
- Business case for fixing/launching → `business-case-modeling`

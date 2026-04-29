---
name: business-case-modeling
description: Build business cases and ROI models — NPV, IRR, payback period, break-even analysis for new initiatives, product launches, market expansions, and capital allocation decisions.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, FP&A, Business Case, ROI, NPV, Payback, Capital Allocation, Investment Decision]
    related_skills:
      - revenue-forecasting
      - budget-creation-management
      - unit-economics-analysis
      - scenario-planning
      - strategic-initiative-modeling
      - headcount-and-comp-planning
---

# Business Case Modeling

Build rigorous business cases for major investment decisions — new products, market expansions, hiring teams, tool migrations, office moves. Model the full cost, the expected return, and the risks. Goal: every significant dollar of spend has a documented case for why it's worth it.

## When to use

- "Should we hire a sales team in Europe?"
- "Build a business case for this new product"
- "What's the ROI of attending this conference series?"
- "Model the payback on this tool migration"
- "Is this partnership worth the investment?"
- "Compare these two growth initiatives"

## Inputs

1. **Initiative description** — what we're doing, why, and the hypothesis.
2. **Cost estimates** — one-time costs (setup, migration, equipment) and recurring costs (headcount, tools, ongoing spend).
3. **Revenue or savings projections** — what value does this create? New revenue, cost savings, or efficiency gains.
4. **Timeline** — when costs hit and when benefits start.
5. **Risk factors** — what could go wrong, and how likely is it?

## Business Case Template

### 1. Executive Summary (1 paragraph)

> "We're evaluating opening a 3-person sales presence in London to target European enterprise customers. Estimated cost: $450k in year 1 (3 headcount + travel + tools). Expected return: $300k ARR in year 1 (ramping), $800k in year 2, $1.5M+ in year 3. Payback: ~18 months. Recommendation: Proceed, with a 6-month go/no-go checkpoint."

### 2. Full Cost Model

| Cost Category | Year 1 | Year 2 | Year 3 |
|---|---|---|---|
| **People** | | | |
| Salaries (3 FTE) | $330,000 | $350,000 | $375,000 |
| Benefits & Taxes (~25%) | $82,500 | $87,500 | $93,750 |
| Recruiting fees | $45,000 | $0 | $15,000 |
| **Non-People** | | | |
| Office / coworking | $24,000 | $30,000 | $36,000 |
| Travel | $18,000 | $24,000 | $30,000 |
| Tools & Software | $9,000 | $12,000 | $15,000 |
| Legal / entity setup | $15,000 | $3,000 | $3,000 |
| **Total Cost** | **$523,500** | **$506,500** | **$567,750** |

### 3. Benefits Model

| Revenue Source | Year 1 | Year 2 | Year 3 |
|---|---|---|---|
| New EU logos (conservative: 6 in Y1, 15 in Y2, 30 in Y3) | $180,000 | $600,000 | $1,500,000 |
| Expansion from existing EU customers | $30,000 | $120,000 | $300,000 |
| **Total Revenue** | **$210,000** | **$720,000** | **$1,800,000** |
| Less COGS (20% of revenue) | ($42,000) | ($144,000) | ($360,000) |
| **Net Contribution** | **$168,000** | **$576,000** | **$1,440,000** |

### 4. Financial Metrics

```
Cumulative net cash flow:
  Year 1:  $168,000 - $523,500 = -$355,500
  Year 2: -$355,500 + ($576,000 - $506,500) = -$286,000
  Year 3: -$286,000 + ($1,440,000 - $567,750) = +$586,250  ← Payback achieved

NPV (discount rate = 15%):
  Year 0:  -$523,500
  Year 1:  +$69,500 / 1.15 = +$60,435
  Year 2:  +$872,250 / 1.15^2 = +$659,546
  Total NPV = +$196,481  ← Positive = invest

IRR: ~32%
Payback period: ~2.4 years
```

### 5. Sensitivity / Risk Analysis

| Risk | Probability | Impact | Mitigation |
|---|---|---|---|
| Can't hire fast enough (EU talent market tight) | 30% | Delay revenue by 3-6 months | Pre-identify candidates, use local recruiter |
| Currency risk (EUR weakens vs USD) | 20% | Revenue worth less in USD terms | Price in EUR, build in 10% FX buffer |
| Sales cycle longer than expected (cultural differences) | 25% | Lower year 1 revenue | 6-month checkpoint — if no pipeline, adjust |
| Compliance / regulatory surprise (GDPR, local employment law) | 10% | Legal costs, delays | Local counsel engaged from day 1 |

### 6. Recommendation

- **Go**: if NPV > 0 and payback < 3 years and aligns with strategy.
- **No go**: if NPV < 0 or payback > 3 years or unaligned with strategy.
- **Conditional go**: go, but with a hard checkpoint at [date / milestone].

## Workflow

1. **Define the initiative** — what, why, the hypothesis.
2. **Model costs** — bottom-up, not ballpark. Get real quotes.
3. **Model benefits** — conservative. Use ranges, not point estimates.
4. **Calculate metrics**: NPV (with 15% discount rate for startups), payback period, break-even date.
5. **Sensitivity test**: vary the 3 biggest assumptions by ±30%.
6. **Compare alternatives**: is there a cheaper/faster/better way to achieve the same outcome?
7. **Recommend**: a clear yes/no with conditions.

## Outputs

- One-page business case summary (exec-friendly)
- Detailed cost-benefit model
- NPV, IRR, payback, break-even
- Risk matrix with mitigations
- Comparison to alternatives

## Heuristics

- **15% discount rate is standard for startup projects**: reflects higher risk than public market (8-10%).
- **If it takes > 3 years to pay back, it's probably not worth it**: the startup will look completely different by then.
- **Always model at least one alternative**: "what if we did nothing?" and "what if we did the minimal version?"
- **Costs are usually right (or low), benefits are usually high**: the optimism bias is real. Apply a 20% haircut to all benefit estimates.

## Edge cases

- **Intangible benefits** (brand, learning, strategic positioning): hard to quantify. List them separately from the financials. Don't inflate the numbers to justify them.
- **Opportunity cost**: what ELSE could we do with this money and people? Sometimes the best investment is doing nothing and preserving cash.
- **Sunk cost review**: revisit business cases 12 months in. If a case assumed $500k benefit and delivered $100k, why? Learn from it.

## Linked skills

- Revenue projections → `revenue-forecasting`
- Cost structure → `budget-creation-management`
- Efficiency & payback logic → `unit-economics-analysis`
- Downside scenarios → `scenario-planning`
- Strategic initiatives → `strategic-initiative-modeling`
- Headcount implications → `headcount-and-comp-planning`

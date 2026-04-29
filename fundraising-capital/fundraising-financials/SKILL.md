---
name: fundraising-financials
description: Build the financial models and narratives for fundraising — 3-statement projections, SaaS metrics, use of funds, valuation analysis, and investor Q&A prep.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Fundraising, Financial Model, Pitch Deck, Use of Funds, Valuation, Investor Q&A]
    related_skills:
      - revenue-forecasting
      - budget-creation-management
      - unit-economics-analysis
      - scenario-planning
      - cap-table-management
      - data-room-management
      - fundraising-process-management
---

# Fundraising Financials

Build the complete financial package for a fundraise — from the 3-statement model to the pitch deck numbers to the investor Q&A prep. Goal: every number a VC asks for is already modeled, stress-tested, and has a narrative behind it.

## When to use

- "Build our fundraising financial model"
- "Create numbers for the pitch deck"
- "Model our use of funds"
- "What valuation should we target?"
- "Prepare for investor Q&A"
- "Project our Series A metrics"

## Inputs

1. **Historical financials** — P&L, balance sheet, cash flow (monthly for 2-3 years if available).
2. **Current SaaS metrics** — ARR, MRR, growth rate, churn, logo count, expansion revenue.
3. **Revenue forecast** — from `revenue-forecasting` or build as part of this skill.
4. **Budget** — current and planned from `budget-creation-management`.
5. **Cap table** — from `cap-table-management` for dilution modeling.
6. **Target raise info** — amount, round (seed/A/B), target use of funds.

## Workflow

### 1. Three-Statement Model

Build a monthly projection covering 3 years (past 12 months actuals + 36 months projected):

**Income Statement:**
- Revenue (with growth rate, seasonality)
- COGS (as % of revenue, by department)
- Gross Profit & Margin
- OpEx by department (R&D, S&M, G&A)
- EBITDA
- Net Income

**Balance Sheet:**
- Cash (from cash flow statement)
- AR (tied to DSO assumption)
- Fixed assets (net of depreciation)
- AP & Accruals (tied to DPO assumption)
- Deferred Revenue (tied to billing model)
- Debt
- Equity (including new raise)

**Cash Flow Statement:**
- Operating cash flow
- Investing cash flow
- Financing cash flow (the raise!)
- Ending cash balance

All three must articulate. Revenue in P&L → AR change on BS → Operating CF. Every line has a driver.

### 2. SaaS Metrics Dashboard

Include the metrics VCs care about most:

| Metric | Current | Year 1 Target | Year 2 Target | Year 3 Target |
|---|---|---|---|---|
| ARR | $1.2M | $3.0M | $7.5M | $18M |
| ARR Growth Rate | 80% YoY | 150% | 150% | 140% |
| Net Revenue Retention | 110% | 115% | 120% | 120% |
| Gross Margin | 78% | 80% | 82% | 83% |
| CAC Payback (months) | 14 | 12 | 10 | 8 |
| LTV / CAC | 4.2x | 5.5x | 7x | 9x |
| Burn Multiple | 1.8x | 1.2x | 0.8x | 0.5x |
| Magic Number | 0.7 | 0.9 | 1.1 | 1.3 |

### 3. Use of Funds

Model where the money goes:

| Category | Allocation | % |
|---|---|---|
| Engineering & Product (hiring) | $4.5M | 38% |
| Sales & Marketing (hiring + spend) | $4.0M | 33% |
| G&A (ops, legal, finance) | $1.5M | 13% |
| Infrastructure & tools | $1.0M | 8% |
| Buffer / contingency | $1.0M | 8% |
| **Total** | **$12.0M** | **100%** |

Show the hiring plan: headcount today → 12-month target by department.

### 4. Valuation & Dilution Analysis

**Revenue multiple method:**
- Find comparable public & private company multiples.
- Apply a range (e.g., 10–20x forward ARR) to your forward ARR.
- Propose a valuation range: Low / Mid / High.

**Dilution:**
- Current fully diluted shares: X
- New shares issued: Y
- Option pool increase (if needed): Z
- Post-money dilution for existing shareholders: (Y + Z) / (X + Y + Z)

### 5. Pitch Deck Numbers (1–2 slides only)

- Revenue chart: historical + projected (3 years)
- Key metrics: ARR, growth rate, NRR, gross margin, burn multiple
- Unit economics: CAC, LTV, payback
- Milestones the raise will achieve

### 6. Investor Q&A Prep

Prepare answers for the hardest questions:

- "Your growth is decelerating — why, and how does this raise change that?"
- "Your CAC payback is > 12 months. What's your plan to improve it?"
- "You're at 75% gross margin — can you get to 80%+ and how?"
- "What's your biggest customer concentration risk?"
- "Your burn multiple is 2x — when does it come below 1x?"
- "Why this amount? Why now?"

## Outputs

- Three-statement model (Markdown table + summary)
- SaaS metrics dashboard
- Use of funds breakdown with hiring plan
- Valuation range and dilution analysis
- Pitch deck financial slide content
- Top 10 investor Q&A with prepared answers

## Heuristics

- **Rule of 40**: Growth rate + profit margin should be > 40% for a healthy SaaS company. Below 40, you're trading off growth for profit or vice versa.
- **Burn multiple**: net burn / net new ARR. > 2x is expensive. < 1x is efficient. Target < 1.5x for fundraising.
- **Magic number**: net new ARR (quarter) / S&M spend (prior quarter). > 1.0 means you can profitably scale. < 0.5 means sales efficiency needs work.
- **ARR per employee**: $150k–200k is solid at Series A. Below $100k is a flag.
- **Forward revenue multiples**: Seed: story-driven. Series A: 10–30x forward ARR depending on growth. Series B: 8–20x. Public SaaS: 5–15x.

## Edge cases

- **Pre-revenue fundraising**: use bottom-up TAM sizing, pilot pipeline, and LOIs instead of revenue projections.
- **Hardware businesses**: lower gross margins (40–60%) are expected. Unit economics matter more than pure SaaS metrics.
- **Marketplace/transactional models**: use GMV and take rate instead of ARR.
- **Down rounds**: model the anti-dilution impact from prior rounds. Flag investor approval requirements.

## Linked skills

- Revenue projections → `revenue-forecasting`
- Expense modeling → `budget-creation-management`
- Unit economics detail → `unit-economics-analysis`
- Scenario modeling → `scenario-planning`
- Dilution & cap table → `cap-table-management`
- Store in data room → `data-room-management`
- Fundraise timeline → `fundraising-process-management`

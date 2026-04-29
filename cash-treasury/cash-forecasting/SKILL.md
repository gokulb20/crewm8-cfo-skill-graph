---
name: cash-forecasting
description: Build and maintain a 13-week rolling cash forecast — model inflows, outflows, scenario analysis, and forecast-vs-actual accuracy tracking.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Cash, Treasury, Cash Forecast, 13-Week Forecast, Liquidity, Scenario Planning]
    related_skills:
      - cash-monitoring
      - accounts-receivable-management
      - accounts-payable-management
      - revenue-forecasting
      - budget-creation-management
      - working-capital-optimization
---

# Cash Forecasting

Build and maintain a 13-week rolling cash flow forecast — the most important financial model for an early-stage startup. Model every expected inflow and outflow week by week, run scenarios, and track accuracy.

## When to use

- "Build a 13-week cash forecast"
- "Update the cash forecast"
- "Model our cash runway under different scenarios"
- "How long until we run out of money at current burn?"
- "What happens to cash if revenue drops 20%?"

## Inputs

1. **Current cash position** — get from `cash-monitoring` skill.
2. **Revenue forecast** — get from `revenue-forecasting` skill or provide manually.
3. **Budget / expense forecast** — get from `budget-creation-management` or provide manually.
4. **AP schedule** — upcoming vendor payments from `accounts-payable-management`.
5. **AR schedule** — expected customer payments from `accounts-receivable-management`.
6. **Payroll calendar** — pay dates, amounts from `payroll-processing`.
7. **Tax payment calendar** — from `tax-compliance-management`.
8. **Debt service schedule** — if any loans/credit facilities.

## Workflow

### 1. Weekly Inflow Modeling

For each of the next 13 weeks:

| Category | Source |
|---|---|
| Customer receipts | AR aging + revenue forecast. Use historical collection timing per customer segment. |
| Stripe/payment processor transfers | Typically 2–7 day lag from customer payment. |
| Interest income | Current yield on cash balances. |
| Tax refunds / credits | If applicable. |
| Other inflows | Grants, one-time payments, etc. |

- **Conservative assumption**: assume new revenue collects in 30–45 days, not net-30 terms.
- **Enterprise assumption**: 45–60 day collection. Be pessimistic.

### 2. Weekly Outflow Modeling

For each of the next 13 weeks:

| Category | Timing |
|---|---|
| Payroll | Exact pay dates. Salaried is predictable. |
| Contractor payments | Due dates from AP. |
| Rent/office | 1st of the month. |
| Software subscriptions | Recurring — map to billing dates. |
| Professional services | Invoice dates + net-30. |
| Taxes | Quarterly estimated dates (Apr 15, Jun 15, Sep 15, Jan 15). |
| Sales commissions | End of month following deal close. |
| Other variable | Travel, events, recruiting, equipment — use budget ÷ 52 weeks. |

### 3. Net Cash Flow Per Week

```
Net cash flow (week N) = Total inflows (week N) − Total outflows (week N)
Ending cash (week N)   = Ending cash (week N-1) + Net cash flow (week N)
```

### 4. Build the Forecast Table

| Week Starting | Inflows | Outflows | Net | Ending Cash | Notes |
|---|---|---|---|---|---|
| 2026-04-27 | $45,000 | $68,000 | −$23,000 | $2,824,000 | Payroll week + AWS bill |
| 2026-05-04 | $32,000 | $22,000 | +$10,000 | $2,834,000 | | 
| ... | ... | ... | ... | ... | |
| 2026-07-20 | ... | ... | ... | $2,740,000 | End of 13 weeks |

### 5. Scenario Analysis

Run at least 3 scenarios:

**Base case**: most likely. 80% confidence.
**Bear case**: revenue drops 20%, collections slow by 15 days, costs unchanged.
**Upside case**: revenue beats by 15%, new logo acceleration.

Present all three ending cash positions and the date each would hit zero (if any).

### 6. Key Metrics

- **Zero cash date**: the earliest week ending cash goes negative. This is the single most important number.
- **Months of runway**: ending cash ÷ average monthly net burn.
- **Cash low point**: the lowest ending cash balance during the 13 weeks.
- **Largest outflow week**: plan liquidity around it.

## Outputs

- 13-week cash forecast table (Markdown or CSV)
- Summary dashboard: starting cash, ending cash, net change, zero-cash date
- Scenario comparison table
- Weekly burn rate trend
- Top 3 risks to the forecast with mitigations

## Heuristics

- **"13 weeks" is the standard**: enough to see around corners but not so far that it's fiction. Weekly granularity.
- **Update weekly**: the forecast decays fast. Every Friday afternoon is a good cadence.
- **Assume the worst on collections**: most startups are overly optimistic. Model 45 days for enterprise, 30 for SMB.
- **Seasonality**: Q4 SaaS sales are often 30-40% stronger than Q1. Factor this in.
- **Always model payroll dates first**: they're the largest, most predictable, and most painful to miss.

## Edge cases

- **Annual prepayments**: if a customer pays a full year upfront, spread the cash benefit across the year for forecasting, even though the cash hits all at once.
- **Venture debt draws and repayments**: model interest-only periods vs amortizing periods separately.
- **Currency effects**: if you hold EUR/GBP and spend in USD, model FX rate assumptions.
- **Hiring ramp**: new hires add to payroll in week 3-4, not immediately. Model the lag.

## Linked skills

- Get current cash → `cash-monitoring`
- Model inflows from customers → `accounts-receivable-management`
- Model outflows to vendors → `accounts-payable-management`
- Revenue assumptions → `revenue-forecasting`
- Expense assumptions → `budget-creation-management`
- Payment timing optimization → `working-capital-optimization`

---
name: working-capital-optimization
description: Optimize working capital — improve DPO, accelerate collections, manage inventory, and negotiate payment terms to maximize cash efficiency.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Cash, Treasury, Working Capital, DPO, DSO, Payment Terms, Liquidity, Cash Conversion Cycle]
    related_skills:
      - cash-monitoring
      - cash-forecasting
      - accounts-receivable-management
      - accounts-payable-management
      - banking-relationship-management
---

# Working Capital Optimization

Optimize the cash conversion cycle — the time between spending cash and collecting it back. Improve DPO (days payable outstanding), accelerate collections, reduce cash tied up in operations, and negotiate better payment terms.

## When to use

- "Optimize our working capital"
- "Improve our cash conversion cycle"
- "Should we negotiate better payment terms?"
- "How can we extend DPO without damaging relationships?"
- "Analyze our working capital efficiency"

## Inputs

1. **Current AP and AR data** — from `accounts-payable-management` and `accounts-receivable-management`.
2. **Current payment terms** — per vendor and per customer.
3. **Cash forecast** — from `cash-forecasting` to see impact of changes.
4. **Revenue and expense data** — trailing 12 months.

## Core Metrics

### Cash Conversion Cycle (CCC)

```
CCC = DIO + DSO − DPO

DIO = Days Inventory Outstanding (usually 0 for pure SaaS)
DSO = Days Sales Outstanding (how fast customers pay)
DPO = Days Payable Outstanding (how fast we pay vendors)
```

- **Target CCC**: negative if possible. Get paid before you have to pay.
- **SaaS benchmark**: −10 to +30 days is healthy. > 60 days needs work.

### DPO Optimization

Current DPO by vendor category:

| Vendor Type | Typical Terms | Target DPO | Leverage |
|---|---|---|---|
| Cloud infra (AWS/GCP/Azure) | Net-30 | 35-40 | Low — they're huge. Just pay on time consistently to keep negotiating leverage. |
| SaaS tools | Net-15 to Net-30 | 30-40 | Medium — can negotiate annual terms for better rates AND longer payment cycles. |
| Professional services | Net-30 | 40-50 | High — most firms will accept net-45 or net-60 if you ask. |
| Contractors | Net-15 | 25-30 | Medium — but don't push too hard, they may be living paycheck-to-paycheck. |
| Rent | 1st of month | 5-10 day grace | Low — lease terms are fixed. |

### DSO Optimization

Strategies ranked by impact:

1. **Invoice immediately** — #1 cause of high DSO is sending invoices late. Automate or same-day.
2. **Auto-pay / ACH push**: offer a 2% discount for ACH vs credit card. Saves you both processing fees AND time.
3. **Upfront / milestone billing**: collect at time of booking, not after service delivery. Common in professional services.
4. **Annual prepay with 10-15% discount**: converts 12 months of collections risk into cash today.
5. **Credit card auto-charge**: for SMB customers under $5k/mo, require credit card on file and auto-charge.

## Workflow

### 1. Benchmark Current State

Calculate DPO, DSO, and CCC for the last 3 months. Show the trend.

### 2. Identify Quick Wins

Score each lever:

| Action | Cash Impact | Effort | Risk | Priority |
|---|---|---|---|---|
| Switch largest 3 SaaS subs to annual (negotiate discount) | $30k upfront outlay, $3.6k savings/year | Low | Low | 1 |
| Re-negotiate top 5 vendor terms from net-30 to net-45 | 15 days extra float on $50k/mo = $25k avg cash benefit | Medium | Low | 2 |
| Auto-charge SMB customers vs manual invoicing | Reduces DSO by 5-10 days | Medium | Medium (churn risk) | 3 |
| Offer 10% annual prepay to top 10 customers | $200k cash now vs spread over 12 months | Medium | Medium (dilution) | 4 |

### 3. Model the Impact

For each action, model the cash flow impact week-by-week in the 13-week forecast from `cash-forecasting`.

### 4. Negotiation Playbook

**Vendor payment term extension script:**
> "We're standardizing our payment terms to net-45 to align with our billing cycles. Can we update our agreement starting with the next invoice?"

**Customer prepayment offer:**
> "We're offering a 10% discount for customers who prepay annually. That's $X in savings — want me to switch you over?"

## Outputs

- Working capital dashboard: DPO trend, DSO trend, CCC trend
- Quick-win priority matrix with estimated cash impact
- Negotiation templates for top 10 vendors and customers
- 13-week cash flow impact of proposed changes (integrated with `cash-forecasting`)

## Heuristics

- **Every day of DPO = 1/365th of annual spend in free cash**: extending DPO from 30 to 45 on $500k/yr spend frees up ~$20k permanently.
- **2/10 net-30 is always worth it**: ~36% annualized return. Take it.
- **Cash conversion cycle below zero**: the holy grail. SaaS can get there with annual prepayments.
- **Don't optimize DPO into relationship damage**: your top 5 vendors are partners. Don't stretch the lawyer or the recruiting agency.

## Edge cases

- **Multi-currency working capital**: FX moves can wipe out working capital gains. Hedge if net exposure > $100k.
- **Seasonal businesses**: DSO and DPO will spike. Compare to the same period last year, not last month.
- **Debt covenant constraints**: some loans require minimum liquidity ratios that working capital optimization can affect.
- **Startups with negative gross margin**: working capital optimization is triage, not a cure. Fix the unit economics first (`unit-economics-analysis`).

## Linked skills

- See current cash impact → `cash-monitoring`
- Model in forecast → `cash-forecasting`
- AR optimization tactics → `accounts-receivable-management`
- AP timing tactics → `accounts-payable-management`
- Banking options (credit lines, float) → `banking-relationship-management`

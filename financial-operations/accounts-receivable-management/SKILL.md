---
name: accounts-receivable-management
description: Manage the full AR workflow — customer invoicing, payment collection, DSO tracking, aging reports, and collections escalation.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Financial Operations, Accounts Receivable, Invoicing, Collections, DSO, Revenue]
    related_skills:
      - transaction-processing
      - ledger-management
      - cash-forecasting
      - working-capital-optimization
      - revenue-forecasting
---

# Accounts Receivable Management

Manage every dollar customers owe you. From issuing invoices through payment collection, DSO tracking, aging analysis, and collections escalation. Goal: get paid on time, minimize bad debt, and keep cash flowing.

## When to use

- "Invoice this customer / send invoices"
- "What's our AR aging / who hasn't paid?"
- "Follow up on late payments / collections"
- "What's our DSO?"
- "Reconcile customer payments"

## Inputs

1. **Customer contract / sales data** — customer name, billing terms, amount, frequency, start date.
2. **Existing AR aging** — if available from the ledger.
3. **Payment history** — Stripe/bank records for payment matching.
4. **Customer master** — entity names, billing contacts, payment terms.

## Workflow

### 1. Invoice Generation

- For each invoice to issue, confirm:
  - Customer name and billing entity match.
  - Amount matches the contract/SOW/order.
  - Payment terms (net 15, net 30, upfront, milestone).
  - Invoice number is sequential and unique.
  - Bill-to email/address is correct.
- Draft the invoice. Present for review before sending.
- Post to AR subledger upon issuance.

### 2. Payment Collection & Matching

- Monitor incoming payments (bank feed, Stripe).
- Match each payment to an open invoice:
  - Exact match on amount → auto-apply.
  - Partial payment → apply and flag remaining balance.
  - Overpayment → apply and flag credit.
  - No match → flag for investigation.
- Record payment date for DSO calculation.

### 3. AR Aging Analysis

Calculate and present:

| Customer | 0-30 days | 31-60 days | 61-90 days | 90+ days | Total |
|---|---|---|---|---|---|
| Acme Corp | $10,000 | $0 | $0 | $0 | $10,000 |
| Beta Inc | $5,000 | $5,000 | $0 | $0 | $10,000 |
| Gamma LLC | $0 | $0 | $2,000 | $8,000 | $10,000 |

### 4. DSO Calculation

- **DSO** = (AR balance / Revenue in period) × Days in period
- Calculate trailing 3-month DSO and trend.
- **Good**: DSO < 30 days for monthly-billed SaaS. DSO < 45 for enterprise.
- **Warning**: DSO climbing > 10 days quarter-over-quarter.
- **Critical**: DSO > 60.

### 5. Collections Escalation

| Days Past Due | Action |
|---|---|
| 1-7 | Auto-reminder email (friendly) |
| 8-14 | Second reminder + statement |
| 15-30 | Personal email from account owner |
| 31-60 | Phone call + flag to CEO if strategic account |
| 60+ | Formal demand letter + pause service (if contract allows) |
| 90+ | Escalate to legal / collections agency |

- Track collections notes per customer.

## Outputs

**AR Aging Dashboard:**
- Total AR balance
- DSO (current and trend)
- % of AR in each aging bucket
- Top 5 past-due customers with amounts
- Bad debt reserve recommendation (typically 1-3% of AR for SaaS)

## Heuristics

- **Invoice immediately** — billing lag is the single biggest driver of poor DSO. Same day as the trigger event.
- **Net-30 is a maximum, not a target**: many customers pay net-45 regardless. Structure pricing with early-payment discounts if cash is tight.
- **Annual upfront payments**: offer a 10-15% discount. The cash now is worth more than the revenue later.
- **Enterprise customers**: they almost always pay late. Build a 45-day assumption into your forecast, even if terms say net-30.

## Edge cases

- **Multi-currency AR**: track both original currency and USD. Revalue at each close date.
- **Disputed invoices**: set aside from aging, don't count in DSO, resolve within 30 days.
- **Bad debt write-offs**: threshold-based — auto-write-off < $100 after 180 days. Larger write-offs need CEO approval.
- **Unapplied credits**: sweep and apply quarterly. Don't let credits sit.

## Linked skills

- New customer payment received → `transaction-processing` for categorization.
- Post to books → `ledger-management`.
- Cash inflow planning → `cash-forecasting`.
- Working capital impact → `working-capital-optimization`.
- Revenue recognition tie-in → `revenue-forecasting`.

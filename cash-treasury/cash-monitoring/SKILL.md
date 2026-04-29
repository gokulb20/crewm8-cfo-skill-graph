---
name: cash-monitoring
description: Monitor daily cash position across all accounts, alert on anomalies, track burn rate, and produce a daily cash snapshot for the leadership team.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Cash, Treasury, Cash Position, Burn Rate, Bank Balance, Anomaly Detection]
    related_skills:
      - cash-forecasting
      - bank-reconciliation
      - banking-relationship-management
      - working-capital-optimization
---

# Cash Monitoring

Monitor the company's cash position daily across all bank accounts, payment processors, and deposit accounts. Flag unusual transactions, track burn rate, surface cash anomalies, and produce a daily cash snapshot.

## When to use

- "What's our cash position right now?"
- "Any unusual transactions today?"
- "Daily cash check / cash snapshot"
- "What's our burn rate this month?"
- "Alert me if cash drops below X"

## Inputs

1. **Bank account balances** — current balance for every operating account, via bank API, CSV export, or manual input.
2. **Transaction log (last 30 days)** — for burn rate calculation and anomaly detection.
3. **Stripe/PayPal/processor balances** — funds not yet deposited to the bank.
4. **Expected large inflows/outflows this week** — payroll dates, major vendor payments, expected customer payments.

## Workflow

### 1. Gather Current Balances

For every account, record:
- Account name/nickname
- Financial institution
- Current balance
- Available balance (may differ if there are holds)
- Pending transactions

### 2. Calculate Total Cash Position

```
Cash on hand = sum of all bank account balances
             + sum of all payment processor balances
             + any money market / short-term investment balances

Restricted cash (security deposits, letter of credit collateral) → track separately
```

### 3. Burn Rate Calculation

**Net burn** (most common): cash at end of month − cash at start of month.
**Gross burn**: total operating expenses (excludes revenue).

Rolling 3-month average (more stable than single-month).

### 4. Runway Calculation

```
Runway (months) = Cash on hand / Average monthly net burn
```

- **Green**: > 18 months runway
- **Yellow**: 12–18 months
- **Orange**: 6–12 months — start fundraising or cut burn
- **Red**: < 6 months — critical, immediate action needed

### 5. Anomaly Detection

Scan the last 7 days of transactions. Flag:

- Any single transaction > $5,000 not matching a known vendor pattern.
- Any transaction between 10 PM and 5 AM (unusual for business).
- Round-number transactions ($1,000.00, $10,000.00) — often estimates or manual entries.
- Duplicate payments to the same vendor within 48 hours.
- Transfers between accounts (should not be double-counted).
- Sudden balance decreases > 20% in any single account.
- New counterparties that haven't appeared in the prior 90 days.

### 6. Daily Cash Snapshot

Produce a one-page dashboard:

```
===== DAILY CASH SNAPSHOT - April 28, 2026 =====

TOTAL CASH:        $2,847,000
  Operating:       $2,600,000  (SVB Checking + Mercury)
  Reserves:          $230,000  (Mercury Treasury)
  Processors:         $17,000  (Stripe balance)

BURN RATE:          $85,000/mo  (3-mo trailing net burn)
                     $120,000/mo  (gross burn)

RUNWAY:             33.5 months (net)
                    23.7 months (gross)

FLAGS (last 7 days):
  None / 1 pending / 3 anomalies

CHANGE FROM YESTERDAY:
  Cash: -$14,200  (vendor payments: $12,000, AWS charge: $2,200)
```

## Outputs

- Daily cash snapshot (plain-text dashboard)
- Anomaly report (if any flags)
- Burn rate trend (3-month sparkline or table)
- Runway projection
- Recommendations (if runway < 12 months)

## Heuristics

- **Cash buffer rule**: always keep 2× your monthly gross burn in the operating account, with the rest in a high-yield account or money market fund.
- **Payment processor floats**: Stripe typically holds 2-7 days before depositing. Count the balance, but don't spend it until it's in the bank.
- **FDIC insurance**: $250,000 per account per bank per ownership category. Spread cash across banks or use sweep accounts if balances exceed this.
- **Monitor daily, report weekly**: The CEO doesn't need a daily cash update, but the CFO (or this agent) should check daily.

## Edge cases

- **Multi-currency cash**: convert at the current spot rate. Mark as "subject to FX fluctuation."
- **Venture debt covenants**: if a debt facility has a minimum cash covenant, highlight how close you are to it every day.
- **Weekend/holiday gaps**: bank balances don't update on weekends. Note when the last update was from.
- **Fraud patterns**: BEC (business email compromise) is the #1 fintech startup fraud vector. Flag any payment instruction change that came via email only.

## Linked skills

- Forecast future cash → `cash-forecasting`
- Verify balances against bank → `bank-reconciliation`
- Optimize cash yield → `banking-relationship-management`
- Optimize payment timing → `working-capital-optimization`

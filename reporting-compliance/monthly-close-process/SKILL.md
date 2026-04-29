---
name: monthly-close-process
description: Run the month-end close process end-to-end — revenue recognition, accruals, reconciliations, journal entries, and financial close checklist.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Reporting, Month-End Close, Revenue Recognition, Accruals, Reconciliation, Accounting Close]
    related_skills:
      - ledger-management
      - bank-reconciliation
      - accounts-receivable-management
      - accounts-payable-management
      - payroll-processing
      - financial-statement-generation
      - internal-controls-design
---

# Monthly Close Process

Run the full month-end close — the disciplined process that turns a month of transactions into reliable financial statements. Handle revenue recognition, accruals, reconciliations, adjustments, and the close checklist. Goal: the books are closed within 5-10 business days of month-end, every month.

## When to use

- "Run month-end close"
- "Close the books for [month]"
- "Revenue recognition for the month"
- "Post month-end accruals"
- "Month-end reconciliation checklist"
- "Are we ready to close?"

## The Close Timeline

### Day 1-3: Transaction Cutoff & Subledger Close

| Task | Owner | Dependency |
|---|---|---|
| Stop processing new AP invoices for the month | AP | — |
| Stop processing new AR invoices for the month | AR | — |
| Reconcile all bank accounts to GL (`bank-reconciliation`) | Treasury | Bank statements |
| Reconcile all credit cards to GL | Treasury | Card statements |
| Reconcile AR subledger to GL (`accounts-receivable-management`) | AR | Payments matched |
| Reconcile AP subledger to GL (`accounts-payable-management`) | AP | Invoices entered |
| Verify payroll entries match pay stubs (`payroll-processing`) | Payroll | Payroll register |

### Day 3-5: Revenue Recognition

For SaaS businesses, the critical month-end step:

```
1. Identify all revenue contracts active during the month.
2. Calculate recognized revenue:
   - Subscription: (Total contract value / contract months) × months elapsed this period
   - Usage-based: actual usage × contracted rate
   - Professional services: % of completion or upon delivery
3. Post adjusting entries:
   DR Deferred Revenue, CR Revenue (for amounts earned this period)
   DR Revenue, CR Deferred Revenue (for amounts collected but not yet earned)
4. Reconcile deferred revenue balance = sum of remaining unrecognized amounts across all contracts.
```

### Day 5-7: Accruals & Adjustments

| Accrual Type | How to Calculate | Example |
|---|---|---|
| **Unbilled AP** | Services received but no invoice yet (e.g., lawyer worked in March, bills in April) | Estimate from hourly logs or contract |
| **Payroll accrual** | Days worked in the month but paid next month | (Monthly payroll / working days) × days between last pay date and month-end |
| **Accrued vacation / PTO** | Unused PTO days × daily rate | Only if the company's policy pays out unused PTO |
| **Commissions accrual** | Deals closed this month × commission rate | Even if commission is paid next month |
| **Bonus accrual** | Pro-rata share of expected annual bonus | If bonuses are formulaic |
| **Prepaid amortization** | Total prepaid / months of coverage = monthly amortization | 12-month insurance policy = 1/12 per month |
| **Depreciation** | Asset cost / useful life (months) = monthly depreciation | Straight-line unless a better method applies |
| **Bad debt expense** | Aging-based: 1% of AR 0-30 days, 5% of 31-60, 20% of 61-90, 50% of 90+ | Update the allowance account |

### Day 7-8: Review & Analysis

Before declaring close complete:

1. **Trial balance review**: all accounts have reasonable balances. No negative balances where unexpected.
2. **Flux analysis**: every P&L line item vs prior month and vs same month last year. Flag changes > 20% or > $10k.
3. **Balance sheet tie-out**: cash = bank, AR = subledger, AP = subledger, deferred revenue = schedule.
4. **Gross margin check**: within 2% of expected range. If not, investigate COGS or revenue classification.
5. **Headcount check**: GL payroll expense / number of employees = reasonable average cost per employee.

### Day 8-10: Financial Statement Preparation

Hand off to `financial-statement-generation` for P&L, balance sheet, and cash flow statement production.

## Close Checklist

A comprehensive checklist by account area:

```
=== MONTH-END CLOSE CHECKLIST ===

📥 CASH & BANK
  [ ] All bank accounts reconciled (bank-reconciliation)
  [ ] All credit cards reconciled
  [ ] Stripe/PayPal balance confirmed
  [ ] Outstanding checks > 60 days investigated
  [ ] Bank fees recorded

📥 ACCOUNTS RECEIVABLE
  [ ] AR subledger ties to GL
  [ ] All invoices issued for the month
  [ ] All payments matched
  [ ] Bad debt allowance updated
  [ ] DSO calculated

📥 ACCOUNTS PAYABLE
  [ ] AP subledger ties to GL
  [ ] All invoices entered
  [ ] Recurring AP auto-posted
  [ ] AP aging reviewed (nothing > 90 days unexplained)

📥 PAYROLL
  [ ] Payroll entries posted
  [ ] Payroll accrual posted (if pay date crosses month)
  [ ] PTO accrual updated (if applicable)
  [ ] Benefits invoices matched to employee elections
  [ ] 401(k) contributions and match recorded

📥 REVENUE
  [ ] Revenue recognition entries posted
  [ ] Deferred revenue schedule reconciled
  [ ] Revenue by customer trend reviewed (anomalies?)

📥 PREPAIDS & ACCRUALS
  [ ] Prepaid amortization posted
  [ ] New prepaids identified and set up
  [ ] Unbilled AP accrued
  [ ] All other material accruals posted

📥 FIXED ASSETS
  [ ] Depreciation posted
  [ ] New assets added to register
  [ ] Disposals / write-offs recorded

📥 DEBT
  [ ] Interest accrued
  [ ] Principal repayments recorded
  [ ] Covenant compliance checked

📥 EQUITY
  [ ] New option grants recorded (memo entry)
  [ ] Option exercises recorded (if any)
  [ ] SAFE/note activity recorded (if any)

📥 TAXES
  [ ] Sales tax liability reconciled
  [ ] Payroll tax liability reconciled
  [ ] Income tax provision (if applicable)

📥 FINAL REVIEW
  [ ] Trial balance balanced (debits = credits)
  [ ] Flux analysis completed, variances explained
  [ ] Financial statements drafted
  [ ] Close package sent for review
```

## Outputs

- Completed close checklist
- Trial balance (balanced)
- Flux analysis with commentary
- Revenue recognition summary
- Deferred revenue rollforward
- Prepaid expense rollforward
- "Close complete" sign-off

## Heuristics

- **Close within 5-10 business days**: any longer and the data is stale before anyone sees it.
- **Same process, every month**: predictability catches errors. A changing close process is a broken close process.
- **Close checklist is non-negotiable**: skipping steps to go faster guarantees errors. Follow the checklist.
- **Revenue recognition is the #1 risk area**: it's where most startups get it wrong and where auditors dig deepest.

## Edge cases

- **First month closing with accrual accounting** (transitioning from cash basis): the first accrual close is the hardest. Extra time, extra review.
- **Multi-entity close**: close each entity separately, then consolidate. Intercompany eliminations needed.
- **Acquisition mid-month**: close the acquired entity separately. Post-acquisition results go into consolidated from the close date.
- **Year-end close vs month-end close**: year-end has additional steps (inventory counts, 1099 prep, bonus true-ups, audit prep).

## Linked skills

- Post journal entries → `ledger-management`
- Bank & card reconciliation → `bank-reconciliation`
- AR reconciliation → `accounts-receivable-management`
- AP reconciliation → `accounts-payable-management`
- Payroll verification → `payroll-processing`
- Statement generation → `financial-statement-generation`
- Controls compliance → `internal-controls-design`

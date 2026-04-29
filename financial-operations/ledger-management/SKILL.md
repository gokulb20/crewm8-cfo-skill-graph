---
name: ledger-management
description: Maintain the general ledger — chart of accounts design, journal entries, month-end adjustments, account reconciliations, and trial balance production.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Financial Operations, General Ledger, Chart of Accounts, Journal Entries, Trial Balance, Bookkeeping]
    related_skills:
      - transaction-processing
      - accounts-payable-management
      - accounts-receivable-management
      - payroll-processing
      - bank-reconciliation
      - monthly-close-process
      - financial-statement-generation
---

# Ledger Management

Maintain the general ledger — the single source of truth for every financial transaction. Design and maintain the chart of accounts, record journal entries, perform month-end adjustments, reconcile subledgers, and produce the trial balance.

## When to use

- "Update the general ledger / post these entries"
- "Design / review our chart of accounts"
- "Record this journal entry / adjustment"
- "What accounts do we have?"
- "Reconcile this account"
- "Produce a trial balance"

## Inputs

1. **Chart of accounts** — if none exists, build one. If one exists, read it.
2. **Transaction batches** — from `transaction-processing`, `accounts-payable-management`, `accounts-receivable-management`, `payroll-processing`.
3. **Bank feeds** — for cash account reconciliation.
4. **Prior period trial balance** — for opening balances.

## Chart of Accounts Design

If building from scratch, structure as follows:

### Balance Sheet (1000–2999)

**Assets (1000–1999)**
- 1000 Cash & Cash Equivalents
  - 1010 Operating Cash — Bank A
  - 1020 Operating Cash — Bank B
  - 1030 Stripe/Payment Processor Balance
- 1100 Accounts Receivable
  - 1110 Trade AR
  - 1120 Allowance for Doubtful Accounts (contra)
- 1200 Prepaid Expenses
  - 1210 Prepaid Software
  - 1220 Prepaid Insurance
  - 1230 Prepaid Rent
- 1300 Other Current Assets
  - 1310 Deposits
  - 1320 Employee Advances
- 1400 Fixed Assets
  - 1410 Computer Equipment
  - 1420 Accumulated Depreciation — Equipment (contra)
  - 1430 Leasehold Improvements
  - 1440 Accumulated Depreciation — Leasehold (contra)
- 1500 Other Assets
  - 1510 Security Deposits
  - 1520 Crypto/Digital Assets

**Liabilities (2000–2599)**
- 2000 Accounts Payable
  - 2010 Trade AP
  - 2020 Accrued Expenses
- 2100 Payroll Liabilities
  - 2110 Accrued Payroll
  - 2120 Payroll Tax Payable
  - 2130 Benefits Payable
- 2200 Tax Liabilities
  - 2210 Sales Tax Payable
  - 2220 Income Tax Payable
- 2300 Debt
  - 2310 Convertible Notes — Principal
  - 2320 Venture Debt
  - 2330 Credit Cards Payable
- 2400 Other Liabilities
  - 2410 Deferred Revenue
  - 2420 Customer Deposits

**Equity (2600–2999)**
- 2600 Common Stock
- 2610 Preferred Stock
- 2620 Additional Paid-In Capital
- 2630 SAFE Instruments (equity-classified only)
- 2700 Retained Earnings / Accumulated Deficit
- 2800 Other Comprehensive Income

### Income Statement (4000–9999)

**Revenue (4000–4999)**
- 4000 Product/Subscription Revenue
- 4100 Professional Services Revenue
- 4200 Other Revenue

**Cost of Revenue (5000–5999)**
- 5000 Hosting/Infrastructure
- 5100 Payment Processing Fees
- 5200 Customer Support Salaries

**Operating Expenses (6000–8999)**
- 6000 Research & Development
  - 6010 Engineering Salaries
  - 6020 Cloud Infrastructure — Dev/Test
  - 6030 Engineering Tools & Software
- 7000 Sales & Marketing
  - 7010 Sales Salaries + Commissions
  - 7020 Marketing Salaries
  - 7030 Advertising & Promotion
  - 7040 Events & Conferences
- 8000 General & Administrative
  - 8010 Executive Salaries
  - 8020 Finance & Accounting
  - 8030 Legal
  - 8040 Office & Facilities
  - 8050 Insurance
  - 8060 Travel & Entertainment
  - 8070 Recruiting

**Other Income/Expense (9000–9999)**
- 9000 Interest Income
- 9100 Interest Expense
- 9200 Foreign Exchange Gain/Loss
- 9300 Other Income/Expense

## Workflow

### 1. Journal Entry Creation

For every transaction, create a balanced journal entry:
- **Date**: transaction date.
- **Description**: concise, searchable (include vendor name, invoice #).
- **Debits = Credits**: ALWAYS. The system should verify this.
- **Supporting reference**: link to invoice, receipt, contract, or approval.

### 2. Common Journal Entry Patterns

**Revenue Recognition (SaaS):**
```
DR  Accounts Receivable         $10,000
  CR Revenue                       $8,333  (earned this month)
  CR Deferred Revenue             $1,667  (unearned)
```

**Prepaid Expense:**
```
DR  Prepaid Software            $12,000
  CR Cash                        $12,000

(each month):
DR  Software Expense             $1,000
  CR Prepaid Software             $1,000
```

**Payroll:**
```
DR  Salary Expense              $50,000
DR  Employer Payroll Tax Exp     $3,825
DR  Benefits Expense             $5,000
  CR Cash                        $41,175  (net pay)
  CR Payroll Tax Payable         $3,825
  CR Benefits Payable            $5,000
```

**Depreciation:**
```
DR  Depreciation Expense        $500
  CR Accumulated Depreciation    $500
```

### 3. Month-End Close Adjustments

At each period end, post:
- Accrued expenses (unbilled services, payroll accrual)
- Deferred revenue amortization
- Prepaid expense amortization
- Depreciation
- Bad debt expense (if not automated)
- Foreign exchange revaluation

Hand off to `monthly-close-process` for the full checklist.

### 4. Account Reconciliation

For every balance sheet account, quarterly:
- **Cash** → reconcile to bank statement (`bank-reconciliation`)
- **AR** → reconcile AR subledger to GL
- **AP** → reconcile AP subledger to GL
- **Prepaid** → amortization schedule vs GL balance
- **Deferred Revenue** → revenue recognition schedule vs GL balance
- **Fixed Assets** → asset register vs GL
- **Debt** → lender statements vs GL

### 5. Trial Balance

Produce a trial balance showing:
- Account number, name
- Beginning balance
- Debits and credits for the period
- Ending balance
- Debit/credit totals must match

## Outputs

- Chart of accounts (Markdown table or CSV)
- Trial balance (Markdown table)
- Journal entry log for the period
- Reconciliation reports for flagged accounts
- Period-over-period flux analysis (> 20% change in any account flagged)

## Heuristics

- **Account numbering**: leave gaps (e.g., 1010, 1020, not 1001, 1002) for future additions.
- **Accrual basis**: always. Cash-basis is OK for very early stage but transition to accrual before any serious fundraising or revenue.
- **Materiality threshold**: don't sweat adjustments < $500 for a startup with > $1M annual spend.
- **Consistency**: once a transaction type is categorized one way, ALWAYS categorize it that way. If a change is needed, document it.

## Edge cases

- **SAFE notes on the balance sheet**: If the SAFE has no mandatory redemption and settlement is in equity, classify as equity. If there's a redemption feature or it's probable to settle in cash, classify as a liability. Hand off to `cap-table-management`.
- **Multi-entity**: separate GLs per entity, consolidated at the parent level.
- **Virtual currencies / crypto**: fair value through P&L at each reporting date.
- **R&D tax credit**: track qualified research expenses separately — a subledger within engineering spend.

## Linked skills

- Categorize raw transactions → `transaction-processing`
- Vendor payables → `accounts-payable-management`
- Customer receivables → `accounts-receivable-management`
- Payroll entries → `payroll-processing`
- Cash reconciliation → `bank-reconciliation`
- Month-end close checklist → `monthly-close-process`
- Generate from trial balance → `financial-statement-generation`

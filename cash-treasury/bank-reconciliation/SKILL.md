---
name: bank-reconciliation
description: Reconcile bank accounts and credit cards monthly — match every transaction to the ledger, resolve exceptions, track uncleared items, and document the process.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Cash, Treasury, Bank Reconciliation, Transaction Matching, Credit Card Reconciliation, Accounting]
    related_skills:
      - transaction-processing
      - ledger-management
      - cash-monitoring
      - accounts-payable-management
      - accounts-receivable-management
---

# Bank Reconciliation

Reconcile every bank account and corporate credit card each month. Match bank transactions to the general ledger, resolve discrepancies, track uncleared items, and ensure the books reflect reality. Goal: the GL cash balance always ties to the bank.

## When to use

- "Reconcile the bank accounts"
- "Match these transactions"
- "Why doesn't the GL cash balance match the bank?"
- "Reconcile corporate cards"
- "Month-end bank reconciliation"

## Inputs

1. **Bank statement** — full transaction history for the period (CSV, PDF, or API).
2. **GL cash account detail** — from `ledger-management`.
3. **AP and AR subledgers** — for vendor payment and customer receipt matching.
4. **Prior month reconciliation** — the ending reconciled balance becomes this month's starting point.

## Workflow

### 1. Start with Prior Reconciliation

```
Beginning book balance = Prior month reconciled ending balance
Beginning bank balance = Prior month reconciled ending balance (they should match)
```

If the prior month didn't tie, start by resolving last month's outstanding items FIRST.

### 2. Import Bank Transactions

For each bank account and credit card, get all transactions for the period. Normalize to:
- Date, description, amount, type (debit/credit), bank reference number.

### 3. Match to Ledger Transactions

For each bank transaction, find the corresponding GL entry:

**Auto-match rules** (high confidence):
- Same date (±1 day for ACH settlement lag), same exact amount.
- Same counterparty name (case-insensitive fuzzy match on vendor/customer name).
- Transaction reference numbers match.

**Manual match rules** (medium confidence, flag for review):
- Same amount but different date (2-5 days off) — could be settlement delay.
- Single bank transaction matching multiple GL entries (batch payments).
- Multiple bank transactions matching a single GL entry (split payments).

**No match**:
- Bank transaction with no GL entry → missing from books.
- GL entry with no bank transaction → uncleared / outstanding / duplicate.

### 4. Identify Reconciling Items

Standard reconciling items:

| Type | Example | Treatment |
|---|---|---|
| **Deposits in transit** | Customer check deposited but not yet cleared | Add to bank balance |
| **Outstanding checks** | Check issued but not cashed | Deduct from bank balance |
| **Bank fees not yet recorded** | Monthly maintenance fee, wire fee | Record in GL |
| **Interest income not yet recorded** | Interest earned on account balance | Record in GL |
| **ACH settlements in flight** | Payroll sent but not debited | Track, should clear in 1-3 days |
| **Bank errors** | Wrong amount debited/credited | Dispute with bank immediately |

### 5. Produce Reconciliation Statement

```
===== BANK RECONCILIATION - SVB Operating Account =====
Period: April 2026

Ending balance per bank statement:        $1,842,300.00
Add: Deposits in transit                     $45,000.00
Less: Outstanding checks                    ($12,300.00)
Adjusted bank balance:                    $1,875,000.00

Ending balance per GL:                    $1,870,500.00
Add: Interest not yet recorded                $2,100.00
Less: Bank fees not yet recorded             ($1,600.00)
Add: Deposits recorded but not in bank       $45,000.00
Less: Checks recorded but not cleared      ($12,300.00)
Less: Payroll ACH in transit               ($28,700.00)
Adjusted book balance:                    $1,875,000.00

Difference:                                       $0.00 ✓ RECONCILED
```

### 6. Track Uncleared Items

Maintain a list of uncleared items older than:
- **7 days**: flag as "attention needed"
- **30 days**: flag as "stale — investigate"
- **60 days**: flag as "potential error — contact bank or counterparty"

## Outputs

- Bank reconciliation statement per account (formatted as above)
- Uncleared items register with age analysis
- Summary of adjustments needed to the GL
- Reconciliation status: `RECONCILED | RECONCILED WITH ITEMS | UNRECONCILED`

## Heuristics

- **Reconcile monthly, no exceptions**: it's easy to skip, but every skipped month makes the next one 10x harder.
- **Bank feed delays**: most banks have a 1-2 day lag. Always reconcile as of the statement date, not "today."
- **Credit card reconciliation**: reconcile to the card statement date, not calendar month-end. Cards rarely align.
- **Reconciliation is a control**: it catches fraud, errors, and bad entries. Don't treat it as a clerical nuisance.

## Edge cases

- **Multi-currency accounts**: reconcile in the account's native currency first, then translate for consolidation.
- **Zero-balance accounts**: "sweep" accounts that auto-transfer — reconcile the sweep activity, not the zero balance.
- **Merged transactions**: some banks batch multiple ACH payments into one line. Unbundle using the payment run detail.
- **Fraud indicators in reconciliation**: duplicate withdrawals, unfamiliar vendors, small "test" transactions before large withdrawals.

## Linked skills

- Categorize unmatched transactions → `transaction-processing`
- Post reconciling journal entries → `ledger-management`
- Cross-check cash balance → `cash-monitoring`
- Verify vendor payments cleared → `accounts-payable-management`
- Match customer deposits → `accounts-receivable-management`

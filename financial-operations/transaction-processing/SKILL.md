---
name: transaction-processing
description: Process daily financial transactions — invoices, expenses, receipts — with proper categorization, reconciliation, and general ledger posting.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Financial Operations, Transactions, Invoicing, Expenses, Receipts, Bookkeeping]
    related_skills:
      - ledger-management
      - bank-reconciliation
      - accounts-payable-management
      - accounts-receivable-management
---

# Transaction Processing

Process every financial transaction hitting the business — invoices received/sent, expense reports, receipts, credit card charges, and reimbursements. Goal: every dollar in and out is categorized, reconciled, and ready for ledger posting.

## When to use

- "Process these transactions / receipts / invoices"
- "Categorize these expenses"
- "Enter these into the books"
- Upload of receipt images, CSV exports from bank/Stripe/QuickBooks, or raw transaction lists.

## Inputs

The agent must gather or receive:
1. **Transaction source data** — CSV export, bank feed, API dump, or manual list. Must include: date, amount, counterparty, description.
2. **Chart of accounts** — if not already known, load via `ledger-management` skill.
3. **Previous period categorization** — optional, for consistency checking.

## Workflow

1. **Parse the transaction file**: detect format (CSV, JSON, PDF table). Extract: date, amount, counterparty, description, payment method.
2. **Deduplicate**: Check for duplicates against the existing transaction log. Flag any transaction that already appears.
3. **Auto-categorize each transaction** using these rules:
   - **Software/subscriptions** → `Software & Subscriptions`
   - **Payroll/contractors** → `Payroll & Contractors`
   - **Rent/office** → `Facilities`
   - **Marketing/ads** → `Marketing`
   - **Travel/meals** → `Travel & Entertainment`
   - **Legal/professional services** → `Professional Services`
   - **Loan payments/interest** → `Debt Service`
   - **Revenue from customers** → `Revenue`
   - **Investments/grants** → `Other Income`
   - Everything else → assign best-guess category and **flag for review**.
4. **Flag anomalies**:
   - Duplicate amounts to the same vendor in the same week.
   - Transactions over an outlier threshold (3x the median of the same category).
   - Round numbers that look like estimates rather than actuals.
   - Missing counterparty or description.
5. **Prepare the output** — a categorized transaction log.
6. (Optional) **Post to ledger** — hand off to `ledger-management`.

## Outputs

A structured table (Markdown or CSV):

| Date | Description | Counterparty | Amount | Category | Confidence | Flag |
|---|---|---|---|---|---|---|
| 2026-04-01 | Stripe payout | Stripe | $12,450.00 | Revenue | HIGH | — |
| 2026-04-02 | AWS Invoice #8932 | AWS | $3,421.00 | Software & Subs | HIGH | — |
| 2026-04-03 | Lunch — Joe's Diner | Joe's Diner | $42.18 | Travel & Entertain | MEDIUM | REVIEW: personal vs business? |

Summary statistics at the top:
- Total transactions processed
- By category (pie or table)
- Flagged count / review-needed count
- Uncategorized count

## Heuristics

- SaaS charges that repeat monthly should always map to the same category — flag if a category flips month-over-month.
- Any single transaction > $5,000 without a counterparty name is **HIGH PRIORITY review**.
- Stripe/PayPal payouts net of fees: record gross revenue AND the Stripe fee as a separate line (`Payment Processing Fees`).

## Edge cases

- **Multi-currency**: record both the original currency amount and the USD-equivalent using the rate on the transaction date.
- **Refunds/credits**: categorize as negative entries in the same category, not as standalone entries.
- **Prepaid expenses**: flag for accrual treatment (hand off to `ledger-management`).
- **Founder expenses**: extra scrutiny — tag "Founder" and flag if > $500 without receipt.

## Linked skills

- Done categorizing? → Hand off to `ledger-management` for journal entry creation.
- Need to verify against bank? → Hand off to `bank-reconciliation`.
- Processing vendor-specific invoices? → Use `accounts-payable-management`.
- Processing customer payments? → Use `accounts-receivable-management`.

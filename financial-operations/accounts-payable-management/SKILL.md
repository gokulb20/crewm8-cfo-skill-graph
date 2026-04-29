---
name: accounts-payable-management
description: Manage the full AP workflow — vendor invoices, payment scheduling, approval routing, vendor reconciliation, and aging tracking.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Financial Operations, Accounts Payable, Vendors, Invoices, Payments, AP Aging]
    related_skills:
      - transaction-processing
      - ledger-management
      - cash-forecasting
      - working-capital-optimization
      - bank-reconciliation
---

# Accounts Payable Management

Manage every dollar the company owes to vendors. From invoice receipt through approval, payment scheduling, and reconciliation. Goal: pay the right amount, to the right vendor, at the right time — optimizing for cash without damaging relationships.

## When to use

- "Pay these vendor invoices"
- "What's our AP aging look like?"
- "Schedule this week's payments"
- "Reconcile this vendor's account"
- "Approve these invoices for payment"

## Inputs

1. **Invoice stack** — PDFs, email bodies, or a CSV listing: vendor name, invoice number, date, amount, due date, line items.
2. **Vendor master list** — names, payment terms, banking details.
3. **Current AP aging report** — if available; if not, build one from the ledger.
4. **Cash position / forecast** — from `cash-forecasting` skill to time payments.

## Workflow

### 1. Invoice Intake & Validation

- Extract from PDF/email: vendor name, invoice number, invoice date, due date, amount, line items.
- Validate:
  - Invoice number is not a duplicate of one already paid/posted.
  - Amount matches the PO or contract (if available).
  - Vendor exists in the vendor master.
- Flag if: no PO match, amount mismatch > $50, no vendor on file, past due immediately.

### 2. Approval Routing

- **< $1,000** → Department manager approval.
- **$1,000 – $10,000** → Department manager + CEO/COO.
- **> $10,000** → Full approval chain including CFO review.
- Track approval status per invoice: `Pending | Approved | Rejected | Query`.

### 3. Payment Scheduling

- Sort all approved invoices by due date.
- Group by vendor (one payment run per vendor per week, unless urgent).
- Recommend payment dates using these rules:
  - Pay net-30 on day 28, never early without a discount incentive.
  - Pay net-15 on day 13.
  - If the vendor offers a 2/10 net 30 discount, always recommend paying within the discount window — it's an ~36% annualized return.
  - Stretch payments when cash is tight but never > 15 days past due without a conversation.

### 4. Payment Execution (review-only)

- Prepare a payment run summary: list of vendors, amounts, bank accounts to debit, total cash outflow.
- **Do not execute** — present for human approval.
- Once approved, record payments into the ledger.

### 5. Vendor Reconciliation

- Monthly: pull the vendor statement, match to the AP subledger.
- Flag any unmatched items.
- Resolve discrepancies: missing invoices, duplicate payments, credit notes not applied.

## Outputs

**AP Aging Summary:**

| Aging Bucket | Count | Total |
|---|---|---|
| Current | 34 | $82,400 |
| 1-30 days | 5 | $12,100 |
| 31-60 days | 2 | $3,200 |
| 60+ days | 0 | $0 |

**Payment Run Proposal:**

| Vendor | Invoice # | Due Date | Amount | Recommend Pay Date |
|---|---|---|---|---|
| AWS | INV-8922 | 2026-05-01 | $3,421 | 2026-04-28 |
| Deel | INV-4412 | 2026-05-05 | $1,200 | 2026-05-02 |

**Flagged Items:**
- Duplicate invoice numbers
- Vendors with missing W-9/W-8BEN
- Approaching-credit-limit vendors

## Heuristics

- **AP turnover (DPO)**: target 30-45 days for SaaS startups. Below 20 = paying too fast. Above 60 = may be damaging relationships.
- **2/10 net 30**: always worth it — annualized interest saved far exceeds any line of credit rate.
- **Recurring vendors**: auto-approve if amount is within 10% of the running average and same line items.
- **New vendors**: require W-9/W-8BEN before first payment.

## Edge cases

- **International vendors**: currency conversion, withholding tax requirements, W-8BEN.
- **Prepayments**: amortize monthly, not expensed all at once.
- **Credit memos**: net against the next invoice, don't request a refund unless > $500.
- **1099 reporting**: track cumulative payments per vendor for year-end 1099-NEC/MISC filing.

## Linked skills

- Post invoices → `ledger-management`
- Verify payments cleared bank → `bank-reconciliation`
- Factor AP into cash plan → `cash-forecasting`
- Optimize payment timing strategy → `working-capital-optimization`
- Raw invoice data needs categorizing → `transaction-processing`

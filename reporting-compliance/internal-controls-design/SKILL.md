---
name: internal-controls-design
description: Design and maintain internal controls — segregation of duties, approval matrices, process documentation, audit trails, and a startup-appropriate control environment.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Reporting, Internal Controls, Segregation of Duties, Audit Trails, SOX-lite, Process Documentation]
    related_skills:
      - monthly-close-process
      - audit-preparation
      - ledger-management
      - bank-reconciliation
      - accounts-payable-management
      - accounts-receivable-management
      - payroll-processing
---

# Internal Controls Design

Design, document, and maintain a startup-appropriate internal control environment. Implement segregation of duties, approval matrices, process documentation, audit trails, and monitoring. Goal: the right controls at the right time — enough to prevent fraud and errors without slowing the business down.

## When to use

- "Design our internal controls"
- "Who should approve what?"
- "Do we have segregation of duties?"
- "Document this financial process"
- "Control environment review"
- "Are we SOX-ready?" (if preparing for IPO)

## The Startup Control Framework

Startups don't need SOX-level controls. They need **pragmatic controls**:

| Stage | Control Level | Focus |
|---|---|---|
| **Pre-seed / Seed** (< 15 people) | Minimal viable controls | Fraud prevention, cash controls |
| **Series A** (15-50 people) | Lightweight controls | Approval matrices, basic segregation |
| **Series B** (50-150 people) | Structured controls | Documented processes, audit trails |
| **Pre-IPO / Series C+** (150+ people) | SOX-lite / SOX-ready | Fully documented, tested, attested |

## Key Control Areas

### 1. Cash Controls (Highest Priority)

Cash is the #1 fraud risk for startups.

```
CONTROL: Segregation of Duties - Cash Disbursements

  Person A: Initiates payment (prepares the payment run)
  Person B: Approves payment (reviews and authorizes)
  Person C: Reconciles bank account (independent verification)

  Risk if not segregated: One person could create a fake vendor,
  approve the payment, and reconcile it away.
```

For very small teams (3-5 people): the CEO reviews every payment over $500. A monthly bank rec by someone not involved in payments. This is the bare minimum.

### 2. Approval Matrix

Define who can approve what:

| Transaction Type | Up to $1,000 | $1,000-$5,000 | $5,000-$25,000 | $25,000+ |
|---|---|---|---|---|
| Vendor Payments | Dept Head | Dept Head + CEO | CEO + CFO | CEO + CFO + Board (if > $50k) |
| Expense Reports | Manager | Manager + CEO | CEO | CEO + CFO |
| New Hires (salary) | Dept Head + CEO | CEO + CFO | CEO + CFO + Board | CEO + CFO + Board |
| Contractors | Dept Head | Dept Head + CEO | CEO + CFO | CEO + CFO |
| Software Subscriptions | Dept Head | Dept Head + CEO | CEO + CFO | CEO + CFO |
| Customer Contracts / Pricing | Sales Manager + CEO | CEO + CFO | CEO + CFO + Board | Board |
| Equity Grants | N/A | CEO | CEO + Board | Board |

### 3. Segregation of Duties Matrix

For each key process, identify incompatible duties:

| Process | Duty 1 (Initiate) | Duty 2 (Approve) | Duty 3 (Record) | Duty 4 (Reconcile) |
|---|---|---|---|---|
| Vendor Payments | AP Clerk / Office Manager | CEO / CFO | Accountant | Accountant (different person) or CEO |
| Payroll | HR / Office Manager | CEO | Accountant / Payroll Provider | Accountant or CEO |
| Customer Invoicing | Sales / Account Manager | Sales Manager | Accountant | Accountant or CEO |
| Expense Reimbursement | Employee | Manager + CEO (if > $500) | Accountant | CEO (spot check) |
| Journal Entries | Accountant | CEO / CFO | Accountant | CEO / CFO (monthly review) |
| Bank Reconciliation | Accountant | — | — | CEO / CFO (review completed rec) |

For very small teams, document **compensating controls** where true segregation is impossible:
> "Jane both initiates and records AP payments. Compensating control: CEO reviews ALL payments over $500 before they go out, and reviews the full AP register monthly."

### 4. Process Documentation

For each key financial process, document:

```
PROCESS: Accounts Payable - Vendor Payments

Purpose: Ensure all vendor payments are valid, approved, and accurately recorded.

Frequency: Weekly payment run (Thursdays).

Steps:
  1. AP receives vendor invoice (email or portal).
  2. AP verifies: vendor is in master, amount matches PO/estimate, not a duplicate.
  3. AP enters invoice into [system] with coding (account, department).
  4. System routes for approval based on the amount matrix.
  5. Approved invoices batched for weekly payment run.
  6. Payment run reviewed by CEO (all payments > $500).
  7. After approval, payments executed (ACH, check, wire).
  8. Payments recorded in GL, AP subledger updated.
  9. Monthly: AP subledger reconciled to GL.
  10. Monthly: Top 10 vendor statements reconciled to AP subledger.

Systems: QuickBooks / Xero / Netsuite, Bill.com / Brex / Ramp

Controls:
  - Invoice approval required before payment (preventive).
  - CEO reviews all payments > $500 (detective).
  - Monthly AP reconciliation (detective).
  - Vendor master changes require CEO approval (preventive).
  - New vendors require W-9 before first payment (preventive).

Evidence retained:
  - Approved invoices (digital or physical).
  - Payment run approval (email or system log).
  - Reconciliation reports.
  - W-9 forms.

Risks if control fails:
  - Duplicate payment.
  - Payment to wrong vendor.
  - Payment for goods/services not received.
  - Fraud (payment to fictitious vendor).
```

### 5. Information Technology Controls

Minimal IT controls for startups:

- [ ] **Access controls**: who has admin access to accounting systems, bank portals, and payroll?
- [ ] **Password policy**: no shared passwords. 2FA required on all financial systems and bank accounts.
- [ ] **Audit trails**: all financial systems must have audit trails enabled (who did what, when).
- [ ] **Backup**: financial data backed up daily. Test the restore.
- [ ] **Termination checklist**: revoke access to all financial systems within 24 hours of departure.

### 6. Monitoring & Testing

Quarterly, test that controls are actually working:

| Control | Test Procedure | Frequency |
|---|---|---|
| Payment approval | Sample 10 payments, verify approval evidence | Quarterly |
| Bank reconciliation | Review last 3 reconciliations, verify they tie | Monthly |
| Vendor master changes | Review all vendor additions, verify W-9 on file | Quarterly |
| Journal entry review | Review all manual JE's > $5,000 for support | Quarterly |
| Access review | Review who has access to each system, verify still appropriate | Quarterly |
| Payroll verification | Sample 3 payroll runs, verify against employment agreements | Semi-annually |

## Workflow

1. **Assess current state**: what controls exist? What's missing?
2. **Prioritize by risk**: start with cash controls, then approval matrix, then process docs.
3. **Document in proportion to the stage**: seed-stage controls fit on 2 pages. Series B controls are a proper manual.
4. **Train the team**: everyone who touches financial processes must understand the controls.
5. **Test quarterly**: controls that aren't tested degrade quickly.
6. **Evolve as the company grows**: revisit the control framework after every funding round and every 2x in headcount.

## Outputs

- Control environment assessment (what's in place, what's missing)
- Approval matrix (ready for implementation)
- Segregation of duties matrix
- Process documentation for key cycles (AP, AR, Payroll, Close)
- Quarterly control testing schedule
- Remediation plan for gaps

## Heuristics

- **Cash controls first**: 90% of startup fraud is cash-related. Control the bank accounts, control the risk.
- **CEO review is the most powerful startup control**: in a 10-person company, the CEO reviewing every payment > $500 is more effective than any formal system.
- **Controls should be proportional**: don't build SOX controls for a seed-stage startup. But don't have NO controls either.
- **Document when you can't segregate**: compensating controls are valid. Document them and test them.
- **Audit trail > manual approval**: a system that logs who did what is often better than an email approval chain.

## Edge cases

- **Remote / distributed teams**: physical controls (locked check stock, secure filing) don't apply. Digital controls (2FA, access logs, audit trails) matter more.
- **Crypto / digital asset companies**: wholly different control needs. Multi-sig wallets, hardware keys, on-chain verification.
- **International subsidiaries**: local statutory audit requirements may impose additional control requirements.
- **Whistleblower / reporting mechanism**: at Series A+, have a way for employees to report concerns confidentially. It's a requirement for a strong control environment.

## Linked skills

- Close process design → `monthly-close-process`
- Audit readiness → `audit-preparation`
- Ledger controls → `ledger-management`
- Bank controls → `bank-reconciliation`
- AP controls → `accounts-payable-management`
- AR controls → `accounts-receivable-management`
- Payroll controls → `payroll-processing`

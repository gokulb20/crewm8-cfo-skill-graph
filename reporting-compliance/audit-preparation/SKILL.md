---
name: audit-preparation
description: Prepare for financial audits — schedules, reconciliations, documentation, walkthroughs, PBC (prepared by client) lists, and finding resolution.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Reporting, Audit, Audit Preparation, External Audit, Internal Audit, PBC, SOX-lite]
    related_skills:
      - monthly-close-process
      - financial-statement-generation
      - internal-controls-design
      - ledger-management
      - bank-reconciliation
---

# Audit Preparation

Prepare for and support the annual financial statement audit. Organize schedules, gather documentation, manage the PBC (Prepared By Client) list, support walkthroughs, and resolve auditor findings. Goal: the audit finishes on time, on budget, with minimal findings.

## When to use

- "Prepare for our audit"
- "Build the PBC list"
- "Organize audit support documentation"
- "What does the auditor need?"
- "Respond to auditor questions"
- "Resolve an audit finding"

## Audit Timeline

### 3 Months Before Audit Start

| Task |
|---|
| Reconcile ALL balance sheet accounts to supporting schedules |
| Ensure all bank accounts are reconciled through year-end |
| Verify AR and AP subledgers tie to GL |
| Reconcile deferred revenue schedule to GL |
| Ensure all prepaid schedules are current |
| Fixed asset register reconciled to GL, depreciation calculated |
| Equity rollforward prepared, all option grants documented |
| All debt agreements summarized with interest calculations |
| Related party transactions identified and documented |
| Legal letter prepared for attorney confirmation |

### 1 Month Before

| Task |
|---|
| Final year-end close completed (`monthly-close-process`) |
| Financial statements drafted (`financial-statement-generation`) |
| All significant estimates documented (bad debt, warranty, revenue recognition) |
| Unusual transactions explained and documented |
| Subsequent events reviewed through the expected audit report date |
| Management representation letter drafted |

### During the Audit (Typically 4-8 weeks)

| Task |
|---|
| Respond to PBC requests within 48 hours |
| Schedule walkthroughs for key processes |
| Provide supporting documentation for all material balances |
| Explain any variances or unusual transactions |
| Address auditor questions promptly |
| Track open items and follow up daily |

## PBC (Prepared By Client) List

Standard audit PBC requests:

### General
- [ ] Trial balance (as of and for the year ended)
- [ ] General ledger detail for all accounts
- [ ] Board meeting minutes
- [ ] Organizational chart
- [ ] Accounting policies and procedures manual

### Cash
- [ ] Bank confirmations (or bank statements)
- [ ] Bank reconciliations for all accounts at year-end
- [ ] Investment statements

### AR & Revenue
- [ ] AR aging summary
- [ ] Revenue by customer for the year
- [ ] Top 10 customer contracts / agreements
- [ ] Deferred revenue schedule and rollforward
- [ ] Bad debt allowance calculation

### AP & Expenses
- [ ] AP aging summary
- [ ] Top 10 vendor contracts / agreements
- [ ] Prepaid expense schedule and rollforward
- [ ] Accrued expense schedule

### Payroll & HR
- [ ] Payroll register for the year
- [ ] Payroll tax filings (941, 940, state)
- [ ] Employee roster with compensation
- [ ] Option grant list and board approvals
- [ ] 401(k) plan documents and filings

### Equity & Debt
- [ ] Cap table (fully diluted)
- [ ] All stock purchase / SAFE / note agreements
- [ ] Board consents for all equity issuances
- [ ] 409A valuation report
- [ ] Debt agreements and amortization schedules
- [ ] Covenant compliance calculations

### Fixed Assets
- [ ] Fixed asset register (additions, disposals, depreciation)
- [ ] Proof of ownership for major assets

### Tax
- [ ] Income tax returns (federal and state)
- [ ] Sales tax returns
- [ ] Tax notice correspondence

### Legal & Commitments
- [ ] Legal letter (sent to all attorneys)
- [ ] Lease agreements
- [ ] Insurance policies
- [ ] Any litigation or claims (current, pending, threatened)
- [ ] Contractual commitments and contingencies

## Workflow

### 1. Year-End Close Quality Check

Before the auditors arrive:
- Reconcile every balance sheet account > $1,000.
- Verify intercompany accounts (if multiple entities) are eliminated.
- Confirm revenue recognition for all material contracts.
- Scan for unusual journal entries (round numbers, weekend dates, unexpected accounts).

### 2. Build the Audit Binder

Organize all PBC items into a structured folder:

```
📁 FY2026 Audit
  ├── 01 — Trial Balance & GL Detail
  ├── 02 — Cash & Bank
  ├── 03 — AR & Revenue
  ├── 04 — AP & Expenses
  ├── 05 — Payroll & HR
  ├── 06 — Equity & Debt
  ├── 07 — Fixed Assets
  ├── 08 — Tax
  └── 09 — Legal & Commitments
```

### 3. Walkthrough Preparation

For each key process (revenue, AP, payroll, equity), prepare:
- Process narrative / flowchart.
- 2-3 sample transactions with full documentation (contract → invoice → payment → GL posting).
- Control descriptions for each step.

### 4. Auditor Interaction Management

- **Point person**: one person manages all auditor communication.
- **Response time**: > 48 hours for any request.
- **Weekly check-ins**: 15-minute status call to track progress and open items.
- **Issue escalation**: any potential finding or adjustment should be escalated to the CEO/CFO immediately.

### 5. Finding Resolution

When an auditor raises a finding:
1. Understand the issue completely (what's the problem, what's the impact?).
2. Investigate the root cause.
3. Propose a remediation plan with a timeline.
4. Implement the fix (correcting entry, process change).
5. Document the resolution.

## Outputs

- Audit readiness assessment (what's ready, what's not)
- Complete PBC list with status tracking
- Audit binder (organized by section)
- Walkthrough documentation package
- Open items tracker
- Post-audit summary (findings, adjustments, improvements for next year)

## Heuristics

- **Reconcile everything before the auditors arrive**: they find what you didn't reconcile. No surprises.
- **Document unusual items proactively**: an unexplained $50k journal entry will consume hours of auditor time. A one-paragraph explanation resolves it in 5 minutes.
- **Auditors aren't your enemy**: they're a control function. They'll find things. It's not personal.
- **Every finding is a process improvement opportunity**: fix the root cause, not just the symptom.

## Edge cases

- **First-time audit**: expect 50% more time and cost. You're building everything from scratch.
- **PCAOB vs AICPA standards**: if you're going public or are a public company, the audit standard is higher (PCAOB). Plan accordingly.
- **Material weakness vs significant deficiency**: a material weakness is serious — it means the financials could be materially misstated. A significant deficiency is less severe but still needs fixing.

## Linked skills

- Books closed and clean → `monthly-close-process`
- Statements ready → `financial-statement-generation`
- Process documentation → `internal-controls-design`
- Account reconciliations → `ledger-management`
- Bank tie-out → `bank-reconciliation`

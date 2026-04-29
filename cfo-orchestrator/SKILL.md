---
name: cfo-orchestrator
description: Meta-skill that routes CFO requests to the correct sub-skills. Entrypoint for all startup finance tasks.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, CFO, Orchestrator, Startup, Routing]
    related_skills:
      - transaction-processing
      - accounts-payable-management
      - accounts-receivable-management
      - payroll-processing
      - ledger-management
      - subscription-management
      - cash-monitoring
      - cash-forecasting
      - working-capital-optimization
      - bank-reconciliation
      - banking-relationship-management
      - data-room-management
      - fundraising-financials
      - cap-table-management
      - investor-relations
      - fundraising-process-management
      - term-sheet-analysis
      - budget-creation-management
      - revenue-forecasting
      - scenario-planning
      - unit-economics-analysis
      - business-case-modeling
      - forecast-accuracy-tracking
      - monthly-close-process
      - financial-statement-generation
      - board-reporting
      - audit-preparation
      - tax-compliance-management
      - internal-controls-design
      - pricing-strategy-advisory
      - profitability-analysis
      - strategic-initiative-modeling
      - risk-management
      - cost-optimization
      - headcount-and-comp-planning
---

# CFO Orchestrator

This is the master router for all CFO-related tasks. When a user describes a startup finance task, match it to the appropriate sub-skill(s) below. Many tasks will chain 2-3 skills. Always load the relevant `SKILL.md` via the skill system before beginning work.

## Routing Map

### Tier 1: Financial Operations

| User says something like... | Load this skill |
|---|---|
| "Process these invoices / expenses / receipts / transactions" | `transaction-processing` |
| "Pay these vendor invoices / schedule payments / reconcile a vendor" | `accounts-payable-management` |
| "Invoice this customer / collect payment / track DSO" | `accounts-receivable-management` |
| "Run payroll / calculate tax withholding / track benefits" | `payroll-processing` |
| "Update the general ledger / journal entries / chart of accounts" | `ledger-management` |
| "Manage our SaaS subscriptions / track renewals / optimize costs" | `subscription-management` |

### Tier 2: Cash & Treasury

| User says something like... | Load this skill |
|---|---|
| "What's our cash position? / Any unusual transactions? / Daily cash check" | `cash-monitoring` |
| "Build a cash forecast / 13-week forecast / scenario cash model" | `cash-forecasting` |
| "Optimize payment timing / improve DPO / working capital" | `working-capital-optimization` |
| "Reconcile bank accounts / match transactions / card reconciliation" | `bank-reconciliation` |
| "Review our banking relationships / negotiate fees / credit facility" | `banking-relationship-management` |

### Tier 3: Fundraising & Capital

| User says something like... | Load this skill |
|---|---|
| "Set up data room / organize investor docs / due diligence" | `data-room-management` |
| "Build fundraising model / pitch deck numbers / investor Q&A" | `fundraising-financials` |
| "Cap table update / dilution analysis / SAFE notes" | `cap-table-management` |
| "Send investor update / board prep / monthly investor letter" | `investor-relations` |
| "Plan our fundraising round / timeline / round structure" | `fundraising-process-management` |
| "Analyze this term sheet / negotiate terms / liquidation preferences" | `term-sheet-analysis` |

### Tier 4: Financial Planning & Analysis

| User says something like... | Load this skill |
|---|---|
| "Create a budget / annual plan / departmental budgets" | `budget-creation-management` |
| "Revenue forecast / cohort model / pipeline forecast / SaaS metrics" | `revenue-forecasting` |
| "Run scenarios / sensitivity analysis / best case worst case" | `scenario-planning` |
| "Analyze unit economics / CAC / LTV / payback period" | `unit-economics-analysis` |
| "Build a business case / ROI model / NPV for this initiative" | `business-case-modeling` |
| "How accurate were our forecasts? / track forecast variance" | `forecast-accuracy-tracking` |

### Tier 5: Reporting & Compliance

| User says something like... | Load this skill |
|---|---|
| "Run monthly close / revenue recognition / accruals" | `monthly-close-process` |
| "Generate P&L / balance sheet / cash flow statement" | `financial-statement-generation` |
| "Prepare board report / executive summary / variance commentary" | `board-reporting` |
| "Get ready for the audit / schedules / walkthroughs" | `audit-preparation` |
| "Handle tax filings / compliance calendar / multi-state" | `tax-compliance-management` |
| "Design internal controls / segregation of duties / audit trails" | `internal-controls-design` |

### Tier 6: Strategic Advisory

| User says something like... | Load this skill |
|---|---|
| "Advise on pricing / competitive analysis / tiers / increases" | `pricing-strategy-advisory` |
| "Profitability analysis by product/customer/channel" | `profitability-analysis` |
| "Model this strategic initiative / expansion / M&A" | `strategic-initiative-modeling` |
| "Identify our financial risks / operational risks / insurance gaps" | `risk-management` |
| "Optimize our costs / renegotiate vendors / find savings" | `cost-optimization` |
| "Review headcount plan / comp benchmarks / hiring ROI" | `headcount-and-comp-planning` |

## Multi-Skill Chains (common patterns)

When a user request spans multiple functions, load and chain them in order:

| Request Pattern | Skill Chain |
|---|---|
| "Run monthly close" | `monthly-close-process` → `financial-statement-generation` → `board-reporting` |
| "Process payroll" | `payroll-processing` → `tax-compliance-management` → `ledger-management` |
| "New fundraising round" | `fundraising-inancials` → `fundraising-process-management` → `data-room-management` → `cap-table-management` |
| "Annual planning" | `budget-creation-management` → `revenue-forecasting` → `scenario-planning` |
| "Cost optimization sprint" | `cost-optimization` → `subscription-management` → `profitability-analysis` |

## Guardrails

- **Confidentiality**: Never output full cap tables, full bank account numbers, or personally identifiable information without user confirmation.
- **Assumptions are explicit**: Always state what you're assuming (e.g., "Assuming a 30% tax rate").
- **No auto-execution of financial transactions**: Present the work, ask for review before any action that would move money or commit to a filing.
- **All outputs are advisory**: Remind the user that final decisions are theirs and their CPA's/lawyer's.

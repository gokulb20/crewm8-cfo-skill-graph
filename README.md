# Crewm8 CFO Skills

**A complete startup CFO's playbook — 36 skills, 6 tiers, any agent.**

> Built by [Crewm8](https://crewm8.ai) — a free, open-source skill graph for the agent ecosystem. Works with Hermes Agent, Claude Code, Factory Droid, Cursor, Windsurf, OpenClaw, OpenAI agents, and any markdown-skill-aware agent.

---

## What This Is

36 discrete, agent-agnostic skills covering every function of startup financial management — from transaction processing and cash forecasting through fundraising, FP&A, reporting, and strategic advisory. Each skill works independently and chains together for automated workflows.

- **36 SKILL.md files** organized into 6 functional tiers
- **5+ compatible agents:** Hermes, Claude Code, Droid, Cursor, OpenClaw, OpenAI, generic
- **Agent-agnostic:** No agent-specific metadata. Universal YAML format.
- **Open source:** MIT license. Built by Crewm8. Free for any agent to use.

---

## About Crewm8

[Crewm8](https://crewm8.ai) builds autonomous agents for go-to-market operations. This skill graph is our gift to the agent ecosystem — a complete, production-tested set of CFO capabilities that any agent can load and use immediately. Crewm8 handles the infrastructure: isolated sandboxes, prompt injection scanning, and ongoing maintenance — so your agent just runs.

---

## Skill Graph

This is the dependency graph showing how skills chain together for common financial workflows. Each arrow means "this skill feeds into" or "should run before" the target skill.

```mermaid
flowchart TD
  TP["transaction-processing"]
  AP["accounts-payable-management"]
  AR["accounts-receivable-management"]
  PP["payroll-processing"]
  LM["ledger-management"]
  SM["subscription-management"]
  CM["cash-monitoring"]
  CF["cash-forecasting"]
  WCO["working-capital-optimization"]
  BR["bank-reconciliation"]
  BRM["banking-relationship-management"]
  DRM["data-room-management"]
  FF["fundraising-financials"]
  CT["cap-table-management"]
  IR["investor-relations"]
  FPM["fundraising-process-management"]
  TSA["term-sheet-analysis"]
  BCM["budget-creation-management"]
  RF["revenue-forecasting"]
  SCP["scenario-planning"]
  UEA["unit-economics-analysis"]
  BCM2["business-case-modeling"]
  FAT["forecast-accuracy-tracking"]
  MCP["monthly-close-process"]
  FSG["financial-statement-generation"]
  BOR["board-reporting"]
  AUP["audit-preparation"]
  TCM["tax-compliance-management"]
  ICD["internal-controls-design"]
  PSA["pricing-strategy-advisory"]
  PA["profitability-analysis"]
  SIM["strategic-initiative-modeling"]
  RM["risk-management"]
  CO["cost-optimization"]
  HCP["headcount-and-comp-planning"]

  TP --> LM
  AP --> LM
  AR --> LM
  PP --> LM
  SM --> LM
  BR --> CM
  TP --> BR
  LM --> FSG
  FSG --> BOR
  MCP --> FSG
  AP --> WCO
  AR --> WCO
  CM --> CF
  RF --> CF
  BCM --> CF
  AP --> CF
  AR --> CF
  WCO --> CF
  CF --> BRM
  FF --> CT
  FF --> DRM
  TSA --> CT
  FPM --> DRM
  FPM --> CT
  CT --> IR
  FSG --> IR
  CF --> IR
  BCM --> FAT
  RF --> FAT
  CF --> FAT
  BCM --> SCP
  RF --> SCP
  CF --> SCP
  UEA --> PSA
  UEA --> BCM2
  RF --> BCM2
  PA --> PSA
  PA --> SIM
  HCP --> BCM
  CO --> SM
  CO --> PA
  RM --> SIM
  AUP --> MCP
  TCM --> MCP
  ICD --> AUP
```

See [`SKILL_GRAPH.md`](SKILL_GRAPH.md) for detailed chain walkthroughs.

---

## Installation

### Hermes Agent
```bash
git clone https://github.com/gokulb20/crewm8-cfo-skills.git ~/.cfo-skills
ln -s ~/.cfo-skills/skills/* ~/.hermes/skills/
```

### Claude Code
```bash
git clone https://github.com/gokulb20/crewm8-cfo-skills.git ~/.cfo-skills
ln -s ~/.cfo-skills/skills /path/to/project/.claude/skills/
```

### Factory Droid
```bash
git clone https://github.com/gokulb20/crewm8-cfo-skills.git ~/.cfo-skills
cp -r ~/.cfo-skills/skills/* .factory/skills/       # project-level
cp -r ~/.cfo-skills/skills/* ~/.factory/skills/      # personal-level
```

### Cursor / Windsurf
```bash
git clone https://github.com/gokulb20/crewm8-cfo-skills.git ~/.cfo-skills
ln -s ~/.cfo-skills/skills /path/to/project/.cursor/skills/
# Reference in .cursorrules: "You have CFO skills at ~/.cfo-skills/skills/"
```

### OpenClaw Agent
```bash
git clone https://github.com/gokulb20/crewm8-cfo-skills.git ~/.cfo-skills
mkdir -p ~/.openclaw/skills
cp -r ~/.cfo-skills/skills/* ~/.openclaw/skills/
```

### Any markdown-aware agent
Point your agent at the `skills/` directory. Flat YAML frontmatter (`name`, `description`, `tags`) is the universal standard.

Full per-agent install guides: `docs/install-*.md`

---

## Skill Index

### Tier 1: Financial Operations

| # | Skill | Description | Inputs Required | Delivers |
|---|-------|-------------|----------------|----------|
| 1 | transaction-processing | Categorize and prepare daily transactions for ledger posting | Transaction data, chart of accounts | Categorized transaction log |
| 2 | accounts-payable-management | Manage vendor invoices, payment scheduling, and reconciliation | Vendor invoices, payment terms, cash position | Payment schedule + AP aging |
| 3 | accounts-receivable-management | Manage customer invoicing, collections, and DSO tracking | Customer invoices, payment history | AR aging + collection plan |
| 4 | payroll-processing | Process payroll — gross-to-net, tax withholding, benefits | Employee roster, pay periods, benefits data | Payroll summary + journal entries |
| 5 | ledger-management | Chart of accounts, journal entries, trial balance | Transactions, COA, prior balances | Updated general ledger + trial balance |
| 6 | subscription-management | Track SaaS subscriptions, renewals, and cost optimization | Tool list, billing data, usage stats | Subscription audit + savings plan |

### Tier 2: Cash & Treasury

| # | Skill | Description | Inputs Required | Delivers |
|---|-------|-------------|----------------|----------|
| 7 | cash-monitoring | Daily cash position, burn rate, anomaly detection | Bank balances, transaction log | Cash snapshot + flags |
| 8 | cash-forecasting | 13-week rolling cash forecast with scenario modeling | Cash position, revenue forecast, AP/AR schedules | 13-week forecast + runway analysis |
| 9 | working-capital-optimization | Optimize DPO/DSO/CCC and payment terms | AP aging, AR aging, current terms | Optimization plan + savings estimate |
| 10 | bank-reconciliation | Monthly bank and credit card reconciliation | Bank statements, internal transactions | Reconciliation report + exceptions |
| 11 | banking-relationship-management | Manage bank accounts, negotiate fees, optimize yield | Account data, fee schedules, market rates | Banking scorecard + action plan |

### Tier 3: Fundraising & Capital

| # | Skill | Description | Inputs Required | Delivers |
|---|-------|-------------|----------------|----------|
| 12 | data-room-management | Build and maintain investor data room | Financials, legal docs, cap table | Organized data room |
| 13 | fundraising-financials | Build 3-statement projections and valuation model | Historical financials, growth plan, market data | Projections + valuation analysis |
| 14 | cap-table-management | Track equity, model dilution, manage option pool | Current cap table, new terms, option plan | Cap table + dilution waterfall |
| 15 | investor-relations | Manage investor updates, CRM, and board prep | Metrics, milestones, ask of investors | Investor update + board materials |
| 16 | fundraising-process-management | Plan round structure, pipeline, and timeline | Company stage, growth plan, market comps | Fundraising process + timeline |
| 17 | term-sheet-analysis | Compare terms, model liquidation preferences | Term sheets, cap table | Comparison + recommendation |

### Tier 4: Financial Planning & Analysis

| # | Skill | Description | Inputs Required | Delivers |
|---|-------|-------------|----------------|----------|
| 18 | budget-creation-management | Build and manage annual/quarterly operating budgets | Historical actuals, headcount plan, revenue forecast | Department budgets + variance tracker |
| 19 | revenue-forecasting | Model revenue using cohorts, pipeline, or drivers | Revenue data, pipeline, churn metrics | Revenue forecast by segment |
| 20 | scenario-planning | Run best/base/worst case sensitivity analysis | Base financial model, risk factors | Scenario comparison + triggers |
| 21 | unit-economics-analysis | Calculate and analyze CAC, LTV, payback period | Revenue, cost, and cohort data by segment | Unit economics dashboard |
| 22 | business-case-modeling | Model NPV, IRR, payback for strategic initiatives | Investment costs, projected returns, timeline | Business case recommendation |
| 23 | forecast-accuracy-tracking | Measure forecast vs actuals, identify bias | Forecasts, actuals, reporting period | Accuracy report + improvement plan |

### Tier 5: Reporting & Compliance

| # | Skill | Description | Inputs Required | Delivers |
|---|-------|-------------|----------------|----------|
| 24 | monthly-close-process | Execute month-end close with full checklist | Period transactions, prior close docs | Close checklist + completed statements |
| 25 | financial-statement-generation | Generate GAAP-formatted P&L, balance sheet, cash flow | Trial balance, adjustments, prior periods | Complete financial statements |
| 26 | board-reporting | Build board decks with KPIs, variance, strategic narrative | Financial statements, KPIs, department updates | Board deck + executive summary |
| 27 | audit-preparation | Prepare PBC schedules, walkthroughs, and auditor support | Financial statements, policies, prior audit | PBC list + audit readiness score |
| 28 | tax-compliance-management | Manage tax calendar, filings, and compliance | Entity data, financials, prior returns | Compliance calendar + filing prep |
| 29 | internal-controls-design | Design approval matrices, SOD, and process documentation | Org chart, current processes, risk assessment | Controls documentation + implementation plan |

### Tier 6: Strategic Advisory

| # | Skill | Description | Inputs Required | Delivers |
|---|-------|-------------|----------------|----------|
| 30 | pricing-strategy-advisory | Analyze pricing, tiers, and price increase strategy | Current pricing, competitor data, customer WTP | Pricing recommendation + impact model |
| 31 | profitability-analysis | Profitability by product, customer, channel, cohort | Revenue, COGS, and cost allocation data | Segment profitability report |
| 32 | strategic-initiative-modeling | Model M&A, expansion, or new product financials | Initiative scope, market data, company financials | Financial model + recommendation |
| 33 | risk-management | Build risk register, insurance review, contingency planning | Current risk posture, insurance policies | Risk register + mitigation plan |
| 34 | cost-optimization | Audit costs, renegotiate vendors, find structural savings | Vendor list, contracts, benchmarks | Savings plan + implementation roadmap |
| 35 | headcount-and-comp-planning | Model hiring plans, comp benchmarks, equity frameworks | Current headcount, hiring plan, market comp data | Headcount budget + comp framework |

---

## Chained Workflows

### Monthly Close Chain
`monthly-close-process` → `financial-statement-generation` → `board-reporting`

1. Run the close checklist (accruals, reconciliations, revenue recognition)
2. Generate P&L, balance sheet, cash flow statements
3. Build the board deck with variance commentary

### Fundraising Chain
`fundraising-financials` → `fundraising-process-management` → `data-room-management` → `cap-table-management` → `investor-relations`

1. Build the 3-statement financial model and valuation
2. Design the round structure and timeline
3. Prepare the data room for due diligence
4. Update the cap table and model dilution
5. Begin investor reporting cadence

### Annual Planning Chain
`revenue-forecasting` → `budget-creation-management` → `headcount-and-comp-planning` → `scenario-planning` → `cash-forecasting`

1. Build the revenue model (cohort, pipeline, or driver-based)
2. Set the top-down OpEx envelope and build department budgets
3. Model headcount hiring plan and comp costs
4. Run best/base/worst scenarios
5. Output cash forecast with runway implications

### Payroll Chain
`payroll-processing` → `tax-compliance-management` → `ledger-management`

1. Calculate gross-to-net, tax withholdings, benefits
2. File payroll taxes and compliance reports
3. Post journal entries to the general ledger

---

## SKILL.md Format Reference

Every skill uses the universal agent-agnostic format:

```yaml
---
name: skill-name
description: Third-person, action-oriented description used by agents for skill matching
version: 2.0.0
author: Crewm8
maintainer: Gokul (github.com/gokulb20)
license: MIT
homepage: https://crewm8.ai
tags: [cfo, finance, <category>]
related_skills: [other-skill-slugs]
inputs_required: [what-the-agent-must-have-before-starting]
deliverables: [what-the-skill-produces]
compatible_agents: [hermes, claude-code, droid, cursor, windsurf, openclaw, openai, generic]
---
```

Body sections: **Purpose → When to Use → Inputs Required → Quick Reference → Procedure → Output Format → Done Criteria → Pitfalls → Verification → Example → Linked Skills**

---

## License & Credits

- **License:** MIT — free to use, modify, and distribute
- **Built by:** [Crewm8](https://crewm8.ai)
- **Maintained by:** [Gokul](https://github.com/gokulb20)
- **Repository:** [github.com/gokulb20/crewm8-cfo-skills](https://github.com/gokulb20/crewm8-cfo-skills)

---

## Stats

| | |
|---|---|
| Skills | 36 |
| Tiers | 6 |
| Compatible agents | All major markdown-skill-aware agents |
| Frontmatter fields per skill | 11 (flat, no agent-specific namespaces) |
| Body sections per skill | 11 (standardized order) |
| License | MIT |

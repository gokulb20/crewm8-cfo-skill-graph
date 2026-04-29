# CFO Skills for CrewM8 & Hermes Agents

A complete set of **35 modular skills** that turn any [CrewM8](https://crewm8.ai) or [Hermes](https://hermes-agent.nousresearch.com) agent into a startup CFO — covering financial operations, cash & treasury, fundraising & capital, FP&A, reporting & compliance, and strategic advisory.

CrewM8 is a managed AI platform that sets up, maintains, and secures your own AI employee running on isolated infrastructure. Hermes — one of the two agent runtimes CrewM8 supports — is built for business and operators, with skills auto-generation, persistent memory, and deep task execution. These skills plug directly into that ecosystem.

## Quick Start

### With CrewM8

Your CrewM8 Hermes agent automatically discovers skills. Place this pack in your agent's skills directory:

```bash
# Clone into your CrewM8 agent's skills path
git clone https://github.com/gokulb20/crewmate-cfo-skill-graph.git ~/crewmate-cfo-skills
```

### Standalone Hermes Agent

```bash
# Install directly
hermes skills install path ~/crewmate-cfo-skills

# Or symlink
ln -s $(pwd) ~/.hermes/skills/cfo

# Verify
hermes skills list | grep cfo
```

## Usage

Once loaded, invoke any skill by describing the task. The `cfo-orchestrator` meta-skill routes to the right sub-skills:

```
> "Process 15 vendor invoices and update the general ledger."
> "Build me a 13-week cash flow forecast."
> "Model dilution for our Series A with a new option pool."
> "Run monthly close and produce P&L, balance sheet, and cash flow statements."
> "Analyze unit economics across our three customer segments."
```

## Skill Index (35 Skills)

### Tier 1: Financial Operations (6 skills)

| Skill | Description |
|-------|-------------|
| `transaction-processing` | Process daily transactions — invoices, expenses, receipts with categorization |
| `accounts-payable-management` | Vendor invoices, payment scheduling, approval routing, vendor reconciliation |
| `accounts-receivable-management` | Customer invoicing, payment collection, DSO tracking, collections escalation |
| `payroll-processing` | Gross-to-net calculations, tax withholding, benefits, contractor payments |
| `ledger-management` | Chart of accounts, journal entries, trial balance, account reconciliations |
| `subscription-management` | SaaS subscription tracking, renewals, usage analysis, cost optimization |

### Tier 2: Cash & Treasury (5 skills)

| Skill | Description |
|-------|-------------|
| `cash-monitoring` | Daily cash position, anomaly detection, burn rate, cash snapshot |
| `cash-forecasting` | 13-week rolling cash forecast, scenario modeling, accuracy tracking |
| `working-capital-optimization` | DPO/DSO optimization, cash conversion cycle, payment terms negotiation |
| `bank-reconciliation` | Monthly bank and credit card reconciliation, exception resolution |
| `banking-relationship-management` | Account optimization, fee negotiation, credit facilities, yield optimization |

### Tier 3: Fundraising & Capital (6 skills)

| Skill | Description |
|-------|-------------|
| `data-room-management` | Build and maintain investor data room, organize diligence docs |
| `fundraising-financials` | 3-statement projections, SaaS metrics, use of funds, valuation analysis |
| `cap-table-management` | Track equity holders, SAFEs/notes, model dilution, option pool management |
| `investor-relations` | Monthly/quarterly updates, board meeting prep, investor CRM |
| `fundraising-process-management` | Pipeline tracking, outreach sequencing, timeline management |
| `term-sheet-analysis` | Compare term sheets, model liquidation preferences, negotiation support |

### Tier 4: Financial Planning & Analysis (6 skills)

| Skill | Description |
|-------|-------------|
| `budget-creation-management` | Annual/quarterly/rolling budgets, departmental granularity, variance tracking |
| `revenue-forecasting` | Cohort-based, pipeline-driven, and SaaS metric-driven revenue models |
| `scenario-planning` | Best/base/worst case, sensitivity analysis, contingency triggers |
| `unit-economics-analysis` | CAC, LTV, payback period, contribution margin by segment |
| `business-case-modeling` | NPV, IRR, payback, break-even for new initiatives |
| `forecast-accuracy-tracking` | Measure forecast vs actuals, identify bias, improve processes |

### Tier 5: Reporting & Compliance (6 skills)

| Skill | Description |
|-------|-------------|
| `monthly-close-process` | Revenue recognition, accruals, reconciliations, close checklist |
| `financial-statement-generation` | P&L, balance sheet, cash flow statements with proper formatting |
| `board-reporting` | Board decks, executive summaries, variance analysis, strategic commentary |
| `audit-preparation` | PBC lists, schedules, walkthroughs, auditor management |
| `tax-compliance-management` | Tax calendar, federal/state filings, sales tax, R&D credits |
| `internal-controls-design` | Segregation of duties, approval matrices, process documentation |

### Tier 6: Strategic Advisory (6 skills)

| Skill | Description |
|-------|-------------|
| `pricing-strategy-advisory` | Competitive analysis, tier design, price increases, discount frameworks |
| `profitability-analysis` | Profitability by product, customer, channel, geography, cohort |
| `strategic-initiative-modeling` | Market expansion, partnerships, M&A, new product lines |
| `risk-management` | Risk register, insurance review, concentration risk, business continuity |
| `cost-optimization` | Vendor renegotiation, tool consolidation, automation, structural savings |
| `headcount-and-comp-planning` | Hiring prioritization, salary benchmarking, equity frameworks, burn impact |

## Architecture

Skills are designed as standalone units that link together through `related_skills` in the YAML frontmatter. The `cfo-orchestrator` meta-skill acts as the entrypoint — matching user intent to the appropriate sub-skills.

```
cfo-skills/
├── cfo-orchestrator/          # Meta-skill: routes user intent to sub-skills
├── financial-operations/      # Tier 1: 6 skills
├── cash-treasury/             # Tier 2: 5 skills
├── fundraising-capital/       # Tier 3: 6 skills
├── financial-planning-analysis/  # Tier 4: 6 skills
├── reporting-compliance/      # Tier 5: 6 skills
└── strategic-advisory/        # Tier 6: 6 skills
```

Each skill follows the [Hermes `SKILL.md` format](https://hermes-agent.nousresearch.com/docs/developer-guide/creating-skills):
- YAML frontmatter with `name`, `description`, `tags`, and `related_skills`
- "When to use" trigger phrases
- Required inputs
- Step-by-step workflow
- Expected outputs
- CFO-grade heuristics and edge cases

## Why CrewM8?

[CrewM8](https://crewm8.ai) is the managed AI platform that handles the hard parts of running an agent — isolated infrastructure, sandboxed execution, prompt injection scanning, and ongoing maintenance. These CFO skills are designed to run on a CrewM8-hosted Hermes agent, giving you a financial operator that runs autonomously on your own server while CrewM8 keeps it secure and maintained.

## License

MIT — see [LICENSE](LICENSE) for details.

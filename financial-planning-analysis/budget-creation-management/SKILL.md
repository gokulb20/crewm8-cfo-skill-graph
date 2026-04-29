---
name: budget-creation-management
description: Create and manage budgets — annual, quarterly, and rolling forecasts. Department-level granularity, variance tracking, and budget-vs-actual analysis.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, FP&A, Budgeting, Annual Plan, Departmental Budget, OpEx, Financial Planning]
    related_skills:
      - revenue-forecasting
      - headcount-and-comp-planning
      - subscription-management
      - cash-forecasting
      - scenario-planning
      - forecast-accuracy-tracking
---

# Budget Creation & Management

Build and maintain the company's operating budget — annual plans, quarterly refreshes, and rolling forecasts. Budget by department, track variances, and manage budget vs actuals. Goal: every dollar has an owner, a purpose, and a plan.

## When to use

- "Create our annual budget"
- "Build a departmental budget"
- "What's our OpEx run-rate?"
- "Review budget vs actuals"
- "Re-forecast based on new information"
- "Allocate budget to departments"

## Inputs

1. **Historical actuals** — P&L by department (monthly, last 12–24 months from `ledger-management`).
2. **Headcount plan** — current and projected from `headcount-and-comp-planning`.
3. **Revenue forecast** — from `revenue-forecasting` (drives variable costs).
4. **Strategic priorities** — what the company is trying to achieve (drives spend allocation).
5. **Runway target** — months of cash to target (drives total spend envelope).

## Budget Structure

### Zero-Based Budgeting Approach

Don't just add 20% to last year. Build from scratch:

```
For each department:
  1. What are we trying to achieve? (OKRs, KPIs)
  2. What resources do we need to achieve it?
  3. What's the minimum viable budget? (must-do)
  4. What would an extra 50% get us? (growth lever)
  5. What would we cut if cash got tight? (triage list)
```

### Department Budget Template

| Line Item | Jan | Feb | Mar | Q1 Total | Q2 | ... | FY Total |
|---|---|---|---|---|---|---|---|
| **Headcount** | | | | | | | |
| Salaries + Benefits | | | | | | | |
| Contractors | | | | | | | |
| Recruiting | | | | | | | |
| Travel & Entertainment | | | | | | | |
| **Non-Headcount** | | | | | | | |
| Software & Subscriptions | | | | | | | |
| Marketing Spend | | | | | | | |
| Events & Conferences | | | | | | | |
| Professional Services | | | | | | | |
| Office & Facilities | | | | | | | |
| Equipment | | | | | | | |
| Training & Development | | | | | | | |
| Other | | | | | | | |
| **Total Department Spend** | | | | | | | |

### Department Benchmarks (% of Total OpEx)

Typical SaaS startup allocation:

| Department | Early (pre-PMF) | Growth (post-Series A) | Scale (Series B+) |
|---|---|---|---|
| R&D / Engineering | 40-60% | 35-45% | 30-40% |
| Sales & Marketing | 15-25% | 30-40% | 35-45% |
| G&A | 15-25% | 10-20% | 10-15% |

## Workflow

### 1. Set the Top-Down Envelope

```
Revenue:                       $X (from revenue-forecasting)
Gross Margin:                  $Y (revenue × margin %)
Target Burn (monthly):         $Z (based on runway target)
Available OpEx:                $Y - $Z
```

The total OpEx must fit within the available envelope. If it doesn't, either: grow revenue faster, improve margins, cut burn, or raise more money.

### 2. Build Department Budgets

For each department, work with the department head:
1. Review last quarter's actuals.
2. Map headcount to hiring plan.
3. Project non-headcount spend (use run-rate for recurring, specific for one-time).
4. Flag any step-function changes (new office, major conference, tool migration).

### 3. Consolidate & Stress Test

- Does the total budget produce the right runway?
- Are department allocations in line with benchmarks?
- Is headcount growth sustainable? (Can recruiting actually hire this fast?)
- Are there any "cliffs" (large one-time expenses in a single month)?

### 4. Budget Approval & Lock

Present the consolidated budget to the CEO/board. Once approved, lock it as the plan of record.

### 5. Ongoing Management

**Monthly:**
- Budget vs actual by department.
- Flag variances > 10% or > $5,000.
- Each department head explains material variances.

**Quarterly:**
- Re-forecast based on actuals and new information.
- Adjust the remaining months, don't re-litigate the past.

## Outputs

- Annual budget (monthly × department)
- Budget vs actual tracker
- Variance commentary by department
- Runway projection based on budget

## Heuristics

- **Build for the most likely case, have a contingency for the worst case**: 80% confidence budget + a 10-20% contingency line.
- **Hiring is almost always slower than planned**: a hiring plan that says "hire 3 engineers per month" will probably do 1.5. Model this.
- **Non-headcount expenses are stickier than you think**: cutting SaaS tools or travel budgets takes 2-3 months to show up. Plan accordingly.
- **Marketing spend is the most flexible lever**: it's easy to turn on/off. Model it as a variable, not fixed, line item.
- **Budget owners must buy in**: if the VP of Sales didn't help build the sales budget, they won't feel accountable to it.

## Edge cases

- **Hypergrowth**: if growing > 10% MoM, monthly budgets can't keep up. Use rolling 3-month forecasts.
- **New departments**: when adding a function (e.g., first sales hire), don't just add salary — add tools, travel, events, onboarding costs.
- **Office moves / expansions**: often the largest single line item. Model as a project budget separate from the recurring OpEx.
- **Currency exposure**: if paying employees/vendors in multiple currencies, build in an FX buffer (3-5%).

## Linked skills

- Revenue projections → `revenue-forecasting`
- Headcount & comp assumptions → `headcount-and-comp-planning`
- SaaS tool costs → `subscription-management`
- Cash impact → `cash-forecasting`
- Scenario modeling → `scenario-planning`
- Track budget accuracy → `forecast-accuracy-tracking`

---
name: payroll-processing
description: Run payroll end-to-end — gross-to-net calculations, tax withholding, benefits deductions, contractor payments, and compliance filings.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Financial Operations, Payroll, Compensation, Tax Withholding, Benefits, Contractors]
    related_skills:
      - ledger-management
      - tax-compliance-management
      - cash-forecasting
      - headcount-and-comp-planning
      - transaction-processing
---

# Payroll Processing

Calculate, review, and process payroll for all employees and contractors. Handle gross-to-net calculations, tax withholding, benefits deductions, reimbursements, and compliance filings. Goal: everyone gets paid correctly and on time, with zero compliance surprises.

## When to use

- "Run payroll for this period"
- "Review payroll before processing"
- "Calculate net pay for these employees"
- "Process contractor payments"
- "File payroll taxes"
- "Update benefit deductions"

## Inputs

1. **Employee roster** — name, salary/hourly rate, pay frequency, tax withholding elections (W-4), benefit elections, state of employment.
2. **Pay period data** — hours worked (hourly), PTO taken, commissions/bonuses earned, expense reimbursements.
3. **Prior payroll register** — last period's numbers for sanity check.
4. **Tax rate tables** — federal, state, local for each employee location.
5. **Benefits elections** — health, dental, vision, 401(k) deferrals, HSA/FSA.

## Workflow

### 1. Gross Pay Calculation

- **Salaried**: annual salary / pay periods. Prorate for mid-period hires/terminations.
- **Hourly**: hours worked × rate. Overtime at 1.5× for > 40 hours.
- **Commissions**: apply the commission plan. Validate against deals closed.
- **Bonuses**: apply the bonus formula. Confirm eligibility and approval.
- **Contractors**: flat amount per invoice, NO tax withholding.

### 2. Tax Withholding

- **Federal income tax**: IRS Pub 15-T tables based on W-4 elections, pay frequency, taxable income.
- **Social Security**: 6.2% up to the annual wage base.
- **Medicare**: 1.45% + 0.9% additional above $200k.
- **State income tax**: per-state tables.
- **Local taxes**: where applicable (NYC, SF, etc.).

### 3. Benefits Deductions

- Pre-tax: 401(k), medical/dental/vision premiums, HSA, FSA, commuter.
- Post-tax: life insurance, disability, Roth 401(k).
- Employer contributions listed separately.

### 4. Net Pay = Gross − Taxes − Deductions + Reimbursements

### 5. Payroll Register Review

Generate a payroll register:

| Employee | Gross | Federal WH | FICA | State WH | Benefits (Pre) | Benefits (Post) | Net Pay | Employer Taxes & Benefits |
|---|---|---|---|---|---|---|---|---|
| ... | ... | ... | ... | ... | ... | ... | ... | ... |

- Flag any net-pay anomalies: change > 20% from prior period, zero net pay (garnishment/error), negative net pay.
- Verify total employer-side taxes and benefits: FICA match (~7.65%), FUTA, SUTA, 401(k) match, health insurance contribution.

### 6. Payment & Filing

- Present the payroll register for **human approval**.
- After approval, prepare the journal entry: debit salaries/benefits/taxes expense, credit cash/bank, credit tax liabilities.
- **Filing calendar** hand-off to `tax-compliance-management` for: 941 (quarterly), 940 (annual), state quarterly filings, W-2/W-3 (annual), 1099-NEC (annual).

## Outputs

**Payroll Summary:**
- Total gross payroll
- Total net pay to employees
- Total employer taxes
- Period-over-period change (headcount and dollars)
- Runway impact

## Heuristics

- **Total payroll cost ≈ 1.25–1.4× gross pay** when you include employer taxes, benefits, and workers comp.
- **Payroll as % of revenue**: < 30% for SaaS post-PMF, < 50% pre-PMF or seed stage.
- **1099 vs W-2 risk**: misclassifying employees as contractors carries heavy penalties. If they work full-time, on your schedule, with your equipment → they're likely an employee.
- **Bonus tax withholding**: flat 22% federal supplemental rate for bonuses under $1M.

## Edge cases

- **Multi-state employees**: withholding by state based on physical work location, not company HQ. Remote employees trigger nexus in their state.
- **Equity compensation**: ISO/NSO exercise — ordinary income on bargain element at exercise. RSU vesting — ordinary income at vest. Always flag for `tax-compliance-management`.
- **Garnishments**: child support, tax levies, creditor garnishments. Follow the order of priority.
- **Termination payments**: final paycheck timing varies by state (CA = immediately, NY = next payday). Accrued PTO payout rules vary.

## Linked skills

- Post payroll journal entry → `ledger-management`
- File taxes → `tax-compliance-management`
- Plan cash around payroll dates → `cash-forecasting`
- Review comp strategy → `headcount-and-comp-planning`
- Categorize payroll transactions → `transaction-processing`

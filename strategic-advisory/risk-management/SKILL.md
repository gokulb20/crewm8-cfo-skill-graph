---
name: risk-management
description: Identify, assess, and manage financial and operational risks — concentration risk, compliance risk, market risk, operational risk, and insurance coverage recommendations.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Strategy, Risk Management, Operational Risk, Insurance, Concentration Risk, Business Continuity]
    related_skills:
      - scenario-planning
      - internal-controls-design
      - cash-monitoring
      - banking-relationship-management
      - tax-compliance-management
      - audit-preparation
---

# Risk Management

Identify, assess, and manage the full spectrum of startup risks — financial, operational, market, and strategic. Maintain a risk register, prioritize by likelihood and impact, and ensure mitigations are in place. Goal: the company isn't blindsided by preventable risks.

## When to use

- "What are our biggest risks?"
- "Build / review our risk register"
- "Are we adequately insured?"
- "What's our customer concentration risk?"
- "Risk assessment for the board"
- "Business continuity planning"
- "Vendor / supply chain risk"

## Risk Categories

### 1. Financial Risks

| Risk | Likelihood | Impact | Mitigation | Status |
|---|---|---|---|---|
| **Customer concentration** (>20% revenue from one customer) | High in early stage | Very High | Diversify pipeline, negotiate multi-year contracts | In progress |
| **Revenue concentration** (one product/channel/geo) | Medium | High | Diversify over time, don't over-invest in one vector | Monitor |
| **Cash shortfall** (< 6 months runway) | Low | Existential | Maintain > 12 months runway, weekly cash monitoring (`cash-monitoring`) | Controlled |
| **Currency / FX risk** (significant non-USD exposure) | Medium | Medium | Natural hedging (match revenue and costs by currency), FX forwards for large exposures | Monitor |
| **Bad debt** (large AR write-offs) | Low | Medium | AR aging monitoring, payment terms for risky customers | Controlled |
| **Fraud** (internal or external) | Low | Very High | Segregation of duties (`internal-controls-design`), dual approvals, fraud awareness training | Controlled |

### 2. Operational Risks

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| **Key person dependency** (CEO, CTO, key engineer) | Medium | Very High | Document processes, cross-train, key person insurance |
| **Data breach / security incident** | Medium | High | SOC 2, penetration testing, incident response plan, cyber insurance |
| **System outage / downtime** | Medium | Medium | SLA commitments, redundancy, incident response, status page |
| **Vendor lock-in** (AWS, Salesforce, etc.) | High (by design) | Medium | Multi-cloud where practical, data portability, migration plan on file |
| **IP / legal risk** (unclear IP ownership, patent troll) | Low | High | IP assignment from all founders/employees/contractors, patent review |
| **Regulatory change** (new law affects business model) | Low | High | Regulatory monitoring, trade association membership, legal counsel retained |
| **Bank failure / loss of access to funds** | Low | Very High | Two-bank rule, sweep accounts, FDIC coverage verification (`banking-relationship-management`) |

### 3. Market & Strategic Risks

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| **Competitor launch** (well-funded competitor in your space) | Medium | High | Competitive moat (network effects, switching costs), speed of execution |
| **Market contraction** (TAM shrinking or budget cuts) | Low-Medium | High | Multi-segment strategy, recession-resistant value prop |
| **Technology disruption** (new tech makes you obsolete) | Low | Very High | R&D investment, startup agility advantage, watch the edges |
| **Talent market** (can't hire critical roles) | Medium | High | Employer brand, remote-first, competitive comp (`headcount-and-comp-planning`) |
| **Fundraising market freeze** | Medium (cyclical) | High | Extend runway to 24+ months, path to profitability, relationship-building pre-need (`fundraising-process-management`) |
| **Founder conflict** | Low | Existential | Clear equity and role agreements, founder vesting, regular check-ins |

## Risk Register Format

Maintain as a living document:

| ID | Risk | Category | Likelihood (1-5) | Impact (1-5) | Risk Score (L×I) | Owner | Mitigation | Last Reviewed | Status |
|---|---|---|---|---|---|---|---|---|---|
| FIN-01 | Customer concentration | Financial | 4 | 5 | 20 | VP Sales / CFO | Pipeline diversification tracking | Apr 2026 | 🟡 |
| OPS-04 | Key person (CTO) | Operational | 3 | 5 | 15 | CEO | Document processes, identify internal successor candidate | Mar 2026 | 🟡 |
| FIN-06 | Cash shortfall | Financial | 1 | 5 | 5 | CFO | Weekly cash monitoring, 13-week forecast, 20+ mo runway | Apr 2026 | 🟢 |

## Insurance Coverage Review

At minimum, every startup should evaluate:

| Insurance Type | When to Get It | Typical Coverage | Approx. Annual Cost |
|---|---|---|---|
| **General Liability** | Day 1 | Bodily injury, property damage, personal injury | $500-1,500 |
| **Directors & Officers (D&O)** | First outside funding | Protects directors/officers from lawsuits, covers defense costs | $2,000-5,000 for $1M coverage |
| **Employment Practices Liability (EPLI)** | First employee | Wrongful termination, discrimination, harassment claims | Often bundled with D&O |
| **Cyber / Data Breach** | Collecting any customer data | Breach response, notification costs, forensic investigation, fines | $1,500-4,000 for $1M coverage |
| **Key Person** | Seed+ | Pays the company if a key person dies or becomes disabled. Funds transition/search. | $2,000-8,000 depending on coverage amount |
| **Workers Comp** | First employee (legally required in most states) | Employee injury/illness on the job | Varies by state and payroll |
| **Errors & Omissions (E&O) / Tech E&O** | Enterprise customers demand it | Professional negligence, failure to perform, product defects | $3,000-8,000 for $1-2M coverage |
| **Commercial Property** | Physical office/equipment | Damage to office, equipment, inventory | $500-2,000 |

## Workflow

### 1. Initial Risk Assessment

For each risk category, identify risks with the leadership team. Don't do this alone — finance sees financial risks, but engineering sees tech risks, sales sees market risks, etc.

### 2. Score Each Risk

```
Likelihood (1-5):
  1 = Very unlikely ( < 5% in next 12 months)
  2 = Unlikely (5-15%)
  3 = Possible (15-35%)
  4 = Likely (35-65%)
  5 = Very likely ( > 65%)

Impact (1-5):
  1 = Negligible ( < $10k or < 1 week impact)
  2 = Minor ($10k-$50k or 1-4 weeks)
  3 = Moderate ($50k-$250k or 1-3 months)
  4 = Severe ($250k-$1M or 3-6 months)
  5 = Existential ( > $1M or company survival at risk)

Risk Score = Likelihood × Impact
  ≥ 15 = Critical — must mitigate now
  10-14 = High — mitigate this quarter
  5-9 = Medium — monitor and plan
  < 5 = Low — accept
```

### 3. Assign Owners & Mitigations

Every risk rated High or above needs:
- A named owner.
- A concrete mitigation plan.
- A review date.

### 4. Quarterly Review

Review the register with the leadership team. Risks change as the company evolves.

## Outputs

- Comprehensive risk register (scored, owned, tracked)
- Top 10 risks with mitigation status
- Insurance coverage gap analysis
- Business continuity essentials (what's the plan if the office burns down / bank account is frozen / AWS goes down?)

## Heuristics

- **Customer concentration is the #1 startup risk**: if one customer is > 20% of revenue, it's a material risk. Disclose to investors, work to diversify.
- **D&O insurance is worth it from the first outside dollar**: founders can be personally sued. D&O protects them.
- **Key person risk is underappreciated**: in a 10-person startup, losing the CTO can kill the company. Insurance + documentation + succession thinking.
- **Don't over-insure**: startups overpay for insurance. Shop annually. Most brokers will cut renewals by 10-20% if you ask.

## Edge cases

- **Hardware / physical product startups**: additional risks — supply chain, manufacturing quality, inventory obsolescence, product liability.
- **Regulated industries** (fintech, healthtech, edtech): regulatory risk is elevated. Invest in compliance early.
- **International operations**: country risk, sanctions compliance, FCPA/anti-bribery, currency repatriation restrictions.

## Linked skills

- Financial scenario modeling → `scenario-planning`
- Operational controls → `internal-controls-design`
- Cash position monitoring → `cash-monitoring`
- Banking risk → `banking-relationship-management`
- Tax compliance risks → `tax-compliance-management`
- Audit & assurance → `audit-preparation`

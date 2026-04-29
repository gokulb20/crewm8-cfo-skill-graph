---
name: cost-optimization
description: Identify and execute cost optimization opportunities — vendor renegotiation, tool consolidation, process automation, efficiency improvements, and structural cost reduction.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Strategy, Cost Optimization, Vendor Negotiation, Efficiency, Cost Reduction, Automation]
    related_skills:
      - subscription-management
      - accounts-payable-management
      - budget-creation-management
      - profitability-analysis
      - business-case-modeling
      - working-capital-optimization
---

# Cost Optimization

Run systematic cost optimization — not knee-jerk cutting, but disciplined, ongoing improvement of the company's cost structure. Renegotiate vendors, consolidate tools, automate processes, and find structural efficiencies. Goal: every dollar of spend is intentional and efficient.

## When to use

- "Optimize our costs"
- "Find savings in our OpEx"
- "Renegotiate vendor contracts"
- "Are we overspending anywhere?"
- "Cost reduction sprint"
- "Run a zero-based budget review"
- "Find 10% to cut without hurting growth"

## Cost Optimization Playbook

### Phase 1: Diagnostic (Understand the Baseline)

Start with clean data from `subscription-management`, `accounts-payable-management`, and `budget-creation-management`.

Break down every cost into:

| Cost Type | % of Total Spend | Optimization Difficulty | Typical Savings Potential |
|---|---|---|---|
| Headcount (salaries + benefits) | 65-85% | Hard (people decisions) | 10-30% in crisis, 0-5% ongoing |
| SaaS / Software | 5-15% | Easy-Medium | 15-30% |
| Cloud Infrastructure | 3-10% | Medium | 20-40% |
| Professional Services | 2-8% | Easy | 20-50% |
| Marketing / Ads | 2-10% | Easy (turn off) | 20-50% with smarter spend |
| Office / Rent | 2-8% | Medium | 20-40% |
| Travel & Entertainment | 1-3% | Easy (cut) | 50-80% |
| Other | 2-5% | Varies | 10-30% |

### Phase 2: Quick Wins (1-4 weeks)

These can be done immediately with minimal business disruption:

| Action | Estimated Savings | Time to Implement | Risk |
|---|---|---|---|
| Cancel unused SaaS subscriptions (< 1 active user) | $500-5,000/mo | 1-2 weeks | Low (verify no dependencies) |
| Downgrade over-provisioned SaaS plans (seats, tiers) | $200-2,000/mo | 1-2 weeks | Low |
| Switch SaaS subs to annual billing (save 15-20%) | $1,000-10,000/yr | 2-4 weeks | Low (cash flow timing) |
| Renegotiate top 5 vendors (ask for 10-20% off) | 10-20% of vendor spend | 2-4 weeks | Low-Medium |
| Cut unused or low-ROI marketing channels | $1,000-10,000/mo | 1-2 weeks | Low-Medium (verify attribution) |
| Audit and right-size cloud resources (idle instances, old snapshots) | 20-40% of cloud spend | 2-4 weeks | Medium (engineering time) |
| Cut travel budget, move to virtual events | 50-80% of travel spend | Immediate | Low |
| Audit contractor roster (still needed? full-time cheaper?) | 10-30% of contractor spend | 2-4 weeks | Medium |

### Phase 3: Structural Improvements (1-3 months)

Deeper changes that improve efficiency long-term:

| Action | What It Means | Savings | Effort |
|---|---|---|---|
| Tool consolidation | 2-3 tools that do similar things → pick 1 | 20-50% of those tool costs | Medium (migration) |
| Negotiate multi-year contracts | 2-3 year lock with 20-30% discount | 20-30% of vendor spend | Medium (commitment) |
| Insource vs outsource | Build internal capability vs rely on agencies/contractors | Case-by-case | High |
| Process automation | Automate manual finance/ops workflows | Time savings (1-2 FTE) | Medium-High |
| Vendor RFP / competitive bidding | Bid out your top 3 vendor categories | 10-25% of those categories | Medium |
| Office rationalization | Sublease unused space, renegotiate lease | 20-50% of office costs | Medium |

### Phase 4: Strategic Restructuring (Only in Crisis)

These hurt but save large amounts:

| Action | Savings | Impact |
|---|---|---|
| Hiring freeze | ~5-10% of annual burn (headcount stays flat) | Slows growth |
| Layoffs (10-20% of team) | 10-25% of total burn | Severe — culture, morale, momentum |
| Salary cuts | 10-20% of payroll for cuts applied | High flight risk for top performers |
| Kill a product / feature area | 10-30% of associated team cost | Strategic — refocuses the company |
| Pivot business model | Hard to quantify upfront | Existential — but sometimes necessary |

## Vendor Negotiation Playbook

### The Framework

```
1. Know your leverage:
   - How much do you spend? (total, growth rate)
   - How hard would it be to switch?
   - Are you a logo they want? (brand value)
   - Is it renewal time? (max leverage is 30-60 days before renewal)

2. Always ask for:
   - Better pricing (10-20% off is standard ask)
   - Better terms (net-30 → net-45, annual billing discount)
   - Added value if they won't move on price (more seats, premium features, training)

3. The conversation:
   "Hi [vendor], we're doing our quarterly vendor review. We value the
    product, but we're under pressure to optimize our cost structure.
    Can we discuss adjusting our plan? We're at $X/mo — would $Y/mo
    work with an annual commitment?"

4. If they say no:
   "Understood. We may need to evaluate alternatives during our next
    budget cycle. Is there anything else you can offer — maybe
    additional seats or premium features at our current price?"

5. Always get it in writing: email confirmation or contract amendment.
```

### Top Vendor by Category — Negotiation Targets

| Vendor Category | Typical Discount Achievable | Leverage Point |
|---|---|---|
| SaaS tools (< $5k/yr) | 10-20% | "We're consolidating vendors" |
| SaaS tools ($5k-50k/yr) | 15-30% | Annual commitment, competitive alternatives |
| SaaS tools (> $50k/yr) | 20-40% | Multi-year, logo value, formal RFP |
| Cloud (AWS/GCP/Azure) | 5-15% (committed use) | Reserved instances, committed spend discounts |
| Professional services (legal, accounting) | 10-30% | Fixed fee vs hourly, scope bundling |
| Recruiting agencies | 15 → 10% fee | Volume commitment |
| Insurance brokers | 10-20% | Annual re-quote, bundle policies |

## Workflow

1. **Get clean spend data** — run `subscription-management` and `accounts-payable-management` to get a full view.
2. **Categorize every line item** into the cost types above.
3. **Identify quick wins** — anything that can be actioned in < 2 weeks.
4. **Build the negotiation pipeline** — rank vendors by total spend × negotiation potential.
5. **Execute** — assign owners, set deadlines, track savings.
6. **Track actuals vs projected savings** — did we actually save what we thought we would?

## Outputs

- Spend diagnostic (spend by category, vendor, department)
- Quick-win list with estimated savings and timeline
- Vendor negotiation queue (ranked, with talking points)
- Structural improvement roadmap
- Savings tracker (projected vs actual)
- Recommendation for CEO: what to do, what NOT to cut

## Heuristics

- **Don't cut growth to save costs**: the #1 startup cost optimization error. Cutting S&M that works is self-defeating.
- **SaaS sprawl is the easiest win**: most startups have $5-20k/yr in unused/underused SaaS. A quarterly audit is worth it.
- **Renegotiate annually**: vendors expect it. If you haven't asked for a discount in 12 months, you're overpaying.
- **Cloud costs are the sneaky budget-killer**: they grow with usage and nobody watches them until the bill is shocking. Weekly monitoring.
- **Fixed fee > hourly**: for legal, accounting, and consulting — push for fixed-fee arrangements. Hourly billing incentivizes the wrong behavior.

## Edge cases

- **Hypergrowth mode**: optimizing costs aggressively can slow growth. Be selective — cut waste, not investment.
- **Pre-product-market-fit**: don't optimize. Focus entirely on finding PMF. Cost optimization is for when the model is working.
- **Burning cash with strong unit economics**: it's okay to spend if LTV/CAC > 3x and payback < 12 months. The constraint is cash, not P&L.
- **Vendor dependency risk**: if you're deeply integrated with a vendor, price negotiation leverage is limited. Focus on multi-year price locks instead.

## Linked skills

- SaaS tool audit → `subscription-management`
- Vendor spend data → `accounts-payable-management`
- Budget context → `budget-creation-management`
- Profitability to know what's worth keeping → `profitability-analysis`
- ROI case for bigger changes → `business-case-modeling`
- Working capital (payment timing) → `working-capital-optimization`

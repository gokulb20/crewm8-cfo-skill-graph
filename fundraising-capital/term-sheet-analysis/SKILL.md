---
name: term-sheet-analysis
description: Analyze and compare term sheets — valuation, liquidation preferences, anti-dilution, board composition, protective provisions, and option pool dynamics.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Fundraising, Term Sheet, Negotiation, Legal Terms, Liquidation Preference, Valuation]
    related_skills:
      - fundraising-financials
      - cap-table-management
      - fundraising-process-management
      - cost-optimization
---

# Term Sheet Analysis

Analyze and compare term sheets from multiple investors. Deconstruct each clause's economic and control impact, model real-world outcomes under different exit scenarios, and support the negotiation. Goal: the CEO understands exactly what they're signing up for.

## When to use

- "Analyze this term sheet"
- "Compare these term sheets"
- "What does this liquidation preference mean?"
- "Which term sheet is better?"
- "Model the economic outcome of these terms"
- "Explain the board and control provisions"

## Key Terms to Analyze

### Economic Terms

| Term | What it Means | Normal Range | Red Flag |
|---|---|---|---|
| **Valuation (pre-money)** | Value of the company before the new investment | Varies by stage | — |
| **Amount raised** | Total new capital | — | — |
| **Liquidation preference** | Who gets paid first in an exit | 1x non-participating (standard) | >1x, participating, cumulative dividends |
| **Participation** | Can the investor "double dip"? | No (non-participating) | Yes = participating preferred |
| **Dividends** | Accruing payments on preferred stock | None (for startups) | Cumulative > 8% |
| **Anti-dilution** | Price protection for investors | Weighted average, broad-based | Full ratchet |
| **Redemption rights** | Can investors force the company to buy back their shares? | None or > 5 years | < 5 years |
| **Option pool** | Shares reserved for employee grants | 10-20% post-Series A | If the pool is pre-money and oversized — it's a way to lower the effective valuation |

### Control Terms

| Term | Normal | Red Flag |
|---|---|---|
| **Board composition** | Balanced: 2 founders, 2 investors, 1 independent | Investor majority |
| **Protective provisions** | Standard: approval for sale, new financing, amend charter | Approval for budget, hiring, contracts over $X |
| **Drag-along rights** | Standard, majority vote | Low threshold (< majority) |
| **Founder vesting** | Standard 4-year with 1-year cliff, double-trigger acceleration | Immediate acceleration on single trigger, no vesting |
| **Information rights** | Quarterly financials, annual budget | Weekly or overly granular |
| **Right of first refusal / co-sale** | Standard | — |
| **Pro-rata rights** | Standard for lead investor | Also extends to "major investors" broadly |
| **Exclusivity / no-shop** | 30-45 days | > 60 days |
| **Legal fee cap** | Company pays investor counsel up to $X | Uncapped |

## Workflow

### 1. Term Sheet Decomposition

For each term sheet, extract and standardize all terms into a comparison table.

### 2. Economic Modeling Under Exit Scenarios

Model what everyone gets paid at different exit values:

**Scenario: $50M exit**

| | Term Sheet A (1x non-part., 12% ownership) | Term Sheet B (1x part., 15% ownership) |
|---|---|---|
| Liquidation preference | $12M | $12M |
| Participation (remaining) | — ($50M - $12M) × 12% = $4.56M | $12M + ($50M - $12M) × 15% = $17.7M |
| Total to investor | $4.56M | $17.7M |
| **Total to common/founders/employees** | $45.44M | $32.3M |

**Scenario: $200M exit**

| | Term Sheet A | Term Sheet B |
|---|---|---|
| Investor prefers non-part. | Converts to common: 12% × $200M = $24M | Converts to common: 15% × $200M = $30M |
| Common gets | $176M | $170M |

### 3. Effective Valuation (Real Price)

The headline pre-money valuation can be misleading. Calculate the **effective pre-money**:

```
Effective pre-money = (Pre-money × Post-money shares existing holders) / Post-money shares total
```

Adjust for:
- **Option pool**: if the pool increase comes from pre-money, the dilution hits existing holders, not new investors. This is a hidden price reduction.
- **Liquidation preference overhang**: a 2x liquidation preference makes that $10M investment feel like a $20M "debt" before common gets anything.

### 4. Recommendation

Score each term sheet on:
1. **Economics** (the money outcome)
2. **Control** (who makes decisions)
3. **Partner quality** (who's the person on the other side)
4. **Certainty of close** (how likely this closes)

Present a clear recommendation: "Term sheet A is better economically at exits below $80M. Term sheet B is better above $120M. Given our likely exit range of $80-150M, we recommend A."

## Outputs

- Term sheet comparison table (Markdown)
- Waterfall analysis for 3-5 exit scenarios
- "Red flag" summary — terms outside market norms
- Scorecard and recommendation
- Negotiation priorities (what to push back on, what to accept)

## Heuristics

- **1x non-participating is market for venture rounds**: anything else needs a good reason.
- **Full ratchet anti-dilution is rare and terrible**: fight it hard. It can destroy the common in a down round.
- **Pre-money option pool increase = the investor is paying less than the headline price**: a $15M pre-money with a 15% pre-money pool increase is effectively a $12.75M pre-money for existing holders.
- **Board control is more important than valuation**: a board that can fire the CEO matters more than an extra $2M in valuation.
- **Partner > firm > terms**: a great partner at a good firm with okay terms is better than a bad partner at a top firm with great terms. You're married to this person for 5-10 years.

## Edge cases

- **Multiple liquidation preferences (stacked rounds)**: Series B's 1x stacks on Series A's 1x. Model the combined overhang.
- **Pay-to-play provisions**: investors who don't participate in future rounds lose their preferred status. Protects the company but can scare off smaller investors.
- **MFN (Most Favored Nation)**: one investor gets the best terms of anyone else. Complicates future rounds.
- **Tranched investments**: money comes in stages based on milestones. The first tranche is real, the rest is at risk.

## Linked skills

- Build financial model to test scenarios → `fundraising-financials`
- Model dilution impact → `cap-table-management`
- Track in fundraise pipeline → `fundraising-process-management`
- Vendor negotiation tactics (transferable skill) → `cost-optimization`

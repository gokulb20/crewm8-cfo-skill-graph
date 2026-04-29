---
name: cap-table-management
description: Manage the capitalization table — track all equity holders, SAFEs and convertible notes, model dilution scenarios, and maintain a fully diluted view.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Fundraising, Cap Table, Equity, Dilution, SAFE, Convertible Notes, Stock Options]
    related_skills:
      - fundraising-financials
      - fundraising-process-management
      - term-sheet-analysis
      - data-room-management
      - investor-relations
      - headcount-and-comp-planning
---

# Cap Table Management

Manage the company's capitalization table — the definitive record of who owns what. Track all equity holders, model dilution from future rounds, handle SAFE/convertible note conversions, manage the option pool, and maintain a fully diluted view.

## When to use

- "Update the cap table for our new round"
- "Model dilution from this term sheet"
- "What does fully diluted ownership look like?"
- "Convert our SAFEs / notes for the Series A"
- "How big should our option pool be?"
- "Who owns what percentage?"

## Inputs

1. **Current cap table** — spreadsheet, Carta/Pulley/AngelList export, or manual listing of all securities.
2. **New financing terms** — from `term-sheet-analysis` or `fundraising-process-management`.
3. **Option plan** — current pool size, grants outstanding, available for grant.
4. **SAFE/convertible note register** — amount, valuation cap, discount rate, issue date.

## Key Concepts

### Securities to Track

| Security | Description |
|---|---|
| Common Stock | Founders, early employees, advisors |
| Preferred Stock | Investors (Series Seed, A, B, etc.) |
| Stock Options (ISOs, NSOs) | Granted but unexercised |
| RSUs (Restricted Stock Units) | Granted but unvested |
| Warrants | Right to purchase shares at a fixed price |
| SAFEs | Simple Agreement for Future Equity |
| Convertible Notes | Debt that converts to equity |

### Definitions

- **Authorized shares**: total shares the company is legally allowed to issue.
- **Issued & outstanding**: shares actually held by shareholders.
- **Fully diluted**: issued & outstanding + all options (vested and unvested) + warrants + all convertible securities (on an as-converted basis). **This is the number VCs care about.**
- **Option pool**: shares reserved for future employee grants. Typically 10–20% post-Series A, 15–25% post-seed.

## Workflow

### 1. Cap Table Format

Build a table with these columns:

| Shareholder | Security Type | Shares | Ownership % (Issued) | Ownership % (Fully Diluted) | Issue Price | Total Invested | Liquidation Preference |
|---|---|---|---|---|---|---|---|

### 2. SAFE / Note Conversion

When a priced round triggers conversion:

**SAFE with valuation cap:**
```
Conversion price = min(valuation cap / fully diluted shares pre-money, round price × discount %)
Conversion shares = SAFE investment / conversion price
```

**Convertible note:**
```
Conversion price = min(cap / fully diluted, round price × discount)
Conversion shares = (principal + accrued interest) / conversion price
```

### 3. Dilution Modeling

Model the impact of a new round:

```
Step 1: Start with current fully diluted shares (FD0)
Step 2: Increase option pool if needed (add to FD0, dilutes existing)
Step 3: Calculate new investor shares = New investment / Price per share
Step 4: New fully diluted shares = FD0 + new investor shares
Step 5: Dilution per existing holder = 1 - (ownership before / ownership after)
```

### 4. Pro Forma Cap Table (Post-Raise)

| Shareholder | Before ($) | Before (%) | After ($) | After (%) | Dilution |
|---|---|---|---|---|---|
| Founders | 6,000,000 | 60% | 6,000,000 | 42% | 30% |
| Employee Pool | 1,500,000 | 15% | 2,500,000 | 17.5% | — |
| Seed Investors | 2,000,000 | 20% | 2,000,000 | 14% | 30% |
| SAFE Holders | 500,000 | 5% | 800,000 | 5.6% | — |
| New Series A | — | — | 3,000,000 | 20.9% | — |
| **Total** | **10,000,000** | **100%** | **14,300,000** | **100%** | |

### 5. Common Calculations

- **Price per share**: Pre-money valuation / fully diluted shares pre-money.
- **Ownership %**: Shares held / total fully diluted shares.
- **Investment multiple**: Current value (per latest round price) / total invested.
- **Founder vesting status**: how much is vested vs unvested.

### 6. Cap Table Hygiene Checklist

- [ ] All grants have board approval documented
- [ ] 83(b) elections filed for all restricted stock grants
- [ ] No "missing" shares (issued - outstanding doesn't reconcile)
- [ ] Option plan has enough shares for planned hiring for next 12 months
- [ ] Advisor grants have vesting schedules
- [ ] No oral promises of equity that aren't documented
- [ ] 409A valuation is current (within 12 months)

## Outputs

- Current cap table (issued & fully diluted views)
- SAFE/note conversion analysis
- Dilution waterfall from proposed round
- Pro forma cap table post-raise
- Option pool analysis (grants outstanding, burn rate, months until depletion)

## Heuristics

- **Fully diluted is the only number that matters**: VCs negotiate on fully diluted ownership. Your 25% of "issued" could be 15% fully diluted.
- **Option pool math**: pre-money pool increases are worse for existing holders than post-money pool increases. Model both.
- **Founder dilution**: founders typically see 30–40% dilution at Series A, 20–25% at Series B. After Series B, a founder who started with 50% might hold 20–25%.
- **SAFE overhang**: SAFEs can be a nasty surprise if you have many of them. Model the most dilutive conversion (highest cap, lowest discount).
- **409A**: the strike price for new option grants must be at or above the 409A valuation. Refresh every 12 months or after a material event.

## Edge cases

- **MFN (Most Favored Nation) SAFEs**: some SAFEs have a clause that gives the holder the best terms of any subsequent SAFE. Track this.
- **Pro-rata rights**: existing investors may have the right to maintain their ownership %. Factor into dilution.
- **Anti-dilution**: weighted average vs full ratchet. Full ratchet is brutal — model carefully.
- **Secondary sales**: founders/employees selling shares in the round. Doesn't dilute but changes the shareholder base.
- **International shareholders**: tax withholding implications, exchange controls, FIRPTA.

## Linked skills

- Fundraising model & valuation → `fundraising-financials`
- Term sheet terms → `term-sheet-analysis`
- Round timing & structure → `fundraising-process-management`
- Data room document storage → `data-room-management`
- Investor reporting → `investor-relations`
- Option pool + hiring plan → `headcount-and-comp-planning`

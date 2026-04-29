---
name: banking-relationship-management
description: Manage banking relationships — account optimization, fee negotiation, credit facility oversight, treasury yield, and fraud prevention.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Cash, Treasury, Banking, Credit Facilities, Treasury Management, Fee Optimization]
    related_skills:
      - cash-monitoring
      - cash-forecasting
      - working-capital-optimization
      - bank-reconciliation
---

# Banking Relationship Management

Manage the company's banking infrastructure — choose the right banks, optimize accounts, negotiate fees, oversee credit facilities, maximize yield on idle cash, and prevent fraud. Goal: the banking stack is efficient, secure, and invisible.

## When to use

- "Review our banking setup"
- "Should we open another account?"
- "Can we get better rates on our deposits?"
- "Negotiate bank fees"
- "Review our credit facility"
- "How should we invest excess cash?"

## Inputs

1. **Current banking inventory** — which banks, which accounts, what they're used for.
2. **Fee statements** — last 3 months of bank fees across all accounts.
3. **Yield data** — current interest rates earned on deposits.
4. **Credit facility terms** — if any venture debt or line of credit exists.
5. **Cash forecast** — from `cash-forecasting` to plan cash needs.

## Workflow

### 1. Banking Architecture Review

The standard startup banking stack:

| Layer | Purpose | Example |
|---|---|---|
| **Operating account** | Day-to-day cash in/out, payroll, vendor payments | Mercury, SVB, Brex |
| **Reserve/savings** | Excess cash earning yield | Mercury Treasury, SVB Money Market, TreasuryDirect |
| **Credit card** | Employee spend, recurring subscriptions | Brex, Ramp, Mercury IO |
| **Payment processor** | Customer payment collection | Stripe, Paddle |

Evaluate: is the stack right-sized? Too many banks = reconciliation complexity. Too few = concentration risk.

### 2. Fee Analysis & Negotiation

Track all fees over the last 3 months:

| Fee Type | Monthly Avg | Annualized | Negotiable? |
|---|---|---|---|
| Wire transfer fees (domestic) | $75 (3 × $25) | $900 | Yes — ask for a bundle or free tier |
| Wire transfer fees (international) | $90 (2 × $45) | $1,080 | Sometimes — volume-based |
| ACH fees | $0 | $0 | Usually free |
| Account maintenance | $0 | $0 | Most startup banks are free |
| FX conversion markup | ~1–3% hidden | 1-3% of volume | Can negotiate tighter spreads |
| Card processing (Stripe) | ~2.9% + $0.30 | Depends on volume | Volume-based discount at > $100k/mo |

- Any fee > $500/yr that isn't competitive → open a negotiation.
- "We're considering consolidating to fewer banks" is the most effective negotiation opener.

### 3. Yield Optimization

For excess cash (anything beyond 2 months of operating expenses):

| Vehicle | Typical Yield (2026) | Liquidity | Risk |
|---|---|---|---|
| Business savings / money market | 3-5% | Next-day | Very low |
| Treasury bills (short-term) | 4-5% | Maturity or secondary sale | Essentially zero credit risk |
| Sweep accounts / managed treasury | 4-5% | Same-day | Very low, FDIC insured via network |
| Corporate bonds | 5-6% | Secondary market | Credit risk, duration risk |
| Money market funds (SNAXX, VMFXX) | 4-5% | Next-day | Very low, not FDIC insured |

- **For startups**: never chase yield. Liquidity and principal preservation > extra 0.5%.
- **Model**: if you have $2M excess cash, every 1% of additional yield = $20k/yr. Worth spending time on.

### 4. Credit Facility Management

If you have venture debt or a line of credit:

- Track: drawn amount, undrawn amount, interest rate, interest-only period end, amortization start, covenants.
- **Covenant compliance check**: minimum cash, liquidity ratio, or ARR-based covenants. Run this monthly.
- **Draw planning**: time draws to minimize average balance × interest rate. Only draw what you need for the next 30 days.
- **Refinancing triggers**: if your ARR has grown > 3x since the facility was issued AND rates have dropped, it's worth shopping.

### 5. Fraud Prevention

Bank fraud is the #1 financial risk for startups. Implement:

- **Dual approval**: any payment > $X requires two people.
- **ACH positive pay / debit blocks**: prevent unauthorized ACH pulls.
- **Payment instruction verification**: always call a known number (not the one in the email) to verify payment change instructions.
- **Beneficiary pre-registration**: whitelist known vendors, block new ones by default.
- **Fraud insurance / cyber insurance** — make sure the policy covers social engineering / wire fraud.

## Outputs

- Banking architecture summary with recommendations
- Fee analysis with negotiation targets
- Yield optimization plan with projected incremental interest income
- Credit facility covenant compliance tracker
- Fraud prevention checklist

## Heuristics

- **Two-bank rule**: always have at least two banks. If one freezes your account (it happens), you can still make payroll.
- **Concentration risk**: no single bank should hold > 65% of total cash.
- **Yield on operating cash**: a difference of 2% on $1M = $20k/yr. That's a meaningful amount for a startup with 10 employees.
- **Credit facilities**: treat as insurance, not strategy. They're a bridge to the next equity round or to profitability, not a substitute.

## Edge cases

- **International banking**: if you have foreign subs, you likely need local bank accounts for local currency operations. Factor in cross-border transfer costs and timing.
- **Crypto banking**: very few banks will touch crypto-related flows. Silvergate and Signature are gone; options are limited. Plan for 2-4 week onboarding.
- **Bank failure contingency**: since SVB 2023, maintain a written plan: how to make payroll if your primary bank is inaccessible for 1 week.

## Linked skills

- Monitor daily cash and flag anomalies → `cash-monitoring`
- Model banking costs in forecast → `cash-forecasting`
- Payment timing strategy → `working-capital-optimization`
- Reconciliation workflow → `bank-reconciliation`

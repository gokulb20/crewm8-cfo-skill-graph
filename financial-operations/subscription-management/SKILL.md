---
name: subscription-management
description: Track, analyze, and optimize all SaaS subscriptions — renewals, usage analysis, cost optimization, vendor consolidation, and cancellation workflows.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Financial Operations, Subscriptions, SaaS, Cost Optimization, Renewals, Vendor Management]
    related_skills:
      - transaction-processing
      - accounts-payable-management
      - cost-optimization
      - budget-creation-management
      - ledger-management
---

# Subscription Management

Track every SaaS subscription the company pays for — who uses it, when it renews, what it costs, and whether it's still worth it. Goal: eliminate zombie subscriptions, right-size plans, time renewals strategically, and keep the SaaS stack lean.

## When to use

- "Audit our SaaS subscriptions"
- "What subscriptions do we have / when do they renew?"
- "Optimize our tool stack / find unused subscriptions"
- "Review this renewal / negotiate this contract"
- "Consolidate overlapping tools"

## Inputs

1. **Subscription inventory** — source from: accounting system (QuickBooks/Xero), corporate card exports, bank statements, email invoices, SSO/procurement tools (Vendr, Tropic, Zylo).
2. **Usage data** — login frequency per user, seat utilization, feature adoption. Either from the vendor's admin panel or from SSO logs.
3. **Contract terms** — renewal date, term length, auto-renewal clause, cancellation window, price lock.

## Workflow

### 1. Build the Subscription Inventory

Compile into a unified register:

| Vendor | Product | Plan/Tier | Monthly Cost | Annual Cost | Users/Seats | Billing Owner | Renewal Date | Auto-Renew? | Cancel Window |
|---|---|---|---|---|---|---|---|---|---|
| HubSpot | CRM | Pro | $890 | $10,680 | 8/10 | Sales | 2026-07-15 | Yes | 30 days |
| Figma | Design | Enterprise | $540 | $6,480 | 4/15 | Design | 2026-09-01 | Yes | 30 days |
| Slack | Messaging | Business+ | $1,200 | $14,400 | 22/25 | CEO | 2027-01-01 | Yes | 60 days |

Add: annualized total, cost per seat, cost as % of total SaaS spend.

### 2. Usage Analysis

For each subscription, assess:

- **Seat utilization**: active users / paid seats. < 70% → flag for downsizing.
- **Login frequency**: users who haven't logged in > 30 days.
- **Feature overlap**: if two tools serve the same function, flag for consolidation.
- **Cost trend**: is the cost growing faster than the company?
- **Contract terms**: is the price locked or variable? Any upcoming price increases?

### 3. Optimization Recommendations

Categorize every subscription:

| Action | Criteria | Example |
|---|---|---|
| **Cancel immediately** | No active users in 60+ days, no critical dependency | That SEO tool nobody uses |
| **Downsize** | < 50% seat utilization, can reduce tier | Enterprise plan for a team of 5 |
| **Renegotiate** | Renewal within 90 days, > $5k/yr, no price lock | Request volume discount, annual commit |
| **Consolidate** | Functional overlap with another tool | Notion vs Confluence vs Google Docs |
| **Keep as-is** | High utilization, mission-critical, fair price | AWS, GitHub |
| **Replace with free/OSS** | Light usage of expensive tool, OSS alternative exists | Figma → Penpot for basic work |

### 4. Renewal Calendar

Produce a 12-month forward view:

```
May 2026:    HubSpot ($10,680) — 30-day cancel window: ACT NOW
Jun 2026:    —
Jul 2026:    Datadog ($18,000) — negotiate by Jun 01
Aug 2026:    —
Sep 2026:    Figma ($6,480)
Oct 2026:    Salesforce ($24,000) — start negotiation Aug 01
Nov 2026:    —
Dec 2026:    —
Jan 2027:    Slack ($14,400)
Feb 2027:    —
Mar 2027:    —
Apr 2027:    —
```

Flag any renewal > $10k/yr that is within 90 days but hasn't been reviewed.

### 5. Quarterly Audit

Run this skill at least quarterly, at budget review time. Compare the inventory against:
- Budget line items (`budget-creation-management`)
- Actual bank charges (`transaction-processing`, `bank-reconciliation`)
- New tools that appear without a corresponding procurement record (shadow IT)

## Outputs

- **Subscription inventory** (Markdown table, sorted by annual cost descending)
- **Optimization hit list** — ranked by savings impact
- **Renewal calendar** — next 12 months with action deadlines
- **Executive summary** — total monthly/annual SaaS spend, change from last quarter, projected annual savings from optimization

## Heuristics

- **Average SaaS spend per startup employee**: $2,000–$4,000/yr at seed, $3,000–$6,000/yr at Series A+. If you're far above, you have a sprawl problem.
- **80/20 rule**: 20% of your subscriptions drive 80% of the spend. Focus energy there.
- **Annual vs monthly billing**: annual almost always saves 15-20% vs monthly. For tools you know you'll use for a year, switch.
- **Free tier**: always try the free tier before adding a paid tool. Many startups pay for Slack/Notion/Figma when free would suffice for a team of 5-10.
- **Zombie subscriptions**: on average, 30% of SaaS subscriptions in a 50-person startup are unused or underused.

## Edge cases

- **Per-seat pricing that scales with customers** (e.g., Intercom, HubSpot): model the cost curve as customer count grows.
- **Usage-based pricing** (AWS, Datadog, Twilio): harder to cap, need usage alerts. Treat differently from fixed-price subs.
- **Annual contracts with monthly payment**: they're still a 12-month commitment even if billed monthly. Don't assume cancellation is easy.
- **Founder-purchased tools**: may not be on the corporate card. Hunt for these.

## Linked skills

- Categorize subscription charges → `transaction-processing`
- Time payments around renewals → `accounts-payable-management`
- Broader cost reduction sprint → `cost-optimization`
- Align with budget → `budget-creation-management`
- Post amortization entries → `ledger-management`

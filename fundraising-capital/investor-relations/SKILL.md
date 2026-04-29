---
name: investor-relations
description: Manage investor communications — monthly/quarterly updates, board meeting preparation, investor portals, ad-hoc requests, and relationship nurturing.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Fundraising, Investor Relations, Board Meetings, Investor Updates, Stakeholder Communications]
    related_skills:
      - board-reporting
      - financial-statement-generation
      - fundraising-process-management
      - cash-monitoring
      - cap-table-management
      - data-room-management
---

# Investor Relations

Manage ongoing communication with investors and the board — from regular updates to board meeting prep to ad-hoc requests. Goal: investors feel informed, engaged, and ready to help when you need them.

## When to use

- "Draft this month's investor update"
- "Prepare for the board meeting"
- "What should we tell investors about [X]?"
- "Create an investor portal / newsletter"
- "Respond to this investor question"
- "Annual shareholder meeting prep"

## Inputs

1. **Investor & board member list** — name, firm, contact info, board status, investment amount, relationship notes.
2. **Current financials** — from `financial-statement-generation` and `cash-monitoring`.
3. **Key metrics** — ARR, growth, churn, NRR, gross margin, burn multiple.
4. **Company updates** — wins, challenges, asks, strategic decisions from the CEO/leadership.
5. **Board meeting schedule** — dates, format (virtual/in-person), upcoming agenda items.

## Workflow

### 1. Monthly/Quarterly Investor Update

The standard format that investors actually read:

```
Subject: [Company Name] — April 2026 Update

Hi everyone,

TL;DR: [One sentence summary — the most important thing that happened.]

📈 Metrics (vs last month / last quarter):
- ARR: $1.45M (+15% MoM / +140% YoY)
- Customers: 142 (+12)
- Gross Margin: 79% (flat)
- Net Revenue Retention: 115%
- Cash: $2.8M (24 months runway)
- Burn: $92k (net burn this month)

🎉 Wins:
- Closed Acme Corp ($120k ARR, our largest deal ever)
- Launched AI feature — 40% of customers tried it in week 1
- Hired VP of Sales (ex-Figma)

⚠️ Challenges:
- Churn spiked to 3.2% this month (two SMB bankruptcies — likely not trend)
- Key eng hire declined offer — restarting search
- AWS bill growing faster than revenue — investigating optimization

🙏 Asks (how you can help):
- Intros to: VP Eng candidates, Series A leads at Benchmark/a16z
- Feedback on: new pricing page (link)
- Reference calls with: fintech CTOs for our enterprise deal

📅 Next board meeting: June 12 — materials by June 5

Thanks,
[CEO Name]
```

### 2. Board Meeting Preparation

**2 weeks before:**
- Send calendar invite with proposed agenda.
- Request agenda items from board members.

**1 week before:**
- Circulate board deck (see `board-reporting` skill for full format).
- Include: financial summary, metrics dashboard, strategic topics, voting items.

**Meeting structure (90 minutes):**

| Time | Item | Owner |
|---|---|---|
| 0-5 min | Approve prior minutes, consent agenda | CEO |
| 5-20 min | CEO update — state of the company | CEO |
| 20-35 min | Financial review & KPIs | CFO |
| 35-55 min | Strategic deep-dive (one topic per meeting) | CEO / Lead |
| 55-70 min | Discussion / decisions | All |
| 70-85 min | Forward calendar, action items | CEO |
| 85-90 min | Executive session (board only, no management) | Board |

**48 hours after:**
- Send minutes, action items, and next meeting date.

### 3. Ad-Hoc Investor Requests

When an investor asks for something:
1. Acknowledge within 24 hours (even if you don't have the answer yet).
2. Route to the right skill for data (financials, cap table, metrics).
3. Always provide context, not just raw data. "Here's our ARR trend. The dip in March was seasonality — we saw the same thing last year."
4. Track all outgoing data — investors talk to each other. Be consistent.

### 4. Investor CRM

Maintain a lightweight investor CRM:

| Investor | Firm | Board? | Last Touch | Notes | Warm Intros? |
|---|---|---|---|---|---|
| Sarah Chen | a16z | Yes | Apr 15 (board) | Very helpful on GTM strategy | Yes — portfolio companies |
| Mark Ruiz | XYZ Capital | No | Mar 28 (update) | Introduced us to 2 hires | Yes — SaaS founders |
| ... | ... | ... | ... | ... | ... |

### 5. Bad News Communication

Framework for delivering bad news to investors:
1. **Lead with the news** — don't bury it.
2. **What happened, why, and what we're doing about it.**
3. **Impact on metrics / runway.**
4. **What we need / what's changing.**
5. **Next update.**

Send bad news proactively. Investors hate surprises more than bad news.

## Outputs

- Monthly investor update (email-ready)
- Board meeting agenda and timeline
- Investor contact summary
- Action item tracker from last board meeting
- Investor sentiment / engagement score (crude: who opens, who replies, who's gone silent)

## Heuristics

- **Consistency beats perfection**: a simple update sent on the 5th of every month is 10x better than a polished update sent on the 20th when you remember.
- **Bad news fast**: tell investors about problems within 48 hours. They can help if they know.
- **Ask specifically**: "Can you help?" gets ignored. "Can you intro us to the CTO at Figma?" gets responses.
- **Investors want to help**: founders under-ask. Every update should have at least one concrete ask.
- **Board meetings are for strategy, not status**: send the status update ahead of time. Use meeting time for discussion and decisions.

## Edge cases

- **Lead investor leaving their firm**: the relationship is usually with the partner, not the firm. Nurture the relationship, but don't assume the firm's commitment stays the same.
- **Conflicted investors**: an investor who invested in a competitor. Handle with care — limit info shared. Flag in the CRM.
- **Unresponsive investors**: some investors go silent after writing the check. Track who's engaged and who's not. Don't spend energy chasing ghosts.
- **Shareholder consents**: major actions (new round, acquisition, IPO) may require shareholder votes. Know your voting thresholds.

## Linked skills

- Board deck & financial analysis → `board-reporting`
- Financial statements → `financial-statement-generation`
- Fundraising timeline & strategy → `fundraising-process-management`
- Cash snapshot for updates → `cash-monitoring`
- Cap table for ownership questions → `cap-table-management`
- Data room for document sharing → `data-room-management`

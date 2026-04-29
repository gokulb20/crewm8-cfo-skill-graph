---
name: board-reporting
description: Prepare board meeting materials — executive summary, financial review, KPI dashboards, variance analysis, strategic commentary, and action tracking.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Reporting, Board, Board Deck, Executive Summary, Variance Analysis, Investor Communications]
    related_skills:
      - financial-statement-generation
      - investor-relations
      - cash-monitoring
      - forecast-accuracy-tracking
      - monthly-close-process
      - budget-creation-management
---

# Board Reporting

Prepare comprehensive board meeting materials. From the financial review to the strategic narrative, produce clear, honest, and decision-ready board decks. Goal: the board leaves the meeting informed, aligned, and knowing exactly how they can help.

## When to use

- "Prepare for the board meeting"
- "Create the board deck"
- "Financial review for the board"
- "Board meeting agenda and materials"
- "Summarize this quarter for the board"
- "What should we present to the board?"

## Board Deck Structure

### Slide 1: Executive Summary (1 slide)

The "TL;DR" for the busiest people in the room:

```
Q2 2026 — Executive Summary

ARR: $4.1M (+28% QoQ, +95% YoY)           Cash: $8.2M (20 months runway)
NRR: 112%                                    Burn: $340k/mo (net)
Gross Margin: 81%                            Headcount: 42 (+5 this quarter)

Key Wins:
  - Closed 3 enterprise logos ($200k+ ACV each)
  - Launched v2 platform — 80% adoption in week 1
  - Hired VP Engineering (starting June 1)

Key Challenges:
  - SMB churn ticked up to 3.5% (monitoring)
  - Sales cycle for mid-market stretching from 45 to 60 days

3 Asks of the Board Today:
  1. Approve Q3 budget (+15% investment in S&M)
  2. Intros to Series B leads at [Firm A] and [Firm B]
  3. Feedback on international expansion timing
```

### Slide 2-3: Financial Review

P&L summary (quarterly), with % of revenue:

| ($ in 000s) | Q2 2026 Actual | Q2 2026 Plan | Variance % | Q1 2026 | QoQ % |
|---|---|---|---|---|---|
| Revenue | $1,100 | $1,050 | +5% | $860 | +28% |
| COGS | $209 | $200 | +5% | $168 | +24% |
| Gross Profit | $891 | $850 | +5% | $692 | +29% |
| Gross Margin % | 81% | 81% | — | 80% | +1pp |
| OpEx (total) | $1,245 | $1,200 | +4% | $1,020 | +22% |
| R&D | $498 | $480 | +4% | $420 | +19% |
| S&M | $435 | $420 | +4% | $350 | +24% |
| G&A | $312 | $300 | +4% | $250 | +25% |
| Net Income (Loss) | ($354) | ($350) | −1% | ($328) | +8% |

### Slide 4: Key Metrics Dashboard

| Metric | Current Q | Prior Q | QoQ Trend | Target | Status |
|---|---|---|---|---|---|
| ARR Growth Rate | 28% QoQ | 25% | ↑ | >20% | 🟢 |
| Net Revenue Retention | 112% | 108% | ↑ | >110% | 🟢 |
| Logo Churn (monthly) | 2.5% | 2.0% | ↑ | <2% | 🟡 |
| CAC Payback (months) | 13 | 12 | ↑ | <12 | 🟡 |
| LTV / CAC | 4.5x | 5.0x | ↓ | >3x | 🟢 |
| Gross Margin | 81% | 80% | ↑ | >80% | 🟢 |
| Burn Multiple | 1.6x | 1.4x | ↑ | <1.5x | 🟡 |
| Magic Number | 1.1x | 1.0x | ↑ | >1.0x | 🟢 |
| Rule of 40 | 17 | 20 | ↓ | >40 | 🔴 |

### Slide 5: Cash & Runway

```
Cash Position:
  Start of Q2:  $8,720k
  End of Q2:    $8,200k
  Net Burn Q2:  $520k → ~$173k/month (vs $165k plan)

Runway: 20 months at current burn
Zero Cash Date: March 2028 (no changes)

Cash Waterfall:
  $8,720k → +$3,300k revenue booked − $2,090k OpEx − $310k capex/other − $1,420k working capital = $8,200k
```

### Slide 6-7: Strategic Deep-Dive

One strategic topic per board meeting. Examples:
- Product roadmap review
- Go-to-market strategy
- International expansion plan
- Fundraising strategy
- Competitive landscape shift
- Org structure / key hires

Structure: Context → Options considered → Recommendation → Key decisions needed.

### Slide 8: Headcount & Hiring

| Department | Q1 End | Hired | Departed | Q2 End | Plan |
|---|---|---|---|---|---|
| Engineering | 18 | +3 | −1 | 20 | 20 |
| Product / Design | 5 | +1 | 0 | 6 | 6 |
| Sales | 7 | +2 | 0 | 9 | 9 |
| Marketing | 3 | +1 | 0 | 4 | 4 |
| G&A | 4 | +1 | −1 | 4 | 5 |

### Slide 9: Forward Look & Asks

- Next quarter's priorities (3-5 bullets)
- Key milestones the team is driving toward
- Specific asks of the board (intros, approvals, advice)
- Upcoming key dates (next board meeting, fundraising timeline)

## Workflow

1. Collect data from: `financial-statement-generation`, `cash-monitoring`, `forecast-accuracy-tracking`, and department heads.
2. Build each slide with clear narratives. Every number should have a "so what?"
3. Draft the executive summary LAST (once you understand the full picture).
4. Circulate the deck 5-7 days before the board meeting.
5. After the meeting: send minutes, action items, and updated materials within 48 hours.

## Outputs

- Complete board deck (Markdown/text format, ready for slide creation)
- Executive summary (can stand alone as an email)
- Supporting appendix: detailed financials, pipeline data, cap table
- Pre-read email introducing the materials
- Post-meeting minutes template

## Heuristics

- **Board meetings are for strategy, not status**: send the financial review ahead of time. Spend meeting time on decisions.
- **Bad news first, honestly**: boards can smell spin. Lead with the real challenges.
- **Every slide should have a clear "so what?"**: if you can't explain why a slide matters in one sentence, cut it.
- **Three asks per meeting, max**: more than that and nothing gets done.
- **The CEO presents, the CFO supports**: the board deck reflects the CEO's voice. The CFO ensures the numbers are right and the narrative is consistent.

## Edge cases

- **Crisis board meetings** (cash crunch, co-founder conflict, major customer loss): shorter deck, focused entirely on the problem, options, and decision needed.
- **First board meeting for a new investor**: include appendices with company history, cap table evolution, and product roadmap. They need context.
- **Board members who don't engage**: if a board member consistently doesn't read materials or contribute, flag to the CEO. Bad board members are worse than no board members.

## Linked skills

- Financial statements → `financial-statement-generation`
- Investor communications → `investor-relations`
- Cash data → `cash-monitoring`
- Forecast accuracy context → `forecast-accuracy-tracking`
- Close the books → `monthly-close-process`
- Budget comparison → `budget-creation-management`

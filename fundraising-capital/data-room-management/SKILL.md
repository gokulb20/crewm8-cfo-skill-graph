---
name: data-room-management
description: Build and maintain the investor data room — organize financials, metrics, legal docs, contracts, and customer references for fundraising due diligence.
version: 1.0.0
author: Gokul
license: MIT
metadata:
  hermes:
    tags: [Finance, Fundraising, Data Room, Due Diligence, Investor, Fundraising Preparation]
    related_skills:
      - fundraising-financials
      - fundraising-process-management
      - cap-table-management
      - financial-statement-generation
      - board-reporting
      - monthly-close-process
---

# Data Room Management

Build and maintain a comprehensive investor data room. Structure the folder hierarchy, collect and organize all documents, track what's missing, maintain version control, and prepare for due diligence. Goal: when an investor asks for something, the answer is "it's already in the data room."

## When to use

- "Set up / organize our investor data room"
- "What's missing from our data room?"
- "Organize these documents for due diligence"
- "Create a data room checklist"
- "Update the data room for our next fundraise"

## Inputs

1. **Existing document inventory** — whatever financials, legal docs, metrics, and contracts already exist.
2. **Fundraise stage** — pre-seed, seed, Series A, Series B (determines the depth needed).
3. **Data room platform** — Google Drive, Dropbox, Docsend, Notion, dedicated VDR (FirmRoom, Intralinks).

## Data Room Structure

### Standard Folder Hierarchy

```
📁 01 — Company Overview
  ├── Company one-pager / pitch deck
  ├── Mission, vision, values
  ├── Founding story / origin
  └── Press mentions, awards, recognition

📁 02 — Team
  ├── Org chart
  ├── Founder bios & LinkedIn links
  ├── Key hire bios
  └── Advisor list with bios

📁 03 — Financials
  ├── Historical P&L (monthly, last 2-3 years)
  ├── Historical balance sheet (quarterly at minimum)
  ├── Historical cash flow statements
  ├── Annual budget & forecast (3-year projection)
  ├── Unit economics model (CAC, LTV, payback by segment)
  ├── Revenue by customer / cohort analysis
  ├── Burn multiple and efficiency metrics
  └── Cap table (fully diluted, including SAFEs/notes)

📁 04 — Product & Technology
  ├── Product overview / screenshots / demo video link
  ├── Product roadmap (current + next 12-18 months)
  ├── Architecture overview
  ├── IP / patents / trademarks
  └── Security certifications (SOC 2, ISO 27001, etc.)

📁 05 — Market & Competition
  ├── TAM / SAM / SOM analysis
  ├── Competitive landscape / battle cards
  ├── Market trends & analyst reports
  └── Customer segments and personas

📁 06 — Go-To-Market & Customers
  ├── Customer list (anonymized or named, with ARR)
  ├── Top 10 customer case studies / references
  ├── NPS scores / CSAT data
  ├── Sales playbook / GTM strategy doc
  └── Channel / partner strategy

📁 07 — Legal & Compliance
  ├── Certificate of incorporation
  ├── Bylaws / operating agreement
  ├── All financing docs (SAFEs, notes, stock purchase agreements)
  ├── Material contracts (top customers, top vendors)
  ├── Employment / IP assignment agreements
  ├── Privacy policy, terms of service
  ├── Compliance certifications (GDPR, CCPA)
  └── Any litigation / disputes (current or threatened)

📁 08 — Fundraise-Specific
  ├── Use of funds
  ├── Target raise amount & structure rationale
  ├── Current cap table (detailed)
  ├── Pro forma cap table post-raise
  └── Comparable exits / valuation comps
```

## Workflow

### 1. Audit Current State

For each folder above, mark status:
- ✅ Complete & current
- ⚠️ Exists but stale (> 3 months old)
- ❌ Missing

### 2. Fill Gaps

Prioritize: Financials (03) > Customers (06) > Legal (07) > Everything else.

Hand off to the respective skills:
- Historical financials & forecast → `financial-statement-generation`, `revenue-forecasting`
- Unit economics → `unit-economics-analysis`
- Cap table → `cap-table-management`

### 3. Version Control & Redaction

- **Naming convention**: `[Document] — [Date] v[X] — [Status].pdf`
- **Redact PII**: customer names in public documents if customers haven't consented.
- **Audit trail**: who uploaded what and when.

### 4. Access Control

- **Tier 1 (public preview)**: pitch deck, one-pager. Anyone with the link.
- **Tier 2 (signed NDA)**: financials, customer list, cap table. Track who views.
- **Tier 3 (term sheet received)**: full legal diligence, material contracts, employment agreements.

### 5. Maintain

- Update financials after every monthly close (`monthly-close-process`).
- Refresh team page after every hire/departure.
- Quarterly full audit of the data room.

## Outputs

- Data room structure audit (what's in each folder, what's current, what's missing)
- Prioritized gap-fill plan with responsible owners and deadlines
- Access log (who's viewed what, for tiered data rooms)
- Checklist: is the data room "investor-ready"?

## Heuristics

- **Speed wins**: the #1 signal in fundraising. A well-organized data room that answers questions before they're asked accelerates the process dramatically.
- **Financials matter most**: if your historical financials are messy or don't tie to your board reports, fix that before anything else.
- **Don't over-prepare**: at seed, you need a deck, a basic financial model, and a clean cap table. At Series A and beyond, the bar rises.
- **Never include full customer names without consent**: redact or use "Enterprise SaaS Company ($500k ARR)" format.

## Edge cases

- **Hard things**: regulatory investigations, co-founder disputes, lawsuits. Don't hide them — prepare a concise, factual document. Investors will find out.
- **IP ownership gaps**: every founder and employee must have signed IP assignment. This is the #1 diligence kill-switch.
- **International entities**: if you have foreign subs, include their formation docs and local counsel contacts.

## Linked skills

- Build fundraising financial model → `fundraising-financials`
- Plan fundraise timeline & strategy → `fundraising-process-management`
- Cap table → `cap-table-management`
- Generate financial statements → `financial-statement-generation`
- Board & investor materials → `board-reporting`
- Keep financials current → `monthly-close-process`

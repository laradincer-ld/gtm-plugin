# company-context.md · Pusula Analytics

Draft for review, written 2026-09-26 from five public Pusula materials only (listed under Sources). Every line carries its source. A reading that goes beyond the sources is marked "(hypothesis: ...)". A gap is marked "[[QUESTION Qn: ...]]", where Qn is its number in questions.md; unnumbered questions are lower priority.

## Sources
| Document | Date | Author | Sections it can answer |
| --- | --- | --- | --- |
| Homepage, pusula.example (pusula-homepage.md) | captured 2026-09-20 | Pusula website, marketing copy (public) | GTM motion, Product and offer, Legal entity, Company introduction, ICP and personas, Messaging, Competitors, Proof points |
| Pricing page, https://pusula.example/pricing (pusula-pricing-page.md) | captured 2026-09-20; the page shows no effective date | Pusula website, public list prices | Price list, Product and offer, Discounts and approvals, Commercial terms, GTM motion, Customer management model |
| Kedi Market blog post, "How Kedi Market grew conversion 300% with Pusula" (pusula-customer-story-blog.md) | posted 2026-06-11 | Pusula marketing team | Proof points, ICP and personas, Messaging |
| AE job posting, "Founding Account Executive (London or Istanbul)" (pusula-job-posting-ae.md) | posted 2026-09-01 | Pusula careers page (author not named) | GTM motion, Customer management model, ICP and personas |
| Security docs, docs.pusula.example, "Security, privacy and limits" (pusula-docs-security-limits.md) | captured 2026-09-20 | Pusula product documentation | Product and offer, Commercial terms, Company introduction (certifications), Messaging |

All five are public, outward-facing pages. None is an internal policy, price document or contract, so internal rules (discount authority, approvals, contract terms) are not covered and appear as questions. Website copy is public but not confirmed as approved text for proposals.

## GTM motion
_Last updated: 2026-09-26 · Source: Pricing page (2026-09-20), Homepage (2026-09-20), AE job posting (2026-09-01)_
- Motion: hybrid, PLG for Free, Growth and Business, sales-led for Enterprise, with Enterprise deals worked mainly from product-qualified leads (hypothesis: read from the pricing page and the AE posting; the sales motion is new, since the first AE was being hired in September 2026).
- [[QUESTION Q1: Confirm the split above: self-serve up to Business, sales only for Enterprise new contracts and expansions.]]
- Evidence, self-serve: "Start free — no credit card" on the homepage, and published prices for Free, Growth and Business (source: Homepage, 2026-09-20; Pricing page, 2026-09-20).
- Evidence, self-serve: "Pusula grew to 2,000+ customers without a sales team: teams sign up, get value, and upgrade on their own." (source: AE job posting, 2026-09-01)
- Evidence, sales-led: Enterprise is priced "Contact sales"; the homepage also offers "Book a demo" (source: Pricing page, 2026-09-20; Homepage, 2026-09-20).
- Evidence, sales-led: the first AE will "work product-qualified leads (PQLs): accounts on Growth or Business whose usage, seat count or event volume shows they are ready for Enterprise" and "close Enterprise contracts and expansions" (source: AE job posting, 2026-09-01).
- Partner-led: no partner, reseller or marketplace channel appears in any of the five materials (source: all five materials).
- Who answers "Contact sales" and "Book a demo" today, and the revenue split between self-serve and Enterprise: not in the materials. [[QUESTION Q4: Who handles these requests today, how many Enterprise customers and open evaluations exist, and what share of revenue is Enterprise?]]

## Customer management model
_Last updated: 2026-09-26 · Source: Pricing page (2026-09-20), AE job posting (2026-09-01)_
- Free, Growth and Business: scaled and self-serve; no named owner appears in the materials (hypothesis: nobody owns these customers yet; Business includes "priority support", which is support rather than account ownership) (source: Pricing page, 2026-09-20).
- Enterprise: success-manager model; the Enterprise plan includes a "dedicated success manager" (source: Pricing page, 2026-09-20), and the AE will "hand over to our Customer Success lead after signature" (source: AE job posting, 2026-09-01) (hypothesis: one Customer Success lead covers all Enterprise accounts today).
- Expansion of Enterprise accounts: the AE posting lists "Close Enterprise contracts and expansions" as an AE task (source: AE job posting, 2026-09-01).
- Renewals, and any owner for Growth and Business customers: not in the materials. [[QUESTION Q5: After handover, who owns Enterprise renewals and expansions, and does anyone own Growth and Business customers?]]
- No named-account (key account) model appears in the materials.

## Product and offer
_Last updated: 2026-09-26 · Source: Homepage (2026-09-20), Pricing page (2026-09-20), Security docs (2026-09-20), AE job posting (2026-09-01)_
- What is sold: product analytics software on four plans, Free, Growth, Business and Enterprise (source: Pricing page, 2026-09-20).
- Product description (from the website; to be confirmed as approved text): "Product analytics your whole team can use. Understand what users do, where they drop off and what makes them stay. No SQL needed." (source: Homepage, 2026-09-20)
- Capabilities as the homepage lists them (from the website; to be confirmed as approved text): "Funnels, retention and paths in minutes"; "Session replays linked to events"; "EU data residency on every plan"; "Warehouse sync to BigQuery and Snowflake (Business and above)" (source: Homepage, 2026-09-20).
- Migration: for teams "switching from Mixpanel or Amplitude", the homepage offers to "import your historical events in one click with our migration tool" (source: Homepage, 2026-09-20; company claim, not verified).
- Data location: "All plans can store data in the EU (Frankfurt). US region available on request." (source: Security docs, 2026-09-20)
- Data retention: Free 30 days; Growth and Business unlimited; Enterprise configurable (source: Security docs, 2026-09-20).
- Rate limit: 1,000 events per second per project (source: Security docs, 2026-09-20).
- Customer data guidance: Pusula does not require personal data; customers should not send names or e-mail addresses as event properties (source: Security docs, 2026-09-20).
- Approved two-to-three-sentence descriptions per plan for proposals: none in the materials. [[QUESTION Q14: Is the homepage copy approved for proposals and outreach, or is there approved product text?]]
- Pricing model: a monthly plan fee with a number of included events per month and a seat limit; Growth and Business bill extra events per additional million; Enterprise is custom (source: Pricing page, 2026-09-20).
- Plan limits as published: Free 1M events / 3 seats; Growth 5M / 10 seats; Business 25M / 20 seats; Enterprise custom / unlimited seats (source: Pricing page, 2026-09-20).
- Features that set the plan as published: SSO, warehouse sync, and roles and permissions on Business; SAML/SCIM, custom data retention, DPA, dedicated success manager and SLA on Enterprise (source: Pricing page, 2026-09-20).
- When an account is ready for Enterprise: the posting names "usage, seat count or event volume" on Growth or Business as the signals (source: AE job posting, 2026-09-01). [[QUESTION Q8: What exact thresholds make an account a PQL, and where does sales see the list today?]]
- Not stated on the pricing page: the session replay allowance on Business and Enterprise, whether seats can be added beyond a plan's limit, and whether the US region costs extra. [[QUESTION: Session replay allowance above Growth, extra seats, and US region pricing?]]
- Information needed to quote Enterprise: not in the materials (see Q2).

## Price list
_Last updated (last verified): 2026-09-20 · Source: https://pusula.example/pricing, public list price, page captured 2026-09-20 · Effective: no date shown on the page_

| Item | Unit | List price | Note |
| --- | --- | --- | --- |
| Free plan | per month | $0 | 1M included events / month; 3 seats; funnels, retention, 30-day data history. Over the limit, data collection pauses until the next month |
| Growth plan | per month | $49 / month | 5M included events / month; 10 seats; unlimited history, session replay (5k/month) |
| Growth, additional events | per additional 1M events | $8 per additional 1M | Overage billed at the per-million rate at the end of the month |
| Business plan | per month | $499 / month | 25M included events / month; 20 seats; SSO, warehouse sync, roles and permissions, priority support |
| Business, additional events | per additional 1M events | $6 per additional 1M | Overage billed at the per-million rate at the end of the month |
| Enterprise plan | custom | Contact sales | Custom events; unlimited seats; SAML/SCIM, custom data retention, DPA, dedicated success manager, SLA. [[QUESTION Q2: How is Enterprise priced, and with what minimum?]] |

Currency: "$" as printed; the page does not name the currency. [[QUESTION Q9: Is "$" US dollars, and are there prices in other currencies?]]
VAT: "Prices exclude VAT/sales tax." (source: Pricing page, 2026-09-20)
Rule by commitment: "Annual billing: 2 months free on Growth and Business." (source: Pricing page, 2026-09-20). How annual billing is invoiced and whether overage is included: [[QUESTION Q10]]
Programme prices: "Startups under 2 years old and with less than $5M funding: 50% off Growth for the first year."; "Non-profits: contact us." (source: Pricing page, 2026-09-20)
Service day rates: none published. [[QUESTION: Are onboarding, migration or training services sold, and at what rate?]]
Minimums: none printed for Free, Growth or Business; the Enterprise minimum is part of Q2.

Re-check the live pricing page before quoting: this table is the copy captured on 2026-09-20.

## Discounts and approvals
_Last updated: 2026-09-26 · Source: Pricing page (2026-09-20)_
- Published programmes, applied as printed: annual billing "2 months free on Growth and Business"; startups under 2 years old with less than $5M funding "50% off Growth for the first year"; non-profits "contact us" (source: Pricing page, 2026-09-20).
- Discount authority on Enterprise, and who approves above it: not in the materials. [[QUESTION Q3: Up to what discount may the AE go, who approves above that, and who approves non-standard terms?]]
- Whether the startup offer can be combined with annual billing: not stated. [[QUESTION: Does the startup offer stack with annual billing?]]

## Commercial terms and clause library
_Last updated: 2026-09-26 · Source: Pricing page (2026-09-20), Security docs (2026-09-20), AE job posting (2026-09-01)_
- Self-serve plans are priced per month; annual billing is offered on Growth and Business (source: Pricing page, 2026-09-20).
- Overage: "On paid plans, overage is billed at the per-million rate at the end of the month." On Free, "data collection pauses until the next month." (source: Pricing page FAQ, 2026-09-20)
- VAT: "Prices exclude VAT/sales tax." (source: Pricing page, 2026-09-20)
- Data processing: "Pusula acts as a data processor. A Data Processing Agreement is available on Enterprise; other plans accept the online DPA." (source: Security docs, 2026-09-20)
- Enterprise contracts are custom; the posting names "custom contracts" among what larger companies ask for (source: AE job posting, 2026-09-01).
- Enterprise payment term, invoicing frequency, quote validity and minimum contract term: not in the materials. [[QUESTION Q10: What are the standard Enterprise terms?]]
- Exchange-rate clause and tax treatment for customers outside the UK: not in the materials. [[QUESTION Q9]]
- SLA content (uptime, support response): the Enterprise plan lists "SLA" without terms. [[QUESTION Q12: Is there a standard Enterprise DPA and SLA?]]

## Legal entity
_Last updated: 2026-09-26 · Source: Homepage footer (2026-09-20)_
- Name as printed in the website footer: Pusula Analytics Ltd. (source: Homepage, 2026-09-20)
- Offices named in the footer: London, Istanbul (source: Homepage, 2026-09-20).
- Registered address, company number, VAT number, contracting entity for Turkish customers, and the signatory's role: not in the materials. [[QUESTION Q11: Which entity signs, its registered details, and which role signs?]]
- Contact the company publishes: privacy@pusula.example for privacy matters (source: Homepage, 2026-09-20). A sales contact address is not in the materials. [[QUESTION: Which address should proposals give for sales?]]

## Company introduction
_Last updated: 2026-09-26 · Source: Homepage (2026-09-20), Security docs (2026-09-20)_
- Approved introduction text: none in the materials. Until there is one, the homepage copy under "Product and offer" is the starting point, marked as unconfirmed. [[QUESTION Q14: Is there an approved company description?]]
- Partnerships and competencies: none named in the materials.
- Certification: ISO/IEC 27001 certified, certificate valid until 2027-05 (source: Security docs, 2026-09-20).
- SOC 2 Type II: "audit in progress, report expected Q1 2027". Pusula is not SOC 2 certified; do not describe it as such (source: Security docs, 2026-09-20; see Q12).
- GDPR role: Pusula acts as a data processor (source: Security docs, 2026-09-20).

## ICP and personas
_Last updated: 2026-09-26 · Source: AE job posting (2026-09-01), Homepage (2026-09-20), Pricing page (2026-09-20), Kedi Market blog (2026-06-11)_
- Self-serve audience as the company describes it: "product teams, from two-person startups to scale-ups in 40 countries" (source: Homepage, 2026-09-20; company claim).
- Startups are a named target for Growth, through the startup offer (source: Pricing page, 2026-09-20).
- Enterprise target: "mid-market companies (200-2,000 employees)" (source: AE job posting, 2026-09-01).
- What brings larger companies to sales: "security reviews, SSO, custom contracts" (source: AE job posting, 2026-09-01).
- Buying committee: evaluations run "with product, data and security teams" (source: AE job posting, 2026-09-01). Titles, the budget owner and the signer are not in the materials. [[QUESTION: Who usually decides and signs an Enterprise purchase?]]
- Sector: no data. The only two customers in the materials, an online pet-supplies store (Kedi Market) and an anonymous Series B fintech, are anecdotes, below the three-deal threshold for a pattern (source: Kedi Market blog, 2026-06-11; Homepage, 2026-09-20).
- Regions covered by sales: not stated; the AE role is based in London or Istanbul (source: AE job posting, 2026-09-01). [[QUESTION: Which regions does sales cover?]]
- Disqualification criteria: not in the materials. [[QUESTION Q7: Which requests should sales decline or leave on self-serve?]]

## Messaging
_Last updated: 2026-09-26 · Source: Homepage (2026-09-20), Pricing page (2026-09-20), Security docs (2026-09-20), AE job posting (2026-09-01), Kedi Market blog (2026-06-11)_
No messaging framework is in the materials. The rows below map the website copy to the three teams the AE posting names (hypothesis: to be confirmed with marketing and in the first customer conversations). [[QUESTION Q14: Is there an approved messaging framework?]]

| Persona | Pain | Value proposition | Evidence (external: may be used with customers / internal: for us only) |
| --- | --- | --- | --- |
| Product lead, PM or growth team | Not knowing why users drop off; analysis waits on SQL (hypothesis: from homepage copy) | "Funnels, retention and paths in minutes", "No SQL needed" (Homepage) | External: Kedi Market built a checkout funnel in ten minutes and says checkout conversion "tripled"; use "tripled", not "300%", until Q13 is answered. Weak: anonymous "paid for itself in the first month" quote, no figure |
| Data team | Keeping product events in the warehouse; moving history from another tool (hypothesis: from homepage copy) | "Warehouse sync to BigQuery and Snowflake (Business and above)"; historical import from Mixpanel or Amplitude (Homepage) | None yet |
| Security and IT | Security review before rollout, SSO, where data is stored, data processing terms (source: AE job posting lists security reviews and SSO) | EU data residency (Frankfurt) on every plan; SSO on Business; SAML/SCIM and DPA on Enterprise (Homepage, Pricing page, Security docs) | External: ISO/IEC 27001 certificate, valid until 2027-05. SOC 2 Type II is in progress, not certified (Q12) |

## Competitors
_Last updated: 2026-09-26 · Source: Homepage (2026-09-20)_
- Mixpanel: named on the homepage as a tool customers switch from ("Switching from Mixpanel or Amplitude?"), with a one-click import of historical events (source: Homepage, 2026-09-20). Where it is won or lost against: no deal data (0 deals).
- Amplitude: named in the same homepage line (source: Homepage, 2026-09-20). Where it is won or lost against: no deal data (0 deals).
- Other competitors and any win/loss record: not in the materials. [[QUESTION Q6: Which products do we meet in evaluations, and is there a record of won and lost Enterprise deals?]]

## Partner ecosystem
_Last updated: 2026-09-26 · Source: not in the materials_
- [[QUESTION: No partner, reseller or marketplace programme appears in the public materials. Does Pusula have one, and do partners bring or influence deals?]]

## Proof points
_Last updated: 2026-09-26 · Source: Kedi Market blog (2026-06-11), Homepage (2026-09-20), Security docs (2026-09-20)_

| Proof | Type | Measured result | Permission to use | Source |
| --- | --- | --- | --- | --- |
| Kedi Market, an online pet-supplies store on the Business plan | Named customer story published by Pusula; the customer's quote, not independently verified | Checkout funnel built in ten minutes; found 40% of mobile users dropped at the address form; after fixing the form, "our checkout conversion tripled" (co-founder). The headline's "300% increase in conversion" does not match "tripled", which is a 200% increase [[QUESTION Q13: Which figure is correct?]] | Public case study, so the name is public; use in proposals and on calls to be confirmed (Q13) | Kedi Market blog, 2026-06-11 |
| "Pusula paid for itself in the first month." Head of Product, a Series B fintech | Anonymous testimonial; not verified | No figure | Anonymous: keep it anonymous | Homepage, 2026-09-20 |
| "Trusted by 2,000+ product teams, from two-person startups to scale-ups in 40 countries" | Company claim; not verified | Customer count | Public | Homepage, 2026-09-20. The AE posting says "2,000+ customers" [[QUESTION Q13: Does the figure include Free accounts, and which wording may sales use?]] |
| ISO/IEC 27001 | Certification | Certificate valid until 2027-05 | Public | Security docs, 2026-09-20 |

## Tools
_Last updated: 2026-09-26 · Source: not in the materials_
- [[QUESTION: No GTM tool is named in the public materials. Which CRM, billing, product-usage and outreach tools does the team use, who owns each, and how do product-usage signals reach sales? (see Q8)]]

## Data policy
_Last updated: 2026-09-26 · Source: this draft's working rules, pending Q15_
- This draft uses only the five public materials listed under Sources.
- Use of internal materials (CRM exports, contracts, call notes, product-usage data) with Claude: not yet answered. [[QUESTION Q15: May internal materials be used with Claude, under which account, and which data-protection rules apply to GTM data?]]
- Working rules applied in this draft until Q15 is answered: names, e-mail addresses and phone numbers of customer contacts and colleagues stay out, roles only; customer names only from a public case study or written permission; anonymous references stay anonymous.

## Thresholds
_Last updated: 2026-09-26 · Source: adjustable defaults_
- Staleness warning: price list 90 days, other sections 180 days
- Minimum evidence for a competitor or messaging change: 3 independent opportunities or conversations

## Proposal template and delivery
_Last updated: 2026-09-26 · Source: not in the materials_
- [[QUESTION: Is there an Enterprise order form, contract or proposal template, where does it live, and which brand colour, font and logo file should proposals use?]]

## Change log
| Date | Section | Change | Source |
| --- | --- | --- | --- |
| 2026-09-26 | All sections | First draft from five public materials | Homepage, Pricing page, Security docs (captured 2026-09-20); AE job posting (2026-09-01); Kedi Market blog (2026-06-11) |

# Tool stack review: six layers and FRIC

Read this in tool-stack mode. It says where each tool goes, what to ask about it, and how to write the findings.

## The six layers

| Layer | Job in the GTM system | Typical tools (examples, not recommendations) |
| --- | --- | --- |
| 1. Kayıt sistemi (CRM) | The single source of truth for accounts, contacts, opportunities and activities; where everything else lands | Salesforce, HubSpot CRM, Dynamics, Pipedrive |
| 2. Veri | Storage and enrichment: data warehouse and reverse ETL, contact and company data providers, waterfall enrichment | BigQuery, Snowflake, Census, Hightouch; ZoomInfo, Apollo, Lusha, Cognism, Clay (as enrichment) |
| 3. Sinyal | What tells you who to talk to now: intent, website visits, product usage (PQL), job changes, funding, tech changes | 6sense, Bombora, G2 Buyer Intent, Albacross, product analytics events, LinkedIn Sales Navigator alerts |
| 4. Orkestrasyon | Moves data and triggers actions between tools; routing, scoring, if-then logic | Zapier, Make, n8n, Workato, Clay tables, native CRM flows |
| 5. Yürütme | Where the touch happens: sequences, email sending infrastructure, dialer, meetings, call recording, LinkedIn (always a manual step) | Outreach, Salesloft, Lemlist, Smartlead, Apollo sequences, Gong, Chorus, Aircall |
| 6. AI ve ajan | Research, drafting, summarising, agents; runs on top of the others under human approval | Claude, ChatGPT, Copilot, Claygent, Gong AI |

- A tool that spans layers (Apollo: data and sequences; HubSpot: CRM and marketing automation) goes in its main layer, with a note on the second use. Ask which part is actually used; the licence often covers more than the team uses.
- Marketing automation (HubSpot Marketing Hub, Marketo, Pardot) sits in layer 5 for campaigns and layer 3 for engagement scoring. If it keeps its own contact database next to the CRM, that is a system-of-record question, not a detail.
- A spreadsheet or a weekly CSV is also part of the stack. Place it where it does a job ("lead lists live in Google Sheets" is layer 2 or 4) and treat the manual step as a finding.
- An unknown tool is not placed by guessing from its name. Ask what it does here, or look it up and cite the page.

## FRIC

A review heuristic from GTM engineering practice (not a standard; use it to structure questions, not to grade vendors).

| Letter | Question | Typical finding |
| --- | --- | --- |
| F · Focus | Does each tool solve one clear job, and does each job have one clear tool? | Two tools doing the same job (two sequencers, two automation platforms), a tool bought for a job nobody runs |
| R · Redundancy | Do critical jobs have a deliberate fallback? | Deliberate: an ordered waterfall of data providers. Accidental: overlapping licences nobody coordinates. Missing: one provider for all contact data, one mailbox domain for all sending |
| I · Interoperability | Do tools talk through APIs, webhooks or native sync, with the CRM as the landing point? | Manual CSV uploads, copy-paste between tools, two databases that disagree, fields mapped differently in each tool |
| C · Coupling | If one tool breaks, what stops? | A single Zap that routes every lead, a sending domain whose reputation carries all outbound, a person who is the only one who knows a flow |

Overlap versus redundancy: two tools on the same job are an overlap until someone shows the order in which they are used. Ask before calling it waste.

## What each motion expects from the stack

- Sales-led: a clean CRM with enforced stages, one sequencer, enrichment good enough for the ICP's region, call recording. A data warehouse is optional below roughly a few dozen sellers.
- PLG: product usage events reaching the CRM or a PQL score (layer 3), self-serve billing data joined to accounts, routing of product-qualified accounts to sellers.
- Partner-led: partner records and deal registration in the CRM or a PRM, partner-sourced versus partner-influenced tracking, co-sell data from marketplaces or hyperscalers.
A missing piece is a gap only against the motion in the context; say which expectation it misses.

## Writing the findings

- One table: layer, tools, what they are used for here, FRIC notes.
- Then findings, each with: what, why it matters for this motion, evidence (what the user said or showed), and whether it is fact or hypothesis. Keep them to the ones that change a decision.
- No cost or savings figures unless the user gave contract or invoice amounts; "Outreach and Lemlist overlap" is a finding, "you can save $12k" without invoices is invented.
- Recommendations are options with trade-offs and the question that would decide them ("consolidate on one sequencer once the Q4 campaign ends; decide by who uses Lemlist and for what"). Buying, cancelling or changing tools is the user's decision.
- The AI layer always gets the data-policy question: which data may go into it, and under which account.
- When more than one tool can send e-mail, check that unsubscribes and opt-outs (İYS and KVKK in Turkey, GDPR in the EU) reach every sending tool and the CRM; a suppression list kept in one tool only is a compliance finding, not a detail.
- LinkedIn steps stay manual: LinkedIn's user agreement prohibits automated connection requests and messages.
- Close with the questions that would settle the open points (contract end dates, owners, actual usage), and write the result into the context's "Araçlar" section once the user approves it.

## Points people most often get wrong

- Two tools on the same job are an overlap until someone shows the order they are used in (a data-provider waterfall is deliberate redundancy). Ask before calling it waste.
- Manual steps (a weekly CSV, copying between tools) are findings in their own right.
- What a tool is used for, who owns it and how much it is used are facts only when the user said them; otherwise they are hypotheses, in the review and in the context alike. Credit a line to the user only for their own words ("kullanıcı: her pazartesi CSV yükleniyor"), not for what you concluded from them ("elle yükleniyor"), and not for general product knowledge (which tools can send e-mail), which is labelled as such. Calling a tool "the CRM" does not make it the single source of truth; that is a question.
- Give every overlap at least two options, one of which keeps both tools, each with what it costs in effort or risk and the question that decides it.
- Opt-out and privacy rules depend on where the contacts are. Ask the region before naming a law.

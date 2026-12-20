# company-context.md · <Company>

<!--
English version of core/company-context.template.md. The headings below are the English names that
company-context-builder/scripts/context_check.py recognises, so a context written from this file validates with:
    python3 scripts/context_check.py <context.md> --template core/company-context.en.template.md

This file is specific to the company and never enters the portable plugin. It lives in the company's own folder and in
the Claude project's instructions.
The line immediately under each section heading carries the last-updated date and the source; it sits in the text, not
in a comment, so that everyone reading it can see it.
Every information line carries its source: (source: file, page/URL, date). An inference is marked "(hypothesis: ...)"
and an unknown "[[QUESTION: ...]]". A hypothesis line steers questions and angles; it is never told to a buyer as a claim.
For a section the company deliberately does not keep, write a single line under its heading:
**Out of scope (<role or name>, <date>):** <what, and where the information lives>. That is a decision, not a gap; no
question is opened and no staleness warning is given.
Information only some people may see (margin, cost ratio, commission rules, reseller margin) does not go in this file;
it lives in a separate file alongside it, and the relevant section here only names that file.
The optional sections (at the end of the list) are written only when there is material for them; otherwise they do not
count as missing.

Section                                 Turkish heading                        Used most by
Sources                                 Kaynaklar                              All (the documents this file rests on)
GTM motion                              GTM motion                             All
Customer management model               Müşteri yönetim modeli                 KAM
Product and offer                       Ürün ve teklif                         GTM, KAM (proposal-builder)
Price list                              Fiyat listesi                          GTM, KAM (proposal-builder)
Discounts and approvals                 İndirim ve onay                        GTM, KAM (proposal-builder, renewal-negotiation)
Commercial terms and clause library     Ticari şartlar ve madde kütüphanesi    GTM, KAM (proposal-builder)
Legal entity                            Firma bilgileri                        GTM, KAM (proposal-builder)
Company introduction                    Firma tanıtımı                         All
Correspondence and tone                 Yazışma ve ton                         All (biz-writing-kit)
ICP and personas                        ICP ve personalar                      GTM, BDR, KAM
Messaging                               Messaging                              BDR, GTM
Competitors                             Rakipler                               GTM, BDR, KAM
Partner ecosystem                       Partner ekosistemi                     GTM, KAM
Proof points                            Kanıt noktaları                        All
Tools                                   Araçlar                                All
Data policy                             Veri politikası                        All
Thresholds                              Eşikler                                All
Proposal template and delivery          Teklif şablonu ve teslim               proposal-builder
Change log                              Değişiklik günlüğü                     -

Optional sections (after Proposal template and delivery, before Change log):
Sales process and CRM rules             Satış süreci ve CRM kuralları          GTM, BDR, KAM
Sending infrastructure                  Gönderim altyapısı                     BDR
Data providers                          Veri sağlayıcılar                      BDR, GTM
Automation and warehouse                Otomasyon ve veri ambarı               GTM
People and internal links               Kişiler ve iç linkler                  All (internal only)
-->

## Sources
| Document | Date | Author | Which sections |
| --- | --- | --- | --- |
|  |  |  |  |

## GTM motion
_Last updated: YYYY-MM-DD · Source: _
- Motion: sales-led / PLG / partner-led / hybrid (if hybrid, which one per segment)
- The evidence it rests on
- Revenue split by source (direct, partner, self-serve), if known

## Customer management model
_Last updated: YYYY-MM-DD · Source: _
- KAM / CSM / scaled / mixed by segment / no owner yet
- Which customer sits in which model (e.g. "top 20 accounts KAM, the rest scaled")
- Who owns renewal and growth
- Review rhythm: which accounts get a QBR or EBR, how often, and with whom on the customer side

## Product and offer
_Last updated: YYYY-MM-DD · Source: _
- Products and services sold, and the packages
- An approved 2–3 sentence description for each product/service (the proposal's "Solution" section is written from this)
- Pricing model and unit of sale (seat, consumption, project, person-day, outcome-based…)
- Package selection rules (e.g. "above 500 EPS, the Advanced package")
- Units not sold (e.g. "we have no per-endpoint price")
- Information required for a quick quote

## Price list
_Last updated (last verified): YYYY-MM-DD · Source: · In effect:_
Column selection rule (where there is more than one price column):
| Item | Unit | List price | Note |
| --- | --- | --- | --- |
|  |  |  |  |

Currency:
Tax included or excluded:
Price rule by commitment:
Service day rates:
Minimums:

## Discounts and approvals
_Last updated: YYYY-MM-DD · Source: _
- Who can give a discount, up to what percentage (by role)
- Standard commitment discounts
- Who approves non-standard commercial terms (payment terms, payment plan, penalty clauses…)

## Commercial terms and clause library
_Last updated: YYYY-MM-DD · Source: _
The proposal's "Payment Terms" section is built only from these clauses.
- Payment term
- Invoicing frequency and timing
- Tax treatment and rate
- Exchange-rate clause (for prices in foreign currency)
- Proposal validity period
- Minimum contract term
- Conditional clauses
- Who approves the tax treatment for customers abroad

## Legal entity
_Last updated: YYYY-MM-DD · Source: _
- Legal trade name
- Tax office and number
- Address
- Authorised signatory (role and name)
- Sales contact address (a corporate address, not a personal number)

## Company introduction
_Last updated: YYYY-MM-DD · Source: _
A claim that is not here goes into no document that leaves the company.
- Approved introduction text (1–2 paragraphs) and who approved it
- Partnerships and competencies
- Certifications (with their validity dates)

## Correspondence and tone
_Last updated: YYYY-MM-DD · Source: _
- Default language and salutation (e.g. "Hi Ayşe," to an existing customer; "Dear Ms Yılmaz," on first formal contact)
- Closing and signature block (name, title, company, corporate phone or address)
- How brand and product names are written
- Expressions to avoid and promises never to make
- Example messages: 3-5 real messages someone at the company sent that got replies (with their type, such as first touch, follow-up or after a proposal, and their language; customer names and personal details removed or permitted). Skills write drafts to match their length, greeting, closing and the way they ask
- Email footer (confidentiality, data protection, commercial-message opt-out text where required)
- Letterhead, reference numbering and authorised signatory for formal letters

## ICP and personas
_Last updated: YYYY-MM-DD · Source: _
- Target segments (industry, size, region) and the data they rest on
- The buying committee: personas, each one's pain and success measure
- Disqualification criteria

## Messaging
_Last updated: YYYY-MM-DD · Source: _
| Persona | Pain | Value proposition | Evidence (external: can be said to a customer / internal: for us only) |
| --- | --- | --- | --- |
|  |  |  |  |

## Competitors
_Last updated: YYYY-MM-DD · Source: _
- Competitor: where we meet them, where we win and lose, how many data points and their source

## Partner ecosystem
_Last updated: YYYY-MM-DD · Source: _
- Partner type (hyperscaler, manufacturer, ISV, reseller, consultancy), programme tier
- Co-sell and deal registration rules
- Share of revenue sourced through partners, if known

## Proof points
_Last updated: YYYY-MM-DD · Source: _
| Proof | Type | Measured result | Permission to use | Permission scope (market, language, channel) | Source |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

## Tools
_Last updated: YYYY-MM-DD · Source: _
| Layer | Tool | What it is used for | Owner | Note |
| --- | --- | --- | --- | --- |
| System of record (CRM) |  |  |  |  |
| Data (warehouse, data providers) |  |  |  |  |
| Signal |  |  |  |  |
| Orchestration |  |  |  |  |
| Execution (sequences, sending) |  |  |  |  |
| AI and agents |  |  |  |  |

## Data policy
_Last updated: YYYY-MM-DD · Source: _
- Which data may be given to Claude and which may not
- Personal-data rule (KVKK/GDPR), anonymisation
- Under what conditions customer names may be used (reference permission)
- Whether employee names are kept: if so, a line reading "Employee names are kept by decision (<decision maker>, <date>)"; the names appear only in the "People and internal links" section
- Restricted side files (margin, cost, commission): the file name and who may read it

## Thresholds
_Last updated: YYYY-MM-DD · Source: adjustable defaults_
- Staleness warning: price list 90 days, other sections 180 days
- Minimum evidence to change a competitor entry or the messaging: 3 independent opportunities or calls
- GTM targets (KPI, target value, period, owner): written if the company has set them; otherwise left empty, and the reports invent no target
- BDR: hook freshness (company event 90 days, a person's post 60 days), last-contact window 90 days, at most 10 accounts in one run
- KAM: commitment pace within ±5 points is "on pace"; a success plan not updated for 90 days is stale; no contact with the sponsor for 60 days is a "quiet sponsor"; a value entry older than 12 months is re-verified before it is used as a result; a customer source older than 18 months is background only; renewal preparation starts at T-180; a departed champion is contacted no earlier than 30 days into the new role

## Proposal template and delivery
_Last updated: YYYY-MM-DD · Source: _
- Template file and where it lives (without one, proposal-builder's standard structure is used)
- Template markers, where the price table goes, conditional blocks
- File-name pattern, output formats
- Email draft settings (CC, subject, body, signature) and the folder it is saved to
- Where there is no template: brand colour, typeface and logo file

## Sales process and CRM rules
_Last updated: YYYY-MM-DD · Source: _
- Rules for creating leads and opportunities, the qualification framework and its gates (e.g. SPIN, MEDDPICC)
- Opportunity stages, each stage's exit criteria and probability
- Rules for holding and closing, required fields
- BDR → AE handover: when, and with what information

## Sending infrastructure
_Last updated: YYYY-MM-DD · Source: _
- Cold-sending and primary domains, mailboxes and their daily limits
- Sending tools; SPF, DKIM, DMARC status; warm-up
- How opt-outs and commercial-message registry records are handled

## Data providers
_Last updated: YYYY-MM-DD · Source: _
- Licensed and unlicensed providers, and what each is for
- Enrichment order (waterfall), credit budget and its owner

## Automation and warehouse
_Last updated: YYYY-MM-DD · Source: _
- Automations in place: what each does, its owner, how to switch it off and roll it back
- How warehouse and CRM data reaches Claude

## People and internal links
_Last updated: YYYY-MM-DD · Source: _
Internal only. Customer contacts, personal phone numbers and links carrying passwords or credentials never go in here.
- Question → person or role routing (e.g. "for technical scope: the Solution Architect"); names only if the Data policy allows it
- Internal links (wiki, folders, boards) and what each is for
- Internal glossary

## Change log
| Date | Section | Change | Source |
| --- | --- | --- | --- |

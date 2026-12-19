# Signal types

A signal is a dated company event that makes the offer relevant now. Strength depends on the offer; pick the rows that fit and say which you used.

## Strength by kind of offer

S = strong, M = medium, - = rarely relevant.

| Signal | Cloud, infrastructure, data platform | Per-seat software (collaboration, office suites) | Security and managed services | Analytics or PLG product | Consulting and services |
| --- | --- | --- | --- | --- | --- |
| Funding round | S | M | M | S | M |
| Product or game launch, major release | S | - | M | S | M |
| Usage milestone (users, players, customers) | S | M | - | S | - |
| Hiring for roles tied to the offer (read the requirements: the stack or the problem named) | S | S | S | S | S |
| Headcount growth, hiring volume | M | S | M | M | M |
| New leader in the buying role | S | S | S | S | S |
| New site, office, market or region | S | S | M | M | M |
| Partner or platform move (onto a platform we work with) | S | M | S | M | S |
| Tender or RFP with a date | M | M | S | - | S |
| Regulation with a deadline that touches the offer | M | - | S | M | M |
| Technology end-of-support or migration named in a job post or announcement | S | S | S | S | M |
| Acquiring another company (integration work) | M | M | M | M | S |

## Technology stack (offers that replace a tool the buyer already runs)

For an office or collaboration suite, mail, or a security tool, news rarely carries the reason to talk now; the buyer's current stack does. Split it in two.

**Stack state** is what the company runs today. It has no date, so it is never a signal on its own: it sets fit and the angle.

| What | How it is seen | What it tells |
| --- | --- | --- |
| Mail provider | The domain's MX record (and the SPF include) | Which suite runs mail: the incumbent, the offered product already, or a server of their own |
| Tool people work in | Job posts that name it (admin or migration roles), meeting links on the company's own event pages | Which suite is used beyond mail |
| Admin roles | Job posts for administrators of a named suite | The size of the estate and who looks after it |
| Domain verification records | TXT records that name a vendor | A tenant or a trial exists; not proof of use |

How to read it:
- **Already on the offered product:** not a new-logo account. A customer goes to its owner. One served by another partner is a partner-switch account, handled only if the context has that motion; otherwise it is out, with the reason.
- **On the incumbent:** a displacement account. The reason to talk comes from a dated stack event below, never from the record alone.
- **On its own mail server or a small host:** net new; an end-of-support date for that server, once the use is confirmed, is the event.
- **Split (mail on one suite, meetings on another):** a real angle (two bills, two admin consoles), and it still needs a dated event for tier A.

**Stack events** are dated and score like any other signal.

| Signal | Strength | Where it is seen |
| --- | --- | --- |
| Renewal or contract end date for the incumbent | S | CRM, an earlier conversation, a job post, a public tender for licences |
| End-of-support date for a product they are seen to run (their own mail server, an old suite version) | S once the use is confirmed (a job post, their own page); M otherwise | The vendor's page for the date, a company source for the use |
| Job post naming a migration or tenant consolidation | S | The company's careers page, job boards |
| Merger or acquisition that leaves two mail systems or two tenants | M (S for a services offer) | News, the company's announcement |
| The incumbent's price or licence change with an effective date | Segment-wide: an angle for every account on that stack, not a signal for one of them; it never lifts an account's tier | The vendor's own announcement |
| Seat or storage limit reached, known from internal data | S, labelled internal | Product or CRM data |

Lookups the session may not be able to do:
- MX and TXT records need a DNS lookup. When the session cannot make one (the web tools refuse it, the shell has no network), the provider is not guessed from the website, a logo or a footer. The domains go under "Kontrol edilecek / To check" with how to check them (`dig MX domain`, an online MX lookup), and the stack column stays empty.
- A record seen today carries no date: "the MX shows the incumbent" is state, not an event.

## Hold or out

| Signal | Treatment |
| --- | --- |
| Signed with a competitor recently | Hold; note the contract length or renewal timing if the source gives it |
| Acquired by another company | Out or reroute: the decision usually moves to the buyer; say where |
| Layoffs, cost-cutting programme | Hold; revisit after the next public update |
| Public incident still unfolding (breach, outage, recall) | Hold; never an opening while it unfolds. Revisit once the company has closed it publicly |
| Shut down, insolvency | Out |

## Where to look

- The company's own newsroom, blog announcements and careers page.
- News and sector sites (startup news, trade press); for listed companies KAP; for public tenders EKAP.
- App stores (release and update dates) for apps and games.
- Connected data providers (funding, jobs, headcount, technographics) as the context's "Veri sağlayıcılar" lists them.

## Source trust

1. The company's own announcement or page.
2. Independent news.
3. Data aggregators and profile sites: useful to find leads, weak alone; an aggregator-only signal is a single source and keeps the account at B at best.

## Pitfalls

- Same name, different company: check city, sector and size before using a result found by name only.
- Republished or recycled stories: use the date of the original event.
- "© 2026" in a footer, an undated product page or an evergreen blog post is not a dated event.
- A blog post or content campaign is marketing, not a buying signal, unless it announces something.
- Job boards keep expired posts: record the date the post was seen live, not "they are hiring".

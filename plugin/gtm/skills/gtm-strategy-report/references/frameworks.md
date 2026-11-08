# Frameworks

Reusable reasoning for the report. Pull the one a section needs and use it to make a call for this target; do not paste a framework in as a definition. Name the framework and its origin the first time you use it.

This file holds methods, not market numbers. Benchmarks (retention rates, payback periods, conversion rates) are not kept here because they go stale and are rarely sourced well; if a report needs one, research it with a named, dated source and present it as a reference point, not as the company's target.

## Contents
1. PMF archetypes
2. The five-question spine
3. Value metrics and pricing models
4. Bullseye channel scoring
5. Signal-based prospecting (Find, Enrich, Prioritise, Create)
6. Weekly operating cadence and human checks
7. Value quantification

---

## 1. PMF archetypes

Origin: Sequoia Capital, "The Arc Product-Market Fit Framework" (https://sequoiacap.com/article/pmf-framework). The archetype says what winning requires, so name it early and let it drive the motion.

| Archetype | Buyer's relation to the problem | Main obstacle | What the GTM needs |
| --- | --- | --- | --- |
| **Hair on Fire** | Urgent and acute; actively comparing solutions | A crowded, noisy market | Speed, a sharp difference, an aggressive field motion |
| **Hard Fact** | Accepts the problem as the way things are | Inertia and habit | An unexpected approach and a live proof that it is solvable |
| **Future Vision** | Cannot yet imagine the solution | Disbelief | Patience, ecosystem building, the funds to wait for the market |

Consequence: Hair on Fire rewards speed over breadth; Future Vision rewards endurance over urgency. Match resourcing to the archetype. The classification is a judgement: say what evidence it rests on (buyers' words in win-loss, how they found the company, what they compared).

## 2. The five-question spine

Every strategy answers five questions in order; a section that cannot answer its question crisply shows where the strategy has a hole.

1. **Who** buys (ICP and committee)? — Section II
2. **Why** should they care (quantified value)? — Section III
3. **Where** do they spend attention (channels)? — Section IV
4. **How** does a deal close (sales motion)? — Section IV
5. **What** shows it works (KPIs)? — Section VI

## 3. Value metrics and pricing models

Price should track the value the buyer gets and the cost of delivering it. The unit the company sells in is in the context ("Ürün ve teklif"); this table helps judge whether it fits the target and what a change would trade off.

| Metric | Charged on | Tracks delivery cost | Buyer sees the value | Typical fit |
| --- | --- | --- | --- | --- |
| **Seat** | Users | Weakly | Easy to understand; penalises the product when automation reduces users | Collaboration and productivity software |
| **Consumption** | Volume (events, API calls, data, compute) | Well | Spend can feel uncontrollable | Infrastructure, data and developer products |
| **Workflow** | Completed units of work (an analysis, a document, a test) | Moderately; complex units squeeze margin | Clearly | Vertical tools, copilots, packaged services |
| **Outcome** | A result (a resolved incident, a won deal) | Poorly; cost is incurred even when the result is not | Best | Autonomous agents, outsourcing replacements |
| **Managed-service tier** | A service level over a period (monitoring, operations) | Moderately; depends on scope limits | Clearly if the tiers map to risk or scale | MSPs, MSSPs, operations services |
| **Project plus retainer** | Fixed scope, then a monthly or hours-based retainer | Well if scoped tightly | Clearly | Consulting, migration, implementation |

AI features change the cost side: each use has a real compute cost, so a flat price per seat can lose money on heavy users. Where the offer includes AI, say whether the unit protects the margin; do not quote industry margin figures without a source.

Hybrids are common (a platform fee plus consumption; a service tier plus a project). For services, keep the principle, price on value delivered, and translate it into tiers, scope limits and retainers rather than metering.

## 4. Bullseye channel scoring

Origin: Gabriel Weinberg and Justin Mares, *Traction: How Any Startup Can Achieve Explosive Customer Growth* (Portfolio, 2015), which lists nineteen traction channels. Spreading effort thin fails; test a few, then concentrate on the one that works.

1. List candidate channels that could plausibly reach this target (outbound, partners, marketplaces, events, communities, content and search, AI answer engines, PR, product-led loops, referrals).
2. Score each on **ICP fit** (does it reach the committee?), **speed to a signal** (how soon will we know if it works?) and **cost and sustainability** (can it keep working at a cost the deal size carries?). Give the evidence behind each score or label it a hypothesis.
3. Name the **bullseye**: the one primary channel. Keep one or two in a time-boxed test with a stop rule.

**AI answer engines** (ChatGPT, Perplexity, AI search summaries) are a candidate channel when the ICP uses them to compare vendors: documentation, comparison pages and case studies those engines can quote. Whether this ICP does is a question for discovery calls or win-loss, not an assumption; how much buyers rely on them is a market claim that needs a source.

## 5. Signal-based prospecting: Find, Enrich, Prioritise, Create

How "reach the target" runs as a repeatable pipeline rather than manual effort. The steps are tool-agnostic; the tools that run them come from the context's "Araçlar".

- **Find**: watch for signals that make an account ready now: a relevant hire or leadership change, an incumbent's contract or support ending, a regulation with a deadline, growth, a public incident or complaint, a technology change, usage signals in the product (for PLG).
- **Enrich**: add what the seller needs: the committee by role, the current stack, the account's size and sites. Personal data is collected and used only as the data policy and the law allow.
- **Prioritise**: score accounts so the team works the best ones first. A weighted score (for example signal strength, ICP fit, access through a partner or customer) is a setting the team tunes against won deals, not a formula to trust on day one; start simple and write the weights down.
- **Create**: draft outreach that ties one real signal to one offer and one proof point, in the company's tone. A person reviews and sends; LinkedIn steps stay manual; commercial messages follow the consent rules (İYS and 6563 in Turkey, GDPR and PECR in the EU and UK).

## 6. Weekly operating cadence and human checks

A default rhythm for running the engine; adjust days to the team.

- **Build** (start of week): refresh target lists and signals.
- **Run** (middle): enrich and score; draft outreach; a person reviews drafts before anything is sent.
- **Send**: approved messages go out, in volumes that protect the sending domain.
- **Fix** (end of week): compare replies and meetings with scores and messages; change what did not work.

**Human checks** keep automation honest:
- *Shadow check*: would the best seller agree with the "qualified" call on a sample of accounts?
- *Rewrite rate*: if reviewers rewrite a large share of drafted messages, the prompts or data are failing and need work before volume goes up. The threshold is an operating guardrail, not a KPI target: put it in the plan as a setting the team confirms (a starting default of 20% is reasonable; record the team's own in "Eşikler"), never in the KPI dashboard's target column.
- High-risk items (a named-account executive, a regulated customer, anything touching price) go to a person before they move.
- Every automation can be switched off and its changes rolled back.

## 7. Value quantification

The spine of Section III. Before-and-after for the buyer, in their units:

- **Time**: hours per task or per week × number of people × loaded cost.
- **Risk**: likelihood × impact of the event the offer reduces (incidents, outages, fines), with the source for each input.
- **Revenue**: conversion, retention or speed improvements × the revenue they apply to.
- **Cost avoided**: licences, hardware, maintenance or headcount the offer replaces.

Use the company's measured results (proof points) where they exist and say which customer situation they come from. Where they do not, present the model with the inputs to fill in, and say which inputs the buyer must supply; a model is not a result and is never written as one.

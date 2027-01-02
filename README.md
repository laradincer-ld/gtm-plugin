# gtm-plugin

Portable go-to-market skills for GTM, BDR and KAM work, packaged as one Claude plugin, `gtm`, with the three roles as skill families.
The skills hold the method only. Company facts live in a separate `company-context.md` that never enters this repository.

**Who it is for:** go-to-market managers, BDRs, account managers and partner managers, especially in B2B tech and cloud services, who want Claude to do the repeatable parts of the job (account research, call sheets, proposals, strategy decks, partner and customer QBRs, renewals) the same way at any company.

**How it works:** you build one `company-context.md` for your company (offer, prices, ICP, personas, competitors, partners, proof points, discount rules). Every skill reads it. When you change jobs, the skills stay the same and only the context file is rebuilt. Each skill keeps evidence apart from hypothesis, cites a source and date for every fact, and drafts only: it never sends, adds recipients, writes to a CRM or decides price, discount or terms.

Skills are written in English and work in Turkish and English.

## Skills

| Skill | What it does |
| --- | --- |
| company-context-builder | Builds and refreshes the company-context file every other skill reads |
| gtm-strategy-report | GTM strategy report (.docx) and companion deck (.pptx) |
| campaign-builder | One pipeline campaign: a plan tested against the accounts, rates and people there are, a cleaned target list, the texts with every claim checked, and a retro |
| event-playbook | A fair, an own evening or a webinar from six weeks before until the last contact has an owner: goal in conversations, calendar, people on the stand, capture card, and the sorting of contacts with first messages |
| abm-account-play | One target account: go now or wait, why now, the way in, who hears what and when, and the next move after they react |
| discovery-kit | Discovery prep (sourced hypotheses, question tree, guardrails) and a post-call scorecard on the buyer's own words |
| demo-script | A demo built on what the buyer said: run sheet to present from, short version, readiness list; and what to do after it |
| business-case-roi | TCO and ROI model with three cases, payback and sensitivity, plus a one-page summary for the buyer's CFO; every figure from a script |
| deal-desk | Discount scenarios with the real discount and margin, the approval note for whoever decides, and outcome-based deals |
| proposal-builder | Priced commercial proposals from the context's price list and clause library |
| rfp-response | Tender, RFP or security questionnaire: bid or not, answers with their proof written into the customer's own file, open ones with an owner, and a library for the next time |
| biz-writing-kit | Turkish and English business writing |
| signal-radar | Scans a long account list for dated buying signals, ranks it and hands the top batch to hook-research; for suites that replace an incumbent tool, it also reads the buyer's current stack (MX record, renewal dates) |
| hook-research | Pre-outreach account research: dated hooks, pain hypothesis, send / verify / hold |
| cadence-designer | Multi-touch outreach cadences: a reason for every step, drafts in the sender's voice, exit rules, holidays and time zones, daily load; runs a cadence day by day without a sequencing tool (a Google Sheets tracker, recipient-less drafts, call and LinkedIn tasks, replies checked); reviews step-level results on the right base |
| deliverability-guard | Can our mail arrive? Reads SPF, DKIM, DMARC and one received mail, writes the change for IT, plans the pace, and finds the cause when mails bounce or answers stop |
| reply-handler | The replies outreach brings in: sorted, the plan stopped or moved first, a short answer drafted; and a come-back list for everybody who said "not now" |
| cold-call-kit | What to say on a cold call to one kind of buyer: a one-page card, ten objections with a point to let go, switchboard and voicemail; and what to change after real calls |
| call-block-sheet | Calling-block sheet before the block, outcome record after it |
| outreach-analytics | The week in outreach on one page: who waits for us, what came back, better or worse on a fair base, three things to do; and what works by persona, message or channel |
| capacity-math | What does this goal take, and what can this team bring? People, meetings and time from a goal backwards, hires by starting month, and after some months where the gap comes from |
| roleplay-sparring | Sales role-play: scenario cards with a hidden buyer sheet, live practice with Claude as the buyer, scored debriefs |
| bdr-coaching | What should this BDR change next, and how does a new one start? Feedback on real calls and mails with one thing to change, a 30-day start plan with gates, and a test from the company's own rules |
| enablement-kit | Material other people sell with: a one-page talk track and the half hour to learn it, a start plan for a new seller or account manager, a partner's page with nothing internal |
| meeting-handoff | Hand-off note from BDR to AE (said vs assumed, promises to correct), acceptance check, no-show messages; account hand-off from AE to account manager after the signature |
| partner-co-sell | Joint campaign plan and partner QBR (internal and partner-facing versions), deal registration check |
| gtm-analytics | Win/loss and pipeline analytics from a CRM export: rates with their sample size and interval, the ICP tested as a rule, velocity and stale deals, attribution under four models side by side, CAC and payback only from given figures |
| data-hygiene | Which CRM records are the same company or person, and is this new list already in there? Duplicates with reasons, merges prepared, lists checked before import, and where the duplicates come from |
| automation-spec | An idea for an automation as a page somebody can build from and stop: who is left out, where a person decides, what happens twice or on a failure, the rules tried on past records; and a check of one that runs already |
| customer-strategy-decoder | A customer's priorities, KPIs and budget cycle from their own public material, mapped to the offer, with questions to validate |
| value-ledger | Success plan and a running record of delivered value, each entry verified, customer-stated or estimated |
| joint-business-plan | The plan an existing customer owns with us: goals in its words, initiatives with owners on both sides, a growth filter, agreed versions from session notes and a quarterly check |
| qbr-ebr-builder | QBR or EBR deck on five questions, internal prep page and meeting drafts; every figure from a script |
| champion-tracker | Relationship plan when a key person changes; a departed champion as a warm lead from public facts only |
| exec-sponsor-program | Which of our executives looks after which customer and why, a one-page briefing before the talk, promises and a message after it |
| escalation-handler | Something went wrong at a customer: what is known, the first message within the hour, the report afterwards; and a rescue plan for a customer about to leave |
| renewal-negotiation | Renewal calendar, both sides' alternatives, a concession ladder with approvers, internal plan and customer note |
| vendor-onboarding-pack | A customer's supplier registration in one round: papers by state and age, form fields from registered facts, what needs somebody's yes, the covering message |

## Install

Claude Code, from this repository (it is its own plugin marketplace):

```
claude plugin marketplace add laradincer-ld/gtm-plugin
claude plugin install gtm@lara-gtm
```

Later versions: `claude plugin marketplace update lara-gtm`, then `claude plugin update gtm@lara-gtm`. If you installed the short-lived `kam` plugin (December 2026), uninstall it: its skills are now in `gtm`.

Claude apps without the plugin command: upload `out/gtm.plugin` (built with `python3 core/build.py`), or a single `out/skills/<skill>.skill`.

## Example

`faz1-bitis-testi/` is an end-to-end run on Kıyı Bulut, a fictional cloud-office reseller, pitching Ege Market Zinciri, a fictional retail chain:

- **Input:** the company context, a price list, a Word proposal template and a meeting note (`faz1-bitis-testi/girdi/`).
- **Output:** a priced proposal as Word and PDF, plus an account plan and an executive deck (`faz1-bitis-testi/cikti/`).

Start with "Yeni işe başladım, şirketin materyalleri ekte. Context'i kur." and the company-context-builder skill takes it from there.

`faz2-bitis-testi/` runs the BDR chain on Poyraz Veri, a fictional backup provider, over a list of 14 Trakya accounts: signal-radar → hook-research → cadence-designer (design, then two daily runs on a Google Sheets tracker) → roleplay-sparring → meeting-handoff. Inputs are in `girdi/`, each step's output in `cikti/`, the grading notes in `puanlama-notlari.md` and the summary in `rapor.md`.

`faz3-bitis-testi/` runs the KAM chain on Defne Lojistik, a fictional logistics customer of the fictional cloud partner Karayel Bulut: customer-strategy-decoder → value-ledger → qbr-ebr-builder → champion-tracker → renewal-negotiation, each step reading the one before. The summary is in `rapor.md`, the run's own notes in `zincir-notlari.md`, and the two steps re-run after the fixes in `duzeltme-sonrasi/`.

`faz5-bitis-testi/` follows one fictional customer, Dorukan Asansör, through all six hand-overs (GTM → BDR → AE → KAM → BDR and GTM → GTM). Six agents played the roles, each with only its own notes and the file handed to it; the 18 expectations were written before the run and 16 passed. The summary is in `rapor.md`, the hand-over run again after the fixes in `ikinci-tur/`.

## Layout

```
<skill>/SKILL.md, references/, scripts/   skill source
<skill>/evals/                            test scenarios on fictional companies (never packaged)
<skill>-workspace/                        test iterations: eval metadata and benchmark summaries
core/build.py                             checks and packages everything, writes the marketplace file
plugin/gtm/                               the built plugin, committed so the repository can be installed from
.claude-plugin/marketplace.json           marketplace entry for plugin/gtm
core/plugins.json                         plugin version, description and skill list
core/skill-template.md                    checklist for writing a new skill
core/company-context.template.md          canonical context template (Turkish), synced into every skill
core/company-context.en.template.md       English context template, same sections; not synced by the build
faz1-bitis-testi/                         end-to-end test on the fictional Kıyı Bulut
faz2-bitis-testi/                         BDR chain test on the fictional Poyraz Veri
faz3-bitis-testi/                         KAM chain test on the fictional Defne Lojistik
faz5-bitis-testi/                         six hand-overs on one fictional customer, graded by a referee
demo/                                     portfolio page built from that run (Turkish and English)
```

## Build

```
python3 core/build.py --check   # checks only
python3 core/build.py           # checks, then refreshes plugin/gtm, writes out/gtm.plugin, out/skills/<skill>.skill and the marketplace file
```

Run the full build before every commit that changes a skill; `--check` fails if plugin/gtm is older than the sources.
The build stops on: a description over its limit, a name that does not match its folder, a word from `core/forbidden.txt`, real contact data, or a failing self-test.
`core/forbidden.txt` lists employer terms and stays on the local machine; create it before building.

## Rules

- No employer data in this repository: no price lists, templates, customer names, e-mails or internal texts.
- Test companies (Nirengi, Pusula, Kıyı Bulut, Poyraz Veri, Karayel Bulut, Defne Lojistik and the others in `evals/`) are fictional.
- Skills draft; they never send, add recipients, change a CRM or decide price, discount or terms.
- Every skill finds the company context the same way (a file attached or named, a `company-context.md` in the project's files or instructions, or an installed `<company>-context` skill) and says which one it used.
- One length rule for every skill: a chat reply of at most about 250 words, a document that opens with one summary of at most about 250 words, a one-page output under about 600 words. The build checks that the rule is the same in every skill.

## License

MIT, see [LICENSE](LICENSE).

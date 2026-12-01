# gtm-plugin

Portable go-to-market skills for GTM, BDR and KAM work, packaged as one Claude plugin (`gtm`).
The skills hold the method only. Company facts live in a separate `company-context.md` that never enters this repository.

## Skills

| Skill | What it does |
| --- | --- |
| company-context-builder | Builds and refreshes the company-context file every other skill reads |
| gtm-strategy-report | GTM strategy report (.docx) and companion deck (.pptx) |
| proposal-builder | Priced commercial proposals from the context's price list and clause library |
| biz-writing-kit | Turkish and English business writing |
| signal-radar | Scans a long account list for dated buying signals, ranks it and hands the top batch to hook-research |
| hook-research | Pre-outreach account research: dated hooks, pain hypothesis, send / verify / hold |
| call-block-sheet | Calling-block sheet before the block, outcome record after it |
| roleplay-sparring | Sales role-play: scenario cards with a hidden buyer sheet, live practice with Claude as the buyer, scored debriefs |
| meeting-handoff | Hand-off note from BDR to AE (said vs assumed, promises to correct), acceptance check, no-show messages |
| partner-co-sell | Joint campaign plan and partner QBR (internal and partner-facing versions), deal registration check |

## Install

Claude Code, from this repository (it is its own plugin marketplace):

```
claude plugin marketplace add laradincer-ld/gtm-plugin
claude plugin install gtm@lara-gtm
```

Later versions: `claude plugin marketplace update lara-gtm`, then `claude plugin update gtm@lara-gtm`.
The repository is private, so git on that machine must be signed in to GitHub (for example with `gh auth login`).

Claude apps without the plugin command: upload `out/gtm.plugin` (built with `python3 core/build.py`), or a single `out/skills/<skill>.skill`.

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
core/company-context.template.md          canonical context template, synced into every skill
faz1-bitis-testi/                         end-to-end test on the fictional Kıyı Bulut
assistant/                                a Telegram assistant that runs these skills (see assistant/README.md)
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
- Test companies (Nirengi, Pusula, Kıyı Bulut) are fictional.
- Skills draft; they never send, add recipients, change a CRM or decide price, discount or terms.

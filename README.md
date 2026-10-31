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
| hook-research | Pre-outreach account research: dated hooks, pain hypothesis, send / verify / hold |
| call-block-sheet | Calling-block sheet before the block, outcome record after it |
| partner-co-sell | Joint campaign plan and partner QBR, each with an internal and a partner-facing version |

## Layout

```
<skill>/SKILL.md, references/, scripts/   skill source
<skill>/evals/                            test scenarios on fictional companies (never packaged)
<skill>-workspace/                        test iterations: eval metadata and benchmark summaries
core/build.py                             checks and packages everything
core/plugins.json                         plugin version, description and skill list
core/skill-template.md                    checklist for writing a new skill
core/company-context.template.md          canonical context template, synced into every skill
faz1-bitis-testi/                         end-to-end test on the fictional Kıyı Bulut
```

## Build

```
python3 core/build.py --check   # checks only
python3 core/build.py           # checks, then writes out/gtm.plugin and out/skills/<skill>.skill
```

The build stops on: a description over its limit, a name that does not match its folder, a word from `core/forbidden.txt`, real contact data, or a failing self-test.
`core/forbidden.txt` lists employer terms and stays on the local machine; create it before building.

## Rules

- No employer data in this repository: no price lists, templates, customer names, e-mails or internal texts.
- Test companies (Nirengi, Pusula, Kıyı Bulut) are fictional.
- Skills draft; they never send, add recipients, change a CRM or decide price, discount or terms.

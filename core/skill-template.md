# Skill template

Drawn from the skills that work in this family (company-context-builder, proposal-builder, biz-writing-kit, gtm-strategy-report). Use it when writing a new skill for the gtm plugin (GTM, BDR or KAM family); it is a checklist, not text to copy.

## Files

```
<skill-name>/
├── SKILL.md                              under ~3,000 words; details go to references/
├── references/
│   ├── company-context.template.md       synced copy of core/company-context.template.md (the build script keeps it equal)
│   └── <method>.md                       frameworks, patterns, formats; read at the step that needs them
├── scripts/                              only for deterministic work: calculations, checks, document filling
└── evals/                                evals.json and files/; never packaged
```

## Frontmatter

- `name`: kebab-case, the folder name.
- `description`: at most 1,024 characters (aim for 850-950), no angle brackets. Three parts: what it produces from what; "Use it when ..." with the phrases people actually say, in Turkish and English; "Not for ..." naming the neighbouring skill for each excluded job (sales:, zoominfo:, apollo:, marketing: or a sibling in this family).

## Body, in this order

1. **Title and why.** Two or three sentences: what goes wrong in this job when done badly, and what the skill prevents.
2. **Authority level** (1 read, 2 draft or recommend, 3 act with approval, 4 act and report, 5 human decision). State what the skill never does: send, add recipients, change a CRM, decide price, discount, terms or commitments. Level 5 is never automated; where one is needed the output says `[[KARAR: ... · sahibi: <rol>]]`.
3. **Method line.** "The method is plain markdown", then each reference file and when to read it.
4. **What comes from company-context.** A table: section → what it is used for. Then: what to do without a context (ask at most a few questions, or leave visible placeholders), what to do with a stale section, a section marked out of scope, a restricted side file.
5. **Steps.** Numbered; each step makes a decision or produces something. Ask only what would change the result; when the user is not there, take the most reasonable reading, label it, and list the question.
6. **Check before delivering.** A short list the output is held against.
7. **Deliver.** Files and format (an artifact type where the environment has one, a file format when asked), a reply of two or three lines, follow-ups that name sibling skills.

## Rules every skill carries

- Facts come from the context, the user or a dated source. Labels: `(kaynak: ...)`, `(hesaplama: ...)`, `(dış kaynak: ...)`, `(hipotez: ... · doğrulama: ...)`, `(doğrulanacak: ...)`, `[[SORU Sx]]`; English equivalents in English outputs.
- A finding covers only the data it rests on; the context's threshold (default 3) makes a pattern.
- No invented benchmarks, market figures or KPI targets. Thresholds and guardrails are settings in "Eşikler".
- Proof only with its permission status; an anonymous reference stays anonymous.
- Roles, not names; no contact details of customers' people; customer names only with permission.
- Drafts only: nothing is sent, no recipients are added, LinkedIn steps are manual, every automation can be switched off and rolled back.
- Commercial messages and personal data follow the company's policy and the law that applies (İYS, 6563 and KVKK in Turkey; GDPR and ePrivacy/PECR in the EU and UK); without a policy, say it must be checked.
- Tools only as "Araçlar" lists them; otherwise describe the step generically and ask.
- Turkish and English, each written natively.
- Internal evidence never goes into anything a partner or customer sees.

## Testing

- `evals/evals.json`: about three scenarios over the test companies (Nirengi sales-led with partners, Pusula PLG in English, Kıyı Bulut reseller), 8-11 assertions each, aimed at what could go wrong rather than at structure.
- Runs with the skill and without it on the same prompt; hide `eval_metadata.json` while runs are going and tell runs to open only their inputs.
- Independent graders following skill-creator's grader; a review page; at least one iteration after the first grading; notes in benchmark.json.
- Package only through `core/build.py`.
- A skill counts as done after one real use, not after tests.

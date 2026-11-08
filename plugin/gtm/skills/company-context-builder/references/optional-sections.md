# Optional sections, out-of-scope sections, restricted files, names

These rules come from using the builder on a real company's context: the template's core sections cover what every GTM skill reads, but a sales team also runs on rules and set-up the core sections have no place for.

## Optional sections

Write one only when the materials or the user cover it. A missing optional section is not a gap: no question, no "yok" in the check. They sit after "Teklif şablonu ve teslim", before the change log.

| Section | English heading | What goes in | Mostly read by |
| --- | --- | --- | --- |
| Satış süreci ve CRM kuralları | Sales process and CRM rules | When a lead or opportunity is opened; the qualification framework and its gates (SPIN, MEDDPICC...); opportunity stages with exit criteria and probability; hold and close rules; mandatory fields; the BDR → AE hand-off | GTM, BDR, KAM |
| Gönderim altyapısı | Sending infrastructure | Cold and main sending domains, mailboxes and daily limits, sending tools, SPF/DKIM/DMARC status, warm-up, how opt-outs and İYS are handled | BDR |
| Veri sağlayıcılar | Data providers | Licensed and unlicensed providers and what each is used for, the enrichment order (waterfall), the credit budget and its owner | BDR, GTM |
| Otomasyon ve veri ambarı | Automation and warehouse | Running automations: what each does, its owner, how it is switched off and rolled back; the warehouse; how CRM data reaches Claude | GTM |
| Kişiler ve iç linkler | People and internal links | Question → person or role routing ("technical scoping: Solutions Architect"), internal links (wiki, folders, dashboards) and what they are for, the internal glossary | All, internal only |

"Araçlar" stays the inventory, one row per tool. The optional sections hold the rules and set-up behind it; do not repeat the inventory there.

Same rules as every section: a date and source line under the heading, a source on each fact, hypotheses labelled. Configuration details that are secrets (API keys, passwords, tokens, login links) never go in.

## Out of scope

A section the company deliberately does not keep in the context is a decision, not a gap. Under its heading, one line:

`**Kapsam dışı (<rol ya da ad>, <tarih>):** <what, and where the information lives instead>`
`**Out of scope (<role or name>, <date>):** <what, and where it lives instead>`

Then no question is raised for it, the check shows it as "kapsam dışı" without a staleness warning, and the summary reports it among the decisions. Only the user or the section's owner marks a section out of scope; never mark one because the materials happen to be missing. Skills that need the section follow the line to where the information lives (a proposal template's fixed text, a legal document) and do not fill it themselves.

## Restricted side files

Some information only certain people may see: margins, cost rates, commission rules, partner margins. Every skill reads the context, including the ones that write outreach, so this information does not go into it. Keep it in a separate file next to the context (for example `maliyet-oranlari.md`) whose first lines say who may read it and which skills may use it. The context's related section names the file and nothing else. A skill opens a restricted file only if its header names that skill or the user hands it over for the task.

The header states a rule; it does not enforce one. If the file sits in a shared Claude project or folder, anyone with access can read it, so keep it where only the named readers have access.

## Employee names

By default the context holds roles, not people. When the company decides that routing needs names ("technical scoping: ask Ayşe Demir"), employee names may go into "Kişiler ve iç linkler" and nowhere else, with work contact details only (work e-mail, no personal phone). Record the decision in "Veri politikası":

`Çalışan adları bilerek tutuluyor (<karar veren>, <tarih>)` / `Employee names kept on purpose (<who decided>, <date>)`

With that line, the check lists work e-mails in the people section as kept by decision rather than as personal-data suspects; phone numbers and e-mails elsewhere are still flagged. Customer contacts stay out in every case. When the context is shared outside the company (with a partner, a consultant), the people section is removed first.

## Several price columns

When the source gives more than one price per item (Flex and Commit, monthly and annual billing), write the columns side by side as the source prints them, with the rule that picks the column on the line right above the table ("Sütun seçim kuralı: taahhüt yoksa Flex, 1 veya 3 yıl taahhütte Commit"). One table per currency.

## Changing one threshold

To change a single limit, change only its number and keep a wording the check reads: `fiyat listesi 30 gün`, `diğer bölümler 180 gün`, `price list 30 days`, `other sections 180 days`. Write who decided it on the section's source line.

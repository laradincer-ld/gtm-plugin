# Document layout

How proposal-builder lays out and builds the proposal document. Read before Step 5.

**Structure.** Every proposal uses the same order, so a customer who has read one knows where to find the price in the next:

| # | Section (TR / EN) | Content |
| --- | --- | --- |
| - | **Kapak / Cover** | Title, customer, date, version, validity date; at the bottom the legal entity block (name, tax office and number, address, sales contact) |
| - | **İçindekiler / Table of Contents** | Sections 1-6 with page numbers |
| 1 | **Özet / Executive Summary** | One or two paragraphs: the customer's goal in their words, what is proposed, the headline figures from the engine (first-year total, or per option), validity. For a revision, add a short table of what changed |
| 2 | **Firmamızın Tanıtımı / About Us** | Only the context's approved intro text, partnerships, certifications and permitted references. If the context has no introduction, ask for one or leave a placeholder; do not write one. Fixed company text in the template does not overrule the approved intro: where the two differ and the context has not recorded which one the company keeps, show the differences in the approval summary and ask |
| 3 | **Kapsam / Scope** | Our understanding of the need; in scope (each item tied to a need); out of scope; assumptions and customer responsibilities |
| 4 | **Çözüm / Solution** | How each scope item is delivered, from the context's approved product and service descriptions; why a tier or package was chosen; timeline or milestones when there is delivery work |
| 5 | **Fiyatlandırma / Pricing** | The engine tables (one per option), services, optional items, then VAT and currency wording |
| 6 | **Ödeme Koşulları / Payment Terms** | Payment term, invoicing, validity, minimum term and the conditional clauses for the chosen options, all from the clause library |

**Free months and later starts** (`free_months`, `from_year`, `to_year` in the config, often from a deal-desk scenario). The customer sees them as what they are: a line under the price table names the unbilled months and when billing starts ("İlk 2 ay ücretsizdir; faturalama 1 Nisan 2027'de başlar"), a line that starts in year two says so in its own row, and a price that changes after year one is shown for each year. The year totals from the engine already include them; the approver shown in the approval summary is the one for the effective discount.

Number sections 1-6 as headings (Heading 1 style, so Word users can also build their own TOC). A quick quote uses the same order; Scope and Solution are simply shorter. **Next steps do not go in the document:** they belong in the cover email (step 7), where the customer acts on them and where they can change without reissuing the proposal.

**Table of contents.** Write each TOC line as the heading text, a right-aligned tab with dot leader, and `{{PAGE}}` in its own text run. After converting to PDF, run `docx_fill.py --fix-toc file.docx file.pdf` (it reads the page of each heading from the PDF), then convert again. LibreOffice does not refresh Word TOC fields, which is why the numbers are written this way.

**With a company template (preferred).** Companies send their own branded proposal; fill it, never restyle it, and keep its structure even if it differs from the table above (the table is the recommended structure when a template is being built). Use `scripts/docx_fill.py`:
0. A template that has so far been filled by hand (literal words like "Müşteri Adı", a sample table, typed page numbers) is onboarded once before its first use: follow `references/template-onboarding.md` with the user, save the marked copy next to the original and record its markers in the context. Do not onboard silently in the middle of a proposal.
1. Check that the template contains every marker the context lists before filling; if one is missing, stop and say which.
2. Fill markers, remove or keep conditional blocks (e.g. the services block when there are no services), and build one price table per option by cloning the template's sample table. Label a single option "Lisans: <term>" and several "Opsiyon 1: ...", "Opsiyon 2: ..." unless the context says otherwise.
3. The script reports leftover markers; apart from `{{PAGE}}` before the TOC fix, the list must be empty before the file can go out.
4. Convert to PDF (`soffice --headless --convert-to pdf`), fix the TOC, convert again.

**Without a template.** Write a spec and run `node scripts/build_proposal.js spec.json out.docx`: cover on its own page, TOC on its own page, then sections 1-6 on A4. Take brand colour, font and logo from the context's template section when given; otherwise the neutral default is fine. Then convert, fix the TOC and convert again as above.

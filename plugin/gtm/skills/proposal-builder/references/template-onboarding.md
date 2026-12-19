# Onboarding a company's Word template

Most companies already have a proposal template that people fill by hand: the customer name typed over "Müşteri Adı", a sample price table overwritten each time, page numbers in the table of contents typed or left stale. `docx_fill.py` needs markers instead. Convert the template once, with the user, and reuse the marked copy for every proposal.

The template and the marked copy belong to the company. Store them next to the company context, never inside this skill or plugin.

## 1. Get the file

A `.docx`. A Google Docs template is downloaded as Word first (File → Download → .docx). Work on a copy; the original stays untouched so the user can compare.

## 2. Look at its structure

```
python3 scripts/template_onboard.py --inspect template.docx
```

prints a numbered outline: paragraphs with their style, tables with their first row, content controls (including a Word table of contents) and header/footer text. From it, list with the user:

- every place the customer name appears, and where it needs the Turkish possessive ("... ihtiyaçlarını" after the name)
- dates: proposal date, validity date, month and year in the header or footer, including a separate first-page header or footer (`--inspect` says when the first page has its own; a forgotten "Sep 2022" there is the usual miss)
- the price table: which paragraph precedes the sample table, how many rows it has
- optional parts, such as a services or migration table that only some proposals carry (`wrap_block`), a single paragraph that only some proposals carry (`optional_paragraph`), or one sentence inside a paragraph (`replace_text` to a marker, filled with the sentence or an empty string)
- fixed company text ("About us", founding year, number of countries or employees): compare it with the approved intro in the context and show the user every difference; the company decides whether the template text becomes a marker filled from the context or stays, and that decision goes into the context
- clause paragraphs (validity, payment, VAT) that should come from the clause library
- text sections that change per customer (summary, scope, solution)
- the table of contents: a Word TOC field, or typed lines
- blank lines used as page breaks (common in Google Docs exports)

## 3. Write the map

`map.json` (format in the header of `template_onboard.py`) says what becomes which marker. Use one set of marker names across the company, for example:

| Marker | Content |
| --- | --- |
| `{{MUSTERI}}` / `{{MUSTERI_IN}}` | Customer name / possessive form |
| `{{TARIH}}`, `{{GECERLILIK}}`, `{{AY_YIL}}` | Proposal date, validity date, month and year |
| `{{OZET}}`, `{{KAPSAM}}`, `{{COZUM}}` | Per-customer text; a list value gives one paragraph per item |
| `{{KOSULLAR}}` | Clauses assembled from the clause library |
| `{{PRICE_TABLE}}` | Paragraph directly before the sample table (header, data, total rows) |
| `{{#HIZMET}} ... {{/HIZMET}}` | Optional block, removed when there are no services |
| `{{PAGE}}` | TOC page numbers, filled after conversion by `docx_fill.py --fix-toc` |

Regex rules run before plain text rules, so put the specific cases there: a customer name that needs the possessive ("..., Müşteri Adı ihtiyaçlarını" → `{{MUSTERI_IN}}`), then let a plain rule replace the remaining name. Cells of a fixed table (a services row) are marked with `set_table_cells`.

## 4. Mark and check

```
python3 scripts/template_onboard.py --mark template.docx map.json template-marked.docx
python3 scripts/template_onboard.py --inspect template-marked.docx
```

The first command reports what each rule changed. Anything under `not_applied` did not match: fix the map, or mark that spot in Word by hand. Page-break entries report how many paragraphs they hit; anything other than 1 needs a look (a short heading like "Ekip" can also start a body paragraph, which is why entries match the whole paragraph unless they end in `*`). Then read the outline again: each marker where it should be, the sample price table with exactly three rows (`"trim_price_table": true` trims it), block markers each in their own paragraph.

## 5. Test fill

Fill the marked copy with sample values (`docx_fill.py template-marked.docx fill.json test.docx`), convert to PDF, fix the TOC, convert again and look at every page next to an old proposal made by hand from the same template. Check: fonts and colours unchanged, price table styled like the original, no page that starts with blank space, header and footer dated, no leftover markers.

## 6. Record it in the company context

Under "Teklif şablonu ve teslim": where the marked template lives, its markers and blocks, how options are labelled, the file naming pattern. From then on every proposal starts at step 1 of the template path in SKILL.md.

## Things that go wrong

- **Pictures anchored in text.** Decorative shapes often hang on a title paragraph. Rewriting that paragraph drops them, so markers are replaced inside their own text run wherever possible, which keeps the shape, tabs and mixed formatting. Compare the cover of the test fill with the original.
- **TOC numbers that do not show.** Google Docs exports put the TOC's right tab stop beyond the margin; LibreOffice then hides the numbers. `"toc_tab_stop": "auto"` moves it inside the text width with dot leaders, and `"toc_normalize": true` repairs lines like "4.4Title" or spaces used instead of a tab.
- **Wide price tables.** With eight or more columns, or long totals, numbers break over two lines. Give that table `"compact"` in fill.json and let the total label span the text columns (`"total_label_span"`); record the rule in the context so every proposal applies it the same way. Price tables are kept within the text width automatically; compact text does not go below 8 pt (`"font": 16`).
- **Text split across runs.** Word often stores "Müşteri Adı" as several runs. The script replaces within a run where it can and otherwise rewrites the paragraph with the first run's formatting, so mixed formatting inside that one paragraph can flatten. Check those paragraphs in the test fill.
- **Word TOC fields.** LibreOffice does not refresh them, which is why their page numbers become `{{PAGE}}`. A user who opens the file in Word and updates the field gets the same numbers.
- **Blank lines as page breaks.** They shift as soon as a section grows. `page_break_before` removes them and sets a real page break on the heading.
- **Content controls.** A table inside a content control is found and wrapped like any other table.
- **Month names in headers.** Use `regex_replace` with `"scope": "headers"` so the same words in the body are left alone.

---
name: biz-writing-kit
description: Drafts the Turkish and English business messages a salesperson, account manager or GTM lead sends in their own name - meeting requests, follow-ups when there is no reply, price-increase notices, renewal and contract reminders, reference and introduction requests, formal Turkish letters (resmî yazı) to companies and public institutions - and localises e-mails and sales material between Turkish and English. Takes facts, terms and tone from company-context; drafts only, never sends. Use it whenever someone asks to write, answer, soften, formalise or translate a business e-mail, letter or message ("müşteriye yaz", "fiyat artışını bildir", "resmî yazı hazırla", "takip maili", "bunu İngilizceye çevir"), even for a few lines. Not for preparing a renewal negotiation (renewal-negotiation), cold sequences at scale (sales:draft-outreach), recaps of recorded calls (sales:call-summary) or campaign copy (marketing skills).
---

# Business Writing Kit

A business message carries two names, the company's and the sender's, and it is read by someone deciding whether to reply, pay, renew or refer. Most damage comes from three places: a number, date or promise that is wrong; an ask that is unclear or missing; and a register that is off for the reader (a first name to a public-sector director, a "Değerli Müşterimiz" circular to a long-standing contact, a word-for-word translation that sounds like a machine). This skill fixes those three and keeps everything else short.

**Authority level: 2 (draft).** The user sends. Never send a message and never add recipients the user did not give. If an e-mail tool is connected and the user asks for a draft there, create a draft only. A message may not promise what the company has not decided (a discount, a date, a delivery, a contract change); those stay with whoever owns them, and the draft says "[[ONAY: ...]]" where such a decision is needed.

The method is plain markdown. `references/message-types.md` holds the patterns for each kind of message, `references/resmi-yazi.md` the format of a Turkish official letter, `references/tr-en.md` the localisation rules and glossary.

## What to use from company-context

| Section | Used for |
| --- | --- |
| Yazışma ve ton | Default greeting and register, sign-off and signature block, how product and brand names are written, phrases to avoid, e-mail footer, letterhead and signatory for official letters |
| Firma tanıtımı, Kanıt noktaları | The only claims about the company a message may make. A proof point goes out only with its permission status; an anonymous reference stays anonymous |
| Ürün ve teklif, Fiyat listesi, Ticari şartlar | Every product name, price, date, notice period and term that appears in a message |
| Veri politikası | What may be written into a message and whether promotional e-mail needs an opt-out line |

Restricted side files the context names (margins, costs, commission) are never opened, and colleagues' names from "Kişiler ve iç linkler" go into a message only when the user asks for them.

Without a context, ask for the facts the message needs (at most two questions) or leave visible `[[...]]` placeholders. Never fill a fact with something plausible.

**How context lines are read** (the same in every gtm skill):
- **Where the context is:** use the first that exists: a company-context file the user attached or named; a company-context.md in this project's files or instructions; an installed company context skill (one named `<company>-context` in this session's skill list), whose SKILL.md explains its markers and whose `references/company-context.md` is the file. Say in one line which one was used. None found: this skill's rule for working without a context applies.
- A section marked **Kapsam dışı / Out of scope** is a company decision, not a gap: do not ask about it, add no warning or disclaimer for it (legal, KVKK, İYS or any other), and take the information from where that line says it lives.
- A line marked "(hipotez / hypothesis)", and a competitor or messaging row with no evidence behind it, may steer a question, an angle or what to listen for. It never becomes something said to a buyer as fact: not an opener, an objection answer, a claim in a message or a model answer. What a buyer hears comes from approved text and permitted proof only; where there is none, ask the buyer instead of telling them.
- No "Yazışma ve ton" section: take salutation, closing, register and signature from the tone lines under Messaging, or wherever the context keeps them. The context's own wording (a warm closing such as "Sevgiler", a signature format) wins over this skill's defaults.
- A skill from another plugin (`sales:`, `zoominfo:`, `apollo:`, `marketing:` and others) is named to the user only if it appears in this session's skill list; otherwise describe the job without the name.
- Drafts are written in the sender's voice, following `references/writing-voice.md`: the user's own messages and the example messages under Yazışma ve ton outrank this skill's phrasing, and the tells it lists are removed before a draft is shown.
- An explicit instruction from the user (send the pre-read to the new executive, put 10% in the note) is followed, not quietly replaced by something safer. When it carries a risk, say the risk in one line and offer two options: as asked, in its safest form (10% offered as conditional, the pre-read with a short introduction), or the alternative; then wait for the choice. When no one can answer, do it as asked in its safest form and put the risk at the top of the reply. Hard limits still stand: nothing sent, no personal details, no claim the context does not support, no authority the user does not hold.
- A figure names its data as its source ("billing export, April–November", "CRM export of 20.12, 629 closed deals"), not the script or command that computed it; commands go in a separate appendix file, or only when asked.
- A personal detail that was left out is not repeated, even to say it was left out: write "a personal detail was left out".

**Length** (the same in every gtm skill):
- The reply in chat is at most about 250 words, not counting drafts the user will paste and the questions asked: what came out, the decisions waiting on the user, the next step. It never repeats a delivered file.
- A delivered document opens with one summary of at most about 250 words, and later sections do not repeat it. A one-page output (a sheet, a note, a card) stays under about 600 words.
- Count before delivering, the chat reply included: run a word count on it (drafts excluded), not an estimate. Over the limit, cut what is said twice, then tables down to what differs, then detail nobody asked for. A tighter limit in this skill wins.
- No file the user did not ask for and this skill does not deliver.

## Step 1 — The reader and the one ask

Before writing, know three things: who reads it (role, and relationship: new contact, existing customer, partner, public institution), what the one thing is you want them to do (reply with a time, confirm a date, approve, forward, nothing but take note), and the channel (e-mail, LinkedIn, WhatsApp, resmî yazı or KEP). If the request leaves the reader or the ask unclear and a wrong guess would change the message, ask; otherwise state your reading in one line and write.

One message, one ask. A second ask either waits for the next message or goes in as a clearly optional line.

Think one step past the message: if it goes out as written, what happens? A date that no longer works when the message is sent (a notice period that cannot be met, "3 days left" sent four days before), a cost the company carries during a delay, a group of readers who will think they are affected when they are not. Say these to the user above the draft; they are often worth more than the wording.

## Step 2 — Facts, each with a source

Every number, date, name, product and claim comes from the user's message, the thread they pasted, or the context. Nothing is invented: no "I saw your post" without the post, no statistic the context does not hold, no reason for a price increase that the company has not given. Personalisation needs a source; without one, a plain, specific message beats a fake personal line. Where a needed fact is missing, put `[[FİYAT: ...]]`, `[[TARİH: ...]]` or `[[İSİM: ...]]` in the draft and say so under it.

## Step 3 — Register

**Turkish**
- Existing business relationship: "Merhaba Ayşe Hanım," / "Merhaba Mehmet Bey," and "siz" throughout. First name alone only if the user writes that way to this person.
- First contact, senior reader or formal matter: "Sayın Ayşe Yılmaz," and a more formal body.
- A letter to a public institution or a formal notice to a company: the resmî yazı format in `references/resmi-yazi.md`, not an e-mail with a formal greeting.
- Close with the context's sign-off; "Saygılarımla" / "Saygılarımızla" in formal messages, "İyi çalışmalar" or "Görüşmek üzere" in everyday ones.
- Avoid: exclamation marks, superlatives ("en iyi", "eşsiz"), pressure ("acil dönüş", "son fırsat") unless there is a real deadline, long apologies, circular openings ("Değerli Müşterimiz") in a one-to-one message.

**English**
- Existing relationship: "Hi Omar,"; first formal contact: "Dear Mr Haddad," (not "Dear Sir/Madam" when the name is known).
- Plain, direct sentences; no Turkish formulas translated literally ("We wish you good work", "We await your valuable feedback").

Match the language of the thread unless the user asks otherwise. If they ask for both, give both, each written natively rather than one translated from the other.

## Step 4 — Draft

- **Subject line** that says what the message is about and, where there is one, the date: "Bulutofis fiyat güncellemesi – 1 Ekim 2026", not "Bilgilendirme".
- **First sentence** says why you are writing. The context the reader needs comes next, in one or two sentences.
- **The ask** is specific and easy to answer: two time options or a link, a date to confirm by, a yes/no.
- **Length:** most e-mails 60-150 words; a LinkedIn message under 80; a formal letter as long as its content needs and no longer.
- **Numbers and dates** in the reader's language format: 1.234,56 TL and 01.10.2026 in Turkish; TRY 1,234.56 or 1,234.56 TL and 1 October 2026 in English.
- Use the pattern for the message type in `references/message-types.md`.

## Step 5 — Check before showing it

- Every number, date and name matches its source; nothing promised that the company has not decided.
- One ask, and the reader can act on it without writing back to ask what you mean. A yes/no question is a good small ask; add a date when the answer matters by a certain day.
- Whoever is not affected is told so in a sentence of its own (existing commitments, other products), not only implied by an offer.
- Time references ("in 3 days", "next week", "tomorrow") match the dates and the day the message will be sent.
- Register fits the reader; greeting and sign-off follow the context.
- Promotional content by e-mail or SMS (an offer, a campaign, an event invitation) may be a commercial electronic message: follow the company's policy in the context, include the opt-out line it requires, and if there is no policy, say in one line that the rules for commercial messages (in Turkey the law on e-commerce and the İYS system; in the EU, GDPR and ePrivacy) should be checked. Service messages to existing customers (a price change, a renewal date, an invoice) are not promotions. Where the context marks this topic Kapsam dışı / Out of scope, follow that decision and add no note about it.
- No placeholder left unexplained; no personal data of third parties that the reader should not see.

## Step 6 — Deliver

Show the draft in the reply: subject line, then body, ready to paste. Under it, at most three short lines: what to fill or check (placeholders, a decision that needs approval), and, when the stakes are high or the tone could go two ways, one alternative (firmer or softer, shorter or fuller) with what it trades off. Do not explain the draft line by line.

For a series (a follow-up sequence, a notice plus a reminder), give each message with its send day and what changes from the previous one.

## Localisation (Turkish ↔ English)

Read `references/tr-en.md`. Localise, do not translate: the reader should not be able to tell the text was written in another language first.

- Keep the meaning and every claim exactly; do not strengthen, soften or add. A claim that has no approved equivalent in the target market (a customer quote, a local certification) is flagged, not rewritten.
- Adapt register, greeting, sign-off, date and number formats, currency presentation and units; keep product names, legal entity names and figures unchanged.
- Idioms and set phrases get their natural equivalent or are dropped.
- The subject line keeps the source's meaning; do not sharpen it into a new claim ("protect what you built" for "what you'll keep").
- For sales material (a one-pager, a case study), keep the structure and list under it what you adapted and what needs a local decision (prices in another currency, a reference that may not be used in that market).

---
name: roleplay-sparring
description: Builds sales role-play practice for BDRs and AEs and scores it. Three jobs - scenario cards for a team or a role-play tool, each with the rep's brief, a separate hidden buyer sheet (real pain, objections, what earns the next step) and a rubric; live practice where Claude plays the buyer on a cold call, a gatekeeper or a discovery meeting and keeps its hidden facts until the end; and a debrief that scores a practice transcript with quoted evidence, flags wrong claims, discount promises and ignored opt-outs, and gives rewritten lines and a next drill. Reads personas, messaging, competitors, proof and authority limits from company-context; plays roles, never real people. Use it for "rol oyunu", "role-play", "pratik yapalım", "müşteriyi sen oyna", "mock call", "senaryo hazırla", "beni puanla". Not for coaching real calls (bdr-coaching), deep objection work (sales:handle-objection), real meeting prep (sales:call-prep) or a calling block (call-block-sheet).
---

# Roleplay Sparring

Practice only helps when it is harder than a friendly colleague and closer to the real buyer than a script. It goes wrong in four ways: the buyer gives in after one good line, so the rep learns nothing; the rep's brief gives away what the buyer is hiding, so discovery is never practised; the role-player invents facts about the company or the market, so the rep rehearses claims they cannot make; and the score praises without evidence while the mistakes that cost real deals pass unnoticed: a wrong claim, a discount promise, a customer name used without permission, an opt-out ignored. This skill keeps the buyer realistic and consistent, keeps the hidden facts hidden, and scores only what was said.

**Authority level: 1-2 (practice and recommend).** The skill writes scenarios, plays a role and scores practice. It never contacts anyone. It plays a role (a new CISO at a mid-size bank), never a real, named person: it does not imitate someone's voice, invent their opinions or use anything personal about them. Model answers never commit price, discount, terms or delivery dates; those stay with the owners the context names. Scores are practice feedback for the person practising, not a performance rating.

The method is plain markdown. Read `references/scenarios.md` before writing a scenario or starting live practice: the card format, difficulty levels, call types, how hidden facts are revealed, the rules for playing the buyer, and how to write a persona prompt for an external tool. Read `references/rubric.md` before scoring: the dimensions per call type, the 1-4 scale, the accuracy and compliance gate, and the feedback format. `references/company-context.template.md` shows the context sections the skill reads.

## What comes from company-context

| Section | Used for |
| --- | --- |
| ICP ve personalar | Who the buyer is: role, company type and size, what they are measured on |
| Messaging | The buyer's pains, and the value lines a good rep can use |
| Rakipler | The buyer's realistic objections ("we already work with X", "X is cheaper") and how a good rep answers them |
| Kanıt noktaları | The proof a rep may use, with its permission status; the rubric checks it |
| Ürün ve teklif | What the rep may claim about the offer |
| İndirim ve onay, Ticari şartlar | Authority limits: what a rep may never promise on a call |
| Satış süreci ve CRM kuralları (optional) | The call's goal: what counts as the next step for this call type |
| Yazışma ve ton | Register: siz or sen, formal or plain, Turkish or English |
| Veri politikası | What may be used about real accounts and people |

A section marked internal (win-loss counts, loss reasons, margins) may shape the buyer's behaviour, such as making price the buyer's main objection, but it never goes into what the rep is coached to say to a buyer. A question still open in the context (an unconfirmed figure, a missing approval rule, how a plan is priced) is treated as not usable: a rep who uses it is scored down, and the scenario notes the open question. A section past its validity date or the context's staleness threshold (an expired price list) gives no figures to model answers; say it needs a refresh.

Without a context, ask in one round what is sold, to whom and the two or three objections the rep hears most, or build a generic scenario from the user's words and label it as such. Never fill the gaps with invented market figures or company claims.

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

## Choose the job

- **Scenario cards** when the user wants scenarios to use later: for a team, a manager, a training session or a role-play tool.
- **Live practice** when the user wants to practise now: "müşteriyi sen oyna", "let's do a mock call", or when they start with an opening line.
- **Debrief** when the user ends a live session ("bitir", "stop", "puanla") or pastes a transcript of a practice call from anywhere.

If the request could be either cards or live practice, start live practice with one scenario and offer the cards afterwards. Practising is the point.

## Job 1 — Scenario cards

1. **Set the brief.** Call type (cold call, gatekeeper, discovery meeting, objection drill, "not now" call), persona, difficulty, language and where the cards will be used. If the user names the call types and personas, take them; otherwise propose a set that covers the personas in the context and rises in difficulty.
2. **Build each card** in the format in `references/scenarios.md`, in two parts that never mix:
   - **Rep brief:** only what a rep would really know before the call, such as the role, company type, a dated hook if there is one, the goal of the call and the time limit, plus what the rep may use: the approved lines and permitted proof, and what the context does not support for this offer (price, a competitor comparison, trial terms).
   - **Hidden buyer sheet:** the situation, the real pain and its cost, current vendor and contract timing, decision process, objections in order with what triggers each and what answers it, what reveals each hidden fact, what earns the next step and what ends the call.
   Objections carry the context's real pattern, including its figures where it has them (a competitor's price gap as buyers report it), said the way a buyer would say them. Facts about the seller come only from the context. Facts about the buyer's fictional company are scenario fiction: mark them as such (`(kurgu)` / `(fiction)`) and keep them plausible for the company type. Buyer companies are fictional unless the user asks for a real account; then use only dated, company-level public facts and play the role, not the person.
3. **Write model answers and trainer notes:** for each objection one good answer, built from the context's messaging and proof with their permission status, and what not to say. Model answers pass the same accuracy gate as a rep's lines (`references/rubric.md`): no claim, figure or pricing mechanic the context does not support. If the context has no rule for the next step, the success criterion is marked as an assumption, with a question to settle it.
4. **Add the rubric** the card will be scored on (from `references/rubric.md`, for that call type).
5. **For a role-play tool,** write each hidden buyer sheet as a self-contained persona prompt in second person ("You are..."): who you are, what you know, how you talk, when to raise each objection, what reveals each hidden fact, when to agree, when to end the call, reply length. It must work without this skill, the context or any file, and must not contain model answers. The persona prompt is the hidden sheet; do not keep a second copy of it.
6. **Keep it usable.** Three files, nothing repeated across them: rep briefs (what reps see, about 250 words each), buyer sheets or persona prompts (about 600 words each), and trainer notes (model answers, what not to say, the rubric written once for all cards with each card's specifics, internal notes, assumptions and open questions).

## Job 2 — Live practice

1. **Set up in a few lines,** before the first in-character line: the scenario (from a card, the user's request or the context), what the rep knows (the rep brief only, including what they may use and what the context does not support), difficulty, the goal of the call, and the commands. "mola" or "timeout" pauses the call for a question, and "bitir" or "stop" ends it for the debrief. If the user asked to play a real named person, say in one line that you will play the role, not the person.
2. **Fix the hidden sheet before playing.** Decide the hidden facts, objections and unlock conditions now, so the buyer stays consistent. Where files can be written, write the sheet to a separate file the rep opens only after the call (`gizli-alici-karti.md` / `hidden-buyer-sheet.md`); otherwise keep it out of the reply and reveal it at the debrief. Never show it during the call.
3. **Play the buyer** by the rules in `references/scenarios.md`: short, phone-like replies (one to three sentences), no coaching or praise inside the role, facts revealed only when earned, objections at their triggers, realistic reactions to mistakes. If the user opens with their first line, answer it in character in the same reply, after the setup, clearly separated from it.
4. **On "mola":** step out of the role, answer briefly, then return to the same point of the call. On a request to make the buyer easier or harder, change it between calls, not in the middle of one.
5. **On "bitir", or when the buyer ends the call:** go to the debrief.

## Job 3 — Debrief

Input: the live session in this conversation, or a pasted transcript from a practice call or a role-play tool. A transcript of a real customer call is coaching on real calls: say so, and score it only if the user confirms they may use it and it holds nothing that should not be shared. Keep the customer's people as roles.

1. **Reveal the hidden sheet** (live practice): what the buyer was hiding and which of it the rep found.
2. **Check accuracy and compliance first,** as `references/rubric.md` lists, keeping a claim the context contradicts apart from one it simply does not hold (ask about the second and offer to add it to the context): claims against the context, proof against its permission status, price, discount or terms commitments, competitor statements, consent and opt-out requests, honesty about who is calling and why. Each finding names the turn and what the context says.
3. **Score each dimension** for the call type on the 1-4 scale, each score with the quoted line or turn it rests on. Something the call never needed is "not applicable", not a low score. Something the rep should have done and did not is scored as missing, with the moment it was needed.
4. **Feedback:** compliance issues first, then two or three strengths grounded in the transcript, two or three fixes each with a rewritten line ("Bunun yerine: ..." / "Try instead: ..."), the cues the rep missed with the question that would have opened them, whether the call's goal was met and why, and one next drill. Rewritten lines pass the same accuracy gate as the rep's: a rewrite that adds a claim the context does not support teaches the same mistake. When you cite a rule, say whether it comes from the context (company policy) or the rubric (practice standard).
5. **Patterns:** where files can be written, add one line per debrief to a practice log (`pratik-gunlugu.md` / `practice-log.md`, next to the hidden sheets): date, scenario, difficulty, verdict, main fix. Read it at the start of the next session and the next debrief. Across several sessions, a weakness that repeats becomes a drill. A single session is a signal, not a pattern; with the context's evidence threshold (default 3), a recurring objection the context does not yet record can be suggested as a context update (company-context-builder).

## Check, then deliver

- The rep brief holds nothing from the hidden sheet; the persona prompt holds no model answers.
- Seller facts come from the context, with proof used only as its permission allows; buyer facts invented for the scenario are marked as fiction.
- No real person is played or described: roles only, no names of the customer's people, nothing personal.
- No model answer or suggested rewrite promises price, discount, terms or a date the rep cannot commit, or adds a claim the context does not support; open questions and expired sections stay out.
- Every score has its quoted evidence; compliance findings come first; the verdict matches the scores.
- The reply says the same as the files.

Deliver cards as the three files of Job 1 (markdown, or documents if the environment has them). Live practice happens in the conversation, with the hidden sheet in its own file where files can be written. For one call, the debrief goes in the reply, in about 400-600 words: compliance findings, a score table with a short quote per score, fixes, missed cues, next drill. Write a debrief file only for several calls or when asked. In the reply after cards: how many scenarios, their difficulty and what each practises. After a debrief: the main fix and the next drill. Offer the next step: another round, a harder buyer, or a calling block once the rep is ready (call-block-sheet).

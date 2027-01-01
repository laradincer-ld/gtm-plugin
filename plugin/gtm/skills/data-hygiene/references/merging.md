# Preparing a merge

## 1. Who stays

In this order: the customer before the others · the one with open opportunities · the one with the most work in it · the last activity · the one with the most fields · the oldest. An ERP or billing link outweighs all of these: the record that other systems know by its number stays. The prettier name is no reason; a name is corrected in a second. Where the CRM keeps both histories anyway (HubSpot), a few activities more are no reason either: then the record with tax number, domain and the right name stays, and the owner is decided apart from it.

## 2. Before the merge

1. **A wish to be left alone** on any of them is set on the one that stays. Also "has complained", "only by post", a date of consent: the stricter one holds.
2. **Empty fields** of the one that stays are filled from the others (`fill`).
3. **Two different values:** tax number, domain, size, plan or contract: which one is right, and how do we know? The newer one is not always right. Two records with two paid plans, or one paid and one free, are merged only after somebody has looked which one is alive.
4. **Two owners:** who keeps it? Usually the one with the open opportunity, then the one with the last real conversation. The two are told before, not by the system. If the context has a rule, it holds.
5. **Two open opportunities:** the same deal or two? Same amount, same product, same weeks: ask. One is closed as a duplicate, not as lost; otherwise it counts in the win rate. Say what the pipeline total is afterwards.
6. **Running sequences and tasks** on the one that goes are stopped first.

## 3. In the CRM

Check in the company's own system before the first merge: settings, versions and rights differ.

**Salesforce** (developer documentation on merging, read 1 January 2027)
- Accounts, contacts, leads and cases can be merged, up to three records at a time. Groups of four need two rounds.
- The duplicates are deleted, what hangs on them (contacts, opportunities) moves to the one that stays.
- By code the values of the main record win even when they are empty; an empty field stays empty. So fill first. On the screen the value is chosen field by field: look at the opt-out fields there.
- The page does not say how a merge is undone. Treat it as final and keep an export from before.

**HubSpot** (help page "Merge records", version of 5 September 2026, read 1 January 2027)
- Two records at a time. It cannot be undone.
- The values of the primary record are kept, empty ones are filled from the other. Both histories and all links are kept. The result gets a new number; the old ones can still be searched.
- For contacts the page names rules of their own (the most advanced lifecycle stage, the "most marketable" status, the latest legal basis). It says nothing about subscriptions and refusals. So check the refusal by hand before and after.
- Companies cannot always be merged when a Salesforce connection of the older kind is active.

**Another system:** how many at a time, which values win, can it be undone, what happens to refusals. Try it with two made-up records.

## 4. Order of work

1. Export everything and keep it. 2. Three easy pairs, then open the result: contacts there, opportunities there, refusal set, owner right? 3. Those with open deals and customers, with the owner beside or asked before. 4. The rest of the certain ones. 5. Likely ones after a glance. What is not decided stays as it is; two records are an annoyance, a wrong merge is damage.

## 5. Writing it down

Pairs that stay apart are kept (`plan --out`), with day and reason. Without this list the same twenty pairs are discussed every month.

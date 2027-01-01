# Keeping it clean

## 1. Doors

| Door | Seen in the data | What closes it |
| --- | --- | --- |
| Web form, product sign-up | Names in small letters, no city, the domain is there | The form looks for the domain first and adds the person to the company that exists |
| Import of a list | Many on one day, capitals, no owner | No import without Job B; one person imports |
| Typed in by hand | Short names, no domain | The CRM warns when the domain or the tax number exists; domain is a required field |
| Connected tools (enrichment, outreach, mail add-on) | Created by a system user, in large numbers | Look at what the tool does when it finds nothing: create or ask |
| Partner lists | Different spelling, another owner | The partner's list goes through Job B, too |

Compare shares, not counts: twelve surplus records of 80 from a partner's list say more than fifteen of 600 from the shop. Take the same period for both; records from before the last clean-up have had their duplicates removed already. Under about ten surplus records in all, it is a hint, not a proof.

Example, from a wine merchant: in May 22 surplus records, 17 of them created on one morning, all in capitals. Two branch offices had merged their customer lists, and the import compared the name only. Since then a list is first compared by customer number; in June there were three.

## 2. Rules people can keep

At most five, on half a page:
1. Search before adding: by domain, then by the rarest word of the name, without A.Ş. and Ltd.
2. The name as the company writes it, with Turkish letters, without capitals throughout.
3. Domain always; tax number as soon as there is an offer.
4. A branch is not a new company unless it buys on its own.
5. Somebody asks to be left alone: mark it at once, in the one place where it counts.

## 3. Values

One list for each field that is used for a decision (sector, source, status). Old value, new value, how many. What does not fit becomes "other" and is looked at once, not guessed. Then the text field becomes a picklist; otherwise it is the same in three months.

## 4. Records nobody touches

No activity for a long time is no reason to delete. Three questions: is there a contract, an open deal, a refusal? A refusal is never deleted, or the person is written to again after the next import. What is not needed is archived or anonymised by the company's rule on keeping data; if there is none, that is a question for whoever is responsible for data protection, not for this skill.

## 5. The monthly hour

1. Export (5 minutes). 2. `dupes --known --since` and a look at the groups (15). 3. Decisions and merges (25). 4. Remember the pairs, write down three numbers (5). 5. One door (10).

Kept each month: new surplus records · their share by source · pairs still undecided. Three months in a row under about 1% of new records: every second month is enough.

## 6. For a list before the import

What the list needs: who it is from, when, what the people were told would happen with their card. Names and companies in one line each. No column that the CRM does not have. Import twenty rows first, look at them in the CRM, then the rest. Write the source with name and month ("Fuar Kasım 2026"), so that it can be found, measured and, if necessary, taken out again.

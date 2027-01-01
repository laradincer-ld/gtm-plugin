# The page and the file

## 1. The page

**For the owner**
1. What gets better: one sentence, today's value, target, day, who looks.
2. When it runs, and for whom not: the start, then those left out with the reason.
3. What happens: five to eight lines in the order of time. A line that a person does begins with the person.
4. What the past records showed: period, records, through, left out by reason, who would have got how many.
5. What can go wrong and what then happens: a table of four to six lines (twice, tool silent, empty field, nobody reacts, far too many).
6. Off and undo: who, how, what cannot be taken back.
7. Open: each with a name and a day.

**For the builder**
8. Accounts and rights: on whose account it runs, what it may read and write, where keys are kept (never in the page).
9. Steps with settings: module or function, field, condition, what it writes, what follows an error.
10. Tests: case, what should happen. At least: a normal one, the same twice, an empty field, one that must be left out, a tool that does not answer, two at once.
11. Start: who is in the first week, what is looked at each day, when it goes to all, when it is stopped.

## 2. Example, from a garden centre

"Every request for a garden plan is answered within a working day; of the last 140 requests 63 were. It starts with an entry in the form. Left out: no address (9), towns outside the area (22), the stop list (1). The head gardener sees the draft with three free days and sends it; if the draft lies for four hours, the shop manager gets a message. The same entry twice gives one line in the list. Off: shop manager or head gardener, one switch. On the past requests it would have prepared 104 answers, on the busiest day 11; the limit is 20."

## 3. The file for the script

`spec.py --example` prints it. Fields:

| Field | What |
| --- | --- |
| trigger | what, how (instant, looks every N minutes, by the clock), key (by what a record is known again), watches (fields that start it) |
| leave_out | rules, in the order in which they are applied; the first that fits stops it |
| steps | do, app, kind, writes, approval (role), on_failure, free (true if the tool does not count it) |
| routing | rules with "to"; the last one without a condition |
| key_columns, pause | columns that make a record unique; per which column and how many days; by_domain for companies |
| limits, log, measure, off, tests, owner, stand_in, runs_as, when_nobody_reacts, loop_guard | as the names say |

`replay` needs the columns of the export in `leave_out`, `routing`, `key_columns` and `pause`. A list of refusals or customers is given with `--list FILE.csv:Column=name` and used as `"@name"`; an address also fits by its domain.

What `replay` cannot know: whether the people who got something would have been glad of it, records that were never written down, and rules that depend on a field that was filled in later.

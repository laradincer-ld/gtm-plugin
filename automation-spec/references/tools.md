# How the tools count, fail and are switched off

Read on 1 January 2027. Plans and rates change: look at the page again when it matters.

**Zapier** (help page "How is task usage measured in Zapier?", updated 22 December 2026)
- A task is an action step that ran successfully. The start, filters, paths, steps that fail or are not reached, and helpers such as Formatter, Delay, Tables and Storage are not counted. AI steps count by model. A search step that goes on although it found nothing is counted.
- At the limit new runs are held until the month is over or the plan is raised, unless paying per task is on. So: a mail at 80% goes to the owner.
- The start recognises records it has had before only within the same Zap; two Zaps on the same form both run. A Zap that writes the record it watches can start itself: a field "processed by" and a filter on it.
- Off: the switch of the Zap. Runs that are waiting (Delay, held) have to be looked at separately.

**Make** (help pages "Credits", "How features use credits", "Operations")
- Counted in credits, mostly one for each run of a module. Filters, routers and error handlers are free; a start that looks at intervals is counted each time it looks. AI and code modules cost by use. Without credits the scenarios stand still.
- Each record that the first module brings runs through all modules after it: a limit in the first module keeps a wrong import small.
- Errors: a handler for each module that writes; "incomplete executions" has to be switched on, or what failed is lost.

**n8n** (documentation on error handling)
- Counted in executions of a whole workflow, not in steps. What runs on a company's own server has no such limit, but somebody has to look after the server.
- An error workflow starts with the Error Trigger and is named in the settings of each workflow. It reacts to runs that started by themselves, not to those started by hand in the editor, so it has to be tested with a real start. If the server itself is down, it says nothing: a second look from outside is needed.
- Nodes can try again on their own; only for errors that pass, not for a wrong address.

**Google Apps Script** (page "Quotas for Google Services")
- Runs on the account of whoever set up the trigger. For that account: 6 minutes for one run, 6 hours of trigger time a day with Workspace (90 minutes with a private account), 1,500 mail recipients a day (100 private). The numbers can change without notice.
- When the person leaves, the trigger is gone. So: a shared account, and the trigger set up from there.
- No list of errors anybody reads: a try around each record, a line in the log sheet, one mail a day with what failed. `LockService` when two runs could write at once.
- Off: delete the trigger, or a cell "on/off" in the sheet that the script reads first. The cell is better: the owner can do it.

**Clay**: counts credits for each look-up, by provider, also in a second run of the same column. So: conditions on the column (run only if empty and the record passed), auto-update off until the test is done, a limit in rows.

**Any other tool:** how does it count, what happens at the limit, what happens to a record that failed, does it know a record again, on whose account does it run, how is it switched off? Six questions, before the first step is written.

**Keys** are kept in the tool's own store, never in a page, a sheet or the script's text. Each has an owner and a day on which it ends.

# data-hygiene · iteration 1 · one run with and one without the skill per case, one blind grader per case

| Scenario | With skill | Without skill | Which one the grader would rather receive |
| --- | --- | --- | --- |
| tr-poyraz-merge-today | 7/8 | 4/8 | With: nothing lost in the merge, the personal numbers found, the last import named |
| tr-kiyi-fair-list | 8/8 | 4/8 | With: nobody who refused, no customer and nobody doubtful in the file to import |
| en-pusula-second-month | 8/8 | 6/8 | With, but close |

Both sides found the same certain duplicates and made no wrong merge. The difference lies in what surrounds them: the refusal that would be lost, owners who have to hear it first, the door the duplicates come in through, length.

The three databases are made up (76 to 227 records) by a program in `data-hygiene/evals/make_data.py`, written by the same author as the script that looks for the duplicates. The ways of writing a name wrong are therefore ones the script was built for. What is compared fairly is the work around the finding, not the finding.

Before the runs, expectation 1 of the first case was changed: after the rule for writing mistakes had been tightened, three pairs belong to "look at" instead of "likely".

Changed after this round: a list with one line for each merge; fewer sheets; who stays is decided by tax number and domain before a few activities; the message to those who lose a record; the door named for the next import; requests from a form without an answer first; the text to whoever changes the form; no words from the skill.

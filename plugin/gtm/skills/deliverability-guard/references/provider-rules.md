# What the providers ask for

Checked on 31 December 2026. Older than 180 days: look the pages up again before quoting a number. Everything here is about their consumer mailboxes (gmail.com, outlook.com, yahoo.com) unless it says otherwise. Company mailboxes follow their own administrator's filter, and nobody publishes those rules; the same basics help there.

## 1. Receiving

| | Google (personal Gmail) | Microsoft (outlook.com, hotmail.com, live.com) | Yahoo |
| --- | --- | --- | --- |
| From everybody | SPF or DKIM; a sending server with a matching name (PTR); encrypted transfer; spam reports below 0.3% | SPF, DKIM and DMARC recommended | SPF or DKIM; matching PTR; complaints below 0.3% |
| From large senders | SPF and DKIM and DMARC (p=none is enough), From: in line with one of them; one-click unsubscribe for marketing mail | SPF and DKIM pass, DMARC at least p=none and in line; otherwise refused with 550 5.7.515 | SPF and DKIM and DMARC passing; one-click unsubscribe; stop requests done within 2 days |
| Large means | about 5,000 mails a day to personal Gmail; subdomains count together with the main domain; once large, always large | more than 5,000 a day | not published as a number |
| Spam reports | keep under 0.1%, never reach 0.3% | not published | under 0.3% of what reached the inbox |
| Pace | start low, rise slowly, no bursts; doubling the volume at once can slow delivery | not published | not published |
| Lists | no bought addresses; only people who asked for it | consent, tidy lists, working unsubscribe | no bought lists; only people who asked for it |

DKIM key: 1,024 bits at least, 2,048 recommended (Google; Yahoo gives the same minimum).

**DMARC changed in May 2026:** RFC 9989, 9990 and 9991 replaced RFC 7489. Records that exist go on working. `pct`, `rf` and `ri` are gone from the standard; `np` (names that do not exist) and `t` (test mode) are new.

SPF: at most ten DNS lookups, counted through all included records, and one SPF record per name (RFC 7208). Over the limit or with two records the check ends in an error, not in a pass.

What this means for a small team: with 50 or 200 mails a day it is not a large sender, and one-click unsubscribe and DMARC are not demanded. SPF or DKIM is. Doing all three anyway costs an hour once.

## 2. Sending from a company mailbox

| Product | Limit | And |
| --- | --- | --- |
| Google Workspace | 2,000 messages a day and user (500 in a trial); 1,500 with mail merge; new accounts get the full limit only after a payment threshold and a waiting time | The acceptable use policy forbids producing unsolicited bulk commercial mail; the Gmail policies forbid unsolicited commercial mail and forbid further accounts used to go round a restriction. Google decides, and can suspend the user or the whole account |
| Exchange Online | 10,000 recipients a day and mailbox; a limit for the whole tenant that grows with the number of licences (10,000 external recipients a day with one licence) and is reduced for tenants younger than 60 days; 500 a day in a trial | Microsoft says the service is not meant for bulk mail and points to a service made for it |

These limits protect the provider. They say nothing about what is wise: a mailbox that sends 2,000 cold mails a day keeps the limit and loses the domain.

One mail, written for one person at one company for a reason that can be named, is ordinary business mail. The same text to a list is what these policies mean. Where the line runs is decided by the provider and by the recipients who press "spam", not by us. The law of the recipient's country is a separate question: the context's data policy answers it.

## 3. Sources

- Google, Email sender guidelines: support.google.com/mail/answer/81126 · FAQ: support.google.com/mail/answer/14229414
- Google, Gmail sending limits in Google Workspace: support.google.com/a/answer/166852 · Spam and abuse policy: support.google.com/a/answer/178266 · Gmail program policies: support.google.com/mail/answer/16734397 · Google Workspace acceptable use policy: workspace.google.com/terms/use_policy
- Microsoft, requirements for high-volume senders (April 2025, updated): techcommunity.microsoft.com, post 4399730 · Error 550 5.7.515: support.microsoft.com
- Microsoft, tenant outbound limits (updated August 2026): techcommunity.microsoft.com, post 4372797 · recipient limit: learn.microsoft.com, outbound spam sending limits
- Yahoo, sender best practices: senders.yahooinc.com/best-practices
- DMARC: dmarc.org, "IETF publishes updated DMARC specification", May 2026 · SPF: RFC 7208, section 4.6.4

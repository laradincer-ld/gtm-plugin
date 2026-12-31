# Records and headers

## 1. What each one does

| Record | Where | In half a sentence | When it is wrong |
| --- | --- | --- | --- |
| SPF | TXT on the domain | the list of services that may send for us | the check fails for all mail of the domain, also invoices |
| DKIM | TXT or CNAME on selector._domainkey.domain | the key to the seal that every mail carries | the mail carries no seal, or the provider's instead of ours |
| DMARC | TXT on _dmarc.domain | what a receiver should do when neither fits our name, and where it reports | nobody is told; or, with quarantine or reject, our own mail is held back |
| MX | MX on the domain | where answers arrive | answers and bounces are lost |

**In line (aligned)** is the point most checks miss. SPF passes for the return address, DKIM for the domain in the seal. Only when one of the two belongs to the domain in From: does it count for us. A newsletter tool with its own return address passes SPF for itself. A Workspace account whose DKIM was never switched on signs with a gappssmtp.com name, a Microsoft 365 tenant with an onmicrosoft.com name: "DKIM pass", but not ours.

## 2. Repairs

- **Two SPF records:** one record with all the services, one `all` at the end. Never publish the new one beside the old ones.
- **A service is missing in SPF:** add its include. If it uses its own return address, SPF cannot help; it needs a DKIM key on our domain.
- **More than ten lookups:** take out services nobody uses (after asking), or give a service its own subdomain. No "flattening" by hand: the addresses change and nobody notices.
- **`~all` or `-all`:** both are fine. Changing from one to the other solves no delivery problem.
- **DKIM missing:** switched on in the admin console of the mailbox provider; it shows the value to publish; after that, signing is started there. Both steps, in this order. Google Workspace: Admin console, Apps, Google Workspace, Gmail, "Authenticate email"; new record with 2,048 bits, prefix google; publish it; "Start authentication"; it can take up to 48 hours. Microsoft 365: the Defender portal, email authentication settings, DKIM; two CNAME records. The value can be long: some DNS pages cut it into pieces of 255 characters by themselves, others want the pieces, others cut it off in silence. Read it back after saving.
- **DMARC missing:** `v=DMARC1; p=none; rua=mailto:<mailbox somebody reads>`. Then read reports for a few weeks, find every service that sends for us, repair it, and only then go to quarantine and reject. Whoever starts with reject finds out about the invoice tool from customers.
- **DMARC is strict and SPF or DKIM is broken:** repair first. If that takes longer than a day, `p=none` until then, with a date to go back.
- **Reports to another domain** need that domain's agreement in DNS.

Proposed records are run through `records` once more before they are handed over. A change is written with the old value beside it, so that it can be undone.

**Checking a change:** `dig +short TXT example.com`, `dig +short TXT _dmarc.example.com`, `dig +short TXT google._domainkey.example.com` (Windows: `nslookup -type=TXT name`), or a public DNS lookup page. Others see the old value until its TTL has run out.

**"Everything is green":** panels and many checkers test each record for itself. Two SPF records are each valid and fail together; a signature can pass for a foreign name. The answer is the received mail.

**"DKIM is not required":** for a small sender one of the two is enough, so it is true only while SPF passes for our name. When SPF fails, nothing vouches for us, and that is said first, not "you are right". Show the line with the foreign signature. It is also the second leg: SPF breaks when a mail is forwarded, DKIM does not. If SPF can be repaired today and DKIM next week, say both and give DKIM a day.

## 3. One received mail

In Gmail: open the mail, three dots, "Show original". In Outlook on the web: three dots, View, "View message source". Take a mail that was received at another company or a private address; the copy in "Sent" has no check results. Look at three lines: From, Authentication-Results, DKIM-Signature (d= is the seal's domain, s= the selector).

`spf=pass`, `dkim=pass`, `dmarc=pass` for our domain: the set-up works for this service. It says nothing about the other services: one mail from each.

## 4. How to say it

To the salesperson: what happens to the mail, not what the record is called. "Your mails arrive without our seal; the receiver sees a Google name instead" and then the word DKIM in brackets. To IT: name, type, old, new, check. Example of the form (another trade):

> Alan adı: ornek-otel.example, tür: TXT, ad: @
> Şimdi: v=spf1 include:_spf.posta.example ~all (rezervasyon aracı yok, onun mailleri kontrolden geçmiyor)
> Olması gereken: v=spf1 include:_spf.posta.example include:spf.rezervasyon.example ~all
> Geri almak için: eski değer yukarıda.
> Kontrol: yarın sabah bir rezervasyon onayının başlıklarına bakacağım.

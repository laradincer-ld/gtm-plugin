# Resmî yazı (Turkish official letter)

Public institutions write to each other under the *Resmî Yazışmalarda Uygulanacak Usul ve Esaslar Hakkında Yönetmelik* (in force since 2020, Cumhurbaşkanlığı). A company writing to a public institution is not bound by it, but readers there expect its shape, and a letter that follows it gets routed and answered faster. The same shape also works for formal notices between companies.

Source for the rules below: the regulation and its guides (for example the guide published by Sinop University, https://pdb.sinop.edu.tr/wp-content/uploads/sites/111/2024/06/KILAVUZ.pdf). Where a point is common practice for companies rather than a rule of the regulation, it says so.

## Parts, top to bottom

1. **Antet (letterhead):** the company's full legal name and address, from the context's "Firma bilgileri". If that section is marked Kapsam dışı (the letterhead lives in a Word template or with the legal team), leave a neutral `{{ANTET}}` slot that says where it comes from, not a "missing" warning.
2. **Sayı:** the company's own reference number if it keeps one (the four-part E-... number is the institution's system, not the company's). If the company has no numbering, leave a `[[SAYI]]` placeholder or omit it, as the context says.
3. **Tarih:** numeric with dots, `01.10.2026`, or with the month in words, `1 Ekim 2026`. On the same line as Sayı, at the right.
4. **Konu:** a few words, each starting with a capital letter, no full stop at the end. `Konu : SOC Hizmetleri Bilgi Talebi`
5. **Muhatap:** the institution's full name in capital letters with the dative suffix, no abbreviations, then the city on the next line: `ÖRNEK BÜYÜKŞEHİR BELEDİYE BAŞKANLIĞINA` / `(Bilgi İşlem Dairesi Başkanlığı)` / `ŞEHİR` (the city from their letter; a placeholder if their letter does not give it). A company as recipient: its registered name with the dative suffix (`... A.Ş.NE`). A person: `Sayın Adı SOYADI`, without a suffix.
6. **İlgi:** earlier correspondence this letter answers, with the sender institution, date and number exactly as on their letter. Several items are lettered: `İlgi : a) Örnek Büyükşehir Belediye Başkanlığının 01.09.2026 tarihli ve E-00000000-000.00-00000 sayılı yazısı.` `b) ...` In the body, refer to them as "İlgi (a)'da kayıtlı yazınız".
7. **Metin:** the first paragraph refers to the İlgi and states the matter; then the substance in short paragraphs, numbered if there are several points; the last paragraph states what is asked or offered.
8. **Closing sentence:** the regulation uses "arz ederim" towards higher or equal authorities and "rica ederim" towards lower ones. A company writing to a public institution conventionally closes with "Bilgilerinize arz ederiz." or "Gereğini bilgilerinize arz ederiz." (common practice); a company writing to another company, "Bilgilerinize sunarız." or "Saygılarımızla." Use the plural "ederiz" when writing for the company.
9. **İmza bloğu:** at the right below the text: name, title, and the company name if not clear from the letterhead. Signed by someone authorised (the context's signatory; if the context marks it out of scope, the slot names where the signatory is decided, with no warning). Nothing but Ek and Dağıtım after the signature.
10. **Ek:** listed under the signature, numbered: `Ek: 1- Hizmet Tanımı (3 sayfa)` `2- ISO/IEC 27001 Sertifikası`. In the body, "Ek-1'de sunulan...".
11. **Dağıtım:** only if the letter goes to several recipients.

## Every question gets an answer

A letter that asks four things gets four answers, in its order. When a fact is missing (a service level, a reference the company may not name), put a placeholder and tell the user it must be filled or answered explicitly ("paylaşılabilecek kamu referansımız bulunmamaktadır") before the letter goes; never suggest dropping the point.

## Sending

Formal letters to public institutions usually go by KEP (registered e-mail) with an electronic signature, or on paper with a wet signature. Ask which the user will use if it matters for the format; do not claim a letter has legal effect by e-mail. For KEP, prepare the letter for it: "(e-imzalıdır)" under the signature, the company's KEP address and a "Bilgi için:" line with the contact person's role and a corporate phone or e-mail, each as a placeholder if the context does not give it.

## Tone

Formal, impersonal ("şirketimiz", "hizmetlerimiz"), no marketing language, no superlatives. Answer exactly what the İlgi asked, in its order. Figures, dates and scope from the context; anything not decided gets a placeholder, not a promise.

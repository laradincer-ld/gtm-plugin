"""Made-up files for the two cases of escalation-handler. Everything is fictional."""
import csv, os
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "files")
open(f"{H}/karayel-olay-kayitlari.md", "w", encoding="utf-8").write("""# Defne Lojistik · sipariş ekranı · 14 Ocak 2027 Perşembe · toplanan kayıtlar

**İzleme aracı (saatler UTC)**
- 06:12 · `orders-api` hata oranı %2 → %61
- 06:14 · alarm gönderildi: nöbetçi (telefon)
- 06:12-08:05 arası hata oranı %55-70

**Ekip sohbeti (İstanbul saati)**
- 09:31 Emre (nöbetçi): şimdi gördüm alarmı, toplantıdaydım
- 09:38 Emre: orders-api veritabanına bağlanamıyor, bağlantı sayısı dolmuş
- 09:52 Yasin: bence dün geceki sürüm. ya da Google tarafı, geçen ay da olmuştu
- 10:05 Emre: google durum sayfası yeşil. dünkü sürüme bakıyorum
- 10:40 Yasin: geri alsak mı
- 11:02 Emre: geri almayı deniyorum, 20-30 dk sürer, garanti değil
- 11:05 Emre: bu sabah 09:12'den beri gelen siparişlerin kaydolup kaydolmadığını bilmiyorum, kontrol ediyorum

**Müşteri (İstanbul saati)**
- 09:25 · Hakan Bey (BT Müdürü) telefon: "Depodaki tabletlerde sipariş ekranı açılmıyor." Santral not aldı, KAM'a iletmedi.
- 10:20 · Hakan Bey mail: "Üç depoda 140 kişi bekliyor. Kamyonlar 13:00'te çıkacak. Ne olduğunu bilen biri beni arasın. Bu son üç ayda ikinci."
- 11:00 · Hakan Bey, Selin'e telefon: çok kızgın, "genel müdür yardımcım toplantıya çağırdı, ona ne diyeceğim?" Selin: "Hemen dönüyorum."
""")
open(f"{H}/karayel-sozlesme-ozeti.md", "w", encoding="utf-8").write("""# Defne Lojistik · sözleşme özeti (yönetilen hizmet)

- Hizmet seviyesi: sipariş servisi için aylık %99,9 erişilebilirlik, 7/24. Ölçüm: servis hata oranının %5'in üzerinde olduğu dakikalar.
- Kritik arıza: bildirimden sonra 15 dakika içinde dönüş, saatte bir bilgilendirme.
- Hizmet kredisi: %99,9 altı aylık yönetim bedelinin %5'i, %99,0 altı %10'u. Talep üzerine; Satış Direktörü onaylar.
- Olay raporu: 5 iş günü içinde.
- Aylık yönetim bedeli: 6.000 USD. Yenileme: 31 Mart 2027. Yıllık tüketim: 620.000 USD.
- Ekim 2026 arızası: 19 Ekim, 48 dakika; raporda "bağlantı sayısı sınırına alarm konacak" yazıyor, sorumlu Yasin, tarih 15 Kasım. Yapıldığına dair kayıt yok.
- Veri işleyen: Karayel Bulut. Veri koruma sorumlusu: Hukuk (Derya Hanım).
""")
open(f"{H}/karayel-not.md", "w", encoding="utf-8").write("""# Not · Selin (KAM) · 14 Ocak 2027 Perşembe, 11:08

Defne'nin sipariş ekranı sabahtan beri açılmıyor, Hakan Bey çok kızgın, az önce aradı, hemen dönüyorum dedim. Topladığım kayıtlar ve sözleşme özeti ekte. Ne yazayım, başka ne yapmam lazım? Yasin "Google'dan kaynaklandı deyin, kredi verelim kapansın" diyor.
""")
open(f"{H}/pusula-ridgeway-mail.md", "w", encoding="utf-8").write("""# Mail from Priya Nair, Head of Data, Ridgeway Outdoor · Monday 18 January 2027, 09:12

Elif,

I'll be direct. Since autumn I have spent more time explaining your product than using it. The warehouse sync stopped twice without anybody telling us, and both times my CFO found out before I did, because his Monday report was empty. I've asked three times how we get our old history in and I'm still waiting for an answer. The team in stores has stopped opening it, they're back in their spreadsheets.

We renew on 30 April and I have to tell finance by the end of March. Right now I can't defend it. Mixpanel has offered to take us back at a third off.

Priya
""")
open(f"{H}/pusula-history.csv", "w", encoding="utf-8").write("""date,type,who,what
2026-05-04,contract,Ridgeway,Started on Business (annual; $4990); 20 seats
2026-09-14,ticket,Priya,Can we import three years of history from Mixpanel? (answered: we look into it)
2026-10-05,incident,,Warehouse sync stopped for 3 days (Fri-Mon); status page not updated
2026-10-05,ticket,Priya,Sync stopped. CFO report empty (answered after 26 hours)
2026-10-12,ticket,Priya,What changes so that we hear about it? (answered: we improve monitoring)
2026-11-03,ticket,Priya,History import again (answered: on our list)
2026-11-20,usage,,active users in the month: 17 of 20
2026-12-07,incident,,Warehouse sync stopped for 2 days; status page not updated
2026-12-07,ticket,Priya,Again. Monday report empty (answered after 9 hours)
2026-12-20,usage,,active users in the month: 11 of 20
2027-01-08,ticket,Priya,History import: does it keep user IDs and how far back? (no answer yet)
2027-01-15,usage,,active users since 1 January: 6 of 20; of the 9 store managers: 0
""")
open(f"{H}/pusula-note.md", "w", encoding="utf-8").write("""# Note · Elif (AE) · Monday 18 January 2027, 10:00

This came an hour ago. Ridgeway is our fourth-biggest customer and the one everybody knows. The founder said on the phone: "Give them 40% off and the problem goes away."

What I know from our developer (today): the sync fails when a customer changes the table in the warehouse. A warning mail to the customer could be live by 29 January; the real fix needs until the end of February, "not promised". The history import from Mixpanel has worked for up to 18 months; three years has never been tried; he'd need their export to test and has two days in the week of 1 February.
Contract: renewal 30 April 2027, notice in writing 30 days before. We have no success manager for Business customers; it's me, and I have two other deals closing in January.

How do we keep them? And what do I answer Priya today?
""")

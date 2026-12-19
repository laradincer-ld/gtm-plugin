# Kadans: Trakya üretim, sinyal tabanlı · başlangıç 28 Aralık 2026

Poyraz Veri · BDR: Deniz · Hazırlandı: 2026-12-24 (Perşembe) · Girdiler: hook-research-trakya-2026-12-23.md, Poyraz company context (2026-11-20) · Takip: takip-adimlar.csv, takip-kisiler.csv, takip-ret-listesi.csv (Google Sheets'e elle aktarılacak)

## Özet

**Biçim (başlangıç varsayımı, test edilecek):** 7 temas, 17 iş günü, 28 Aralık Pazartesi ile 20 Ocak Çarşamba arası. 4 e-posta, 1 LinkedIn bağlantı isteği, 7 Ocak'ta arama, 14 Ocak'ta bağlantı kabul edildiyse LinkedIn mesajı, edilmediyse ikinci arama. Yılbaşı haftasında yalnızca ilk e-posta ve bağlantı isteği var, ağırlık 4 Ocak'tan sonra.

**Hedef:** 15 dakikalık ilk görüşme. Olumlu yanıt Marmara Bölge AE'sine devredilir.

**Kim, ne zaman:** Çorlu Kablo (Emre Aydın), Babaeski Plastik (Selin Kaya), Ergene Tekstil (Burak Şen). Üçü de araştırmada "Gönder", üçü de 28 Aralık'ta başlıyor. Bekleyen yok.

**Gönderime hazır:** Gönderim (Gmail'den elle, günde en çok 30 dış e-posta) ve ret süreci (ret satırı, HubSpot "Do not contact") context'te tanımlı. 28 Aralık sabahı ilk e-postadan önce iki kontrol:
1. HubSpot'ta üç hesabın sahip, son temas ve Do not contact alanları. CRM bu oturumda bağlı değildi, bu kontroller yapılmadı. Son çıktı 21 Aralık tarihli.
2. Ergene ilanını kariyer.example'da bir kez aç. Kalkmışsa ilk cümlenin geçmiş zamanlı hâli aşağıda ve tabloda.

**Ergene notu:** İlanı şirketin kendi sayfasında değil kariyer.example'da gördüğünü kaydettim. Kanca bu tek kaynağa dayanıyor, ikinci kaynak yok, karar (Gönder) değişmiyor. Mesaj yalnızca ilanda yazanı söylüyor. Nerede gördüğünü ya da işe alımın sürdüğünü söylemiyor.

**İstekten dışarıda kalan bir şey yok.** Bilerek kullanılmayanlar: "yedekleme maliyetini %30 düşürür" (context'te hipotez, kanıt 0), rakip notları (hipotez), Ergene forum yorumu (doğrulanmamış), Babaeski'deki görev değişikliğinin HubSpot kaydı (iç veri).

---

## 1. Giriş ve dışlamalar

- **Giriş kuralı:** hook-research'te "Gönder" olan hesap, araştırmadaki kişiyle. Bu partide "Önce doğrula" ve "Gönderme" yok.
- **Dışlama kontrolleri** (mevcut müşteri, açık fırsat ya da başka sahip, son 60 günde temas, Do not contact, ICP): araştırmada HubSpot çıktısıyla geçti, ama çıktıda sahip ve son temas alanları yoktu. Bu kadans bunları yeniden kontrol edemedi, bu yüzden 1. adımdan önce HubSpot'a bakılıyor.

| Hesap | Kişi | Kanca (28 Aralık'taki yaşı) | Kanca geçerlilik sonu |
| --- | --- | --- | --- |
| Çorlu Kablo | Emre Aydın, BT Müdürü | Kendi paylaşımı, 2026-12-12 (16 gün) · Çerkezköy tesisi, 2026-12-08 (20 gün) | 2027-02-10 |
| Babaeski Plastik | Selin Kaya, BT Müdürü | Göreve başlama, 2026-12-01 (27 gün) · "ilk 90 gün" paylaşımı, 2026-12-03 (25 gün) | 2027-02-01 |
| Ergene Tekstil | Burak Şen, BT Altyapı Yöneticisi | İlan, 2026-11-20 (38 gün), 23 Aralık'ta kariyer.example'da yayında | 2027-02-18 |

Kadans 20 Ocak'ta bitiyor, bütün eşiklerden önce.

**Girmeyenler** (radar ve araştırma bölüm 3, değişiklik yok): Tekirdağ Lojistik (müşteri), Silivri Ambalaj (Do not contact, Ret listesine yazıldı), Çerkezköy Metal (açık fırsat), Saray Seramik (BDR-2'nin, son temas 25 Kasım), Edirne Mobilya (ICP dışı), Trakya Lojistik Kümesi (şirket değil), Lüleburgaz Gıda ve Muratlı Otomotiv (beklemede), Kırklareli Cam ve Hayrabolu Un (olay yok).

## 2. Biçim ve sınırlar

- **Tür:** sinyal tabanlı outbound (tarihli olaylar: ikinci tesis ve BT Müdürü'nün paylaşımı, yeni BT Müdürü, ilan). Başlangıç biçimi 5-7 temas, 3'ü ilk 5 iş gününde. Burada G1, G2 ve G5; arada yılbaşı var.
- **Sınırlar:** kişi başına en çok 7 temas (context) → 7. Aynı kişiye iki e-posta arasında en az 2 iş günü (context) → en kısa aralık 4 iş günü. İlk 10 iş gününde en çok 3 e-posta (skill varsayılanı) → 3. Kişi başına günde tek temas.
- **Kanallar:** hepsi elle. E-posta Gmail'den, sekans aracı yok. Aramalar context'teki bloklarda: Salı ve Perşembe 10:00-12:00.
- **Saat:** alıcıların hepsi Türkiye'de (UTC+3, pencerede saat değişikliği yok). E-postalar mesai içinde. Gönderim saati şimdilik test konusu değil.
- **Hesapta tek kişi var.** İkinci kişi eklenirse varsayılan: birinden olumlu yanıt gelince diğerleri durur.

## 3. Adım planı

| # | İş günü · tarih | Kanal · görev | Bu adımın nedeni | Çağrı | Slot |
| --- | --- | --- | --- | --- | --- |
| 1 | G1 · 28 Ara Pzt | E-posta · taslak | Kanca | 15 dk, somut saat | Hesabın açı satırı |
| 2 | G2 · 29 Ara Sal | LinkedIn · bağlantı isteği | Konu üzerinden bağlantı, satış yok | Bağlantı | Paylaşım konusu ya da rol |
| 3 | G5 · 4 Oca Pzt | E-posta · 1. adıma yanıt | Persona derdinin 1. adımda sorulmayan yarısı | "Uygunsa perşembe sabah arayayım" | Soru |
| 4 | G8 · 7 Oca Per 10:00-12:00 | Telefon · arama | 3. adımdaki soruyu canlı sormak | Konuşma | Soru |
| 5 | G10 · 11 Oca Pzt | E-posta · yeni konu | Kanıt (anonim lojistik vakası) | 15 dk, somut saat | Bağ cümlesi |
| 6 | G13 · 14 Oca Per | LinkedIn mesajı ya da Telefon 10:00-12:00 | Zamanlama sorusu (Ergene: yönlendirme) | Tek soru | Soru |
| 7 | G17 · 20 Oca Çar | E-posta · 5. adıma yanıt | Saygılı kapanış | Kapı açık | Kapanış cümlesi |

**Her adımdan önce:** Ret listesine bak. Gmail'de kişinin şirket alan adıyla ve iki konu satırıyla ara: yanıt, ret, bounce, otomatik yanıt ya da toplantı var mı. HubSpot'ta sahip ya da fırsat değişti mi. Biri varsa adım yapılmaz, 5. bölüme göre işlenir. 1. adımdan önce ayrıca Özet'teki iki kontrol.

## 4. Taslaklar

Ses context'teki örnek mesajlardan: kısa (ilk temas 40-50 kelime, takip 15-20), "Merhaba <Ad> Bey/Hanım," ile açılış, "Sevgiler, Deniz" ile kapanış, somut gün ve saat, ünlem yok. "Deniz"in altına Gmail'deki kurumsal imzan (ad soyad, unvan, Poyraz Veri) gelir. Her e-postanın en sonunda context'teki ret satırı var: "Bu konuda yazmamı istemezseniz yanıtlamanız yeterli." Aşağıda tekrar yazılmadı, tablodaki metinlerde var.

Önerilen saatler senin 15 dakikalık görüşmelerin, arama bloklarına denk gelmiyor. Takviminde doluysa göndermeden değiştir.

### Adım 1 · İlk e-posta

**Çorlu Kablo · Emre Aydın** · Konu: İki tesis arası yedekleme

> Merhaba Emre Bey,
>
> Çerkezköy tesisinden sonra sırada iki tesis arasında yedekleme olduğunu yazmışsınız. Yedekler iki tesisten birinde mi duracak?
>
> Biz yedeği Türkiye'de iki ayrı veri merkezinde tutuyoruz, geri dönüşü de yılda iki kez birlikte test ediyoruz. Yılbaşından sonra, 5 Ocak Salı 14:00'te 15 dakika konuşabilir miyiz?
>
> Sevgiler,
> Deniz

Kaynak: Emre Aydın'ın paylaşımı (2026-12-12, linkedin.example/posts/emre-aydin-1208) ve şirketin haberi (2026-12-08). Tesis ya da yeni çalışanlar için tebrik yok, konu doğrudan yedeğin yeri. Paylaşımın tarihi mesajda geçmiyor (adresteki "1208" farkı bu yüzden önemsiz).

**Babaeski Plastik · Selin Kaya** · Konu: Geri dönüş testi

> Merhaba Selin Hanım,
>
> İlk 90 gününüzde önceliğinizin veri güvenliği ve iş sürekliliği olduğunu yazmışsınız. Babaeski Plastik'te yedekten geri dönüş en son ne zaman denendi?
>
> Biz yedeği Türkiye'de iki ayrı veri merkezinde tutuyoruz, geri dönüşü de yılda iki kez birlikte test ediyoruz. 6 Ocak Çarşamba 10:00'da 15 dakika konuşabilir miyiz?
>
> Sevgiler,
> Deniz

Kaynak: Selin Kaya'nın paylaşımı (2026-12-03, linkedin.example/posts/selin-kaya-1203). "Yeni görevinizde başarılar" gibi bir giriş yok. HubSpot'taki görev değişikliği kaydı anılmıyor.

**Ergene Tekstil · Burak Şen** · Konu: Yılda iki geri dönüş testi

> Merhaba Burak Bey,
>
> BT Altyapı Uzmanı ilanınızda yılda en az iki geri dönüş testi geçiyor. Biz de geri dönüşü müşterilerimizle yılda iki kez birlikte test ediyoruz, yedeği de Türkiye'de iki ayrı veri merkezinde tutuyoruz.
>
> 6 Ocak Çarşamba 14:00'te 15 dakika konuşabilir miyiz?
>
> Sevgiler,
> Deniz

İlan 28 Aralık sabahı yayında değilse ilk cümle: "Kasım'da yayımladığınız BT Altyapı Uzmanı ilanında yılda en az iki geri dönüş testi vardı." Kaynak: kariyer.example/ilan/ergene-bt-altyapi (ilan 2026-11-20, 23 Aralık'ta yayında görüldü). "Hâlâ işe alım yapıyorsunuz" ya da "pozisyon boş" denmez. Açı uzmanın yerine geçmeyi değil, birlikte yapılan testi öne çıkarıyor. Forum yorumu kullanılmıyor.

### Adım 2 · LinkedIn bağlantı isteği (not olarak, satış yok)

- Çorlu: "Merhaba Emre Bey, iki tesis arası yedekleme üzerine yazdıklarınızı okudum. Bağlantıda olalım isterim."
- Babaeski: "Merhaba Selin Hanım, veri güvenliği ve iş sürekliliği üzerine paylaşımınızı okudum. Bağlantıda olalım isterim."
- Ergene (kişi kancası yok, rol üzerinden): "Merhaba Burak Bey, Trakya'daki üretim firmalarında yedekleme ve felaket kurtarma üzerine çalışıyorum. Bağlantıda olalım isterim."

### Adım 3 · Takip (1. adımın e-postasına yanıt, aynı konu)

> Merhaba {Ad Bey/Hanım},
>
> Kısa bir soru: {soru} Uygunsa perşembe sabah arayayım.
>
> Sevgiler,
> Deniz

- Çorlu: "Çerkezköy devreye girdikten sonra geri dönüşü denediniz mi?"
- Babaeski: "yedekler şu an üretimle aynı binada mı duruyor?"
- Ergene: "yedekleriniz şu an nerede duruyor, tesis dışında bir kopyası var mı?"

### Adım 4 · Arama (7 Ocak Perşembe, 10:00-12:00)

- **Açılış:** "Merhaba {Ad Bey/Hanım}, Poyraz Veri'den Deniz. Pazartesi kısa bir soru yazmıştım, onun için arıyorum. İki dakikanız var mı, uygun değilse sonra arayayım."
- **Soru:** 3. adımdaki soru.
- **Sesli mesaj (20 saniye civarı):** "Merhaba {Ad Bey/Hanım}, Poyraz Veri'den Deniz. {konu} hakkında kısa bir sorum vardı. Pazartesi kısa bir not daha yazacağım. İyi günler." {konu}: Çorlu "İki tesis arası yedekleme", Babaeski ve Ergene "Yedeklerin nerede durduğu".

Telefonda "beni aramayın" her kanal için ret sayılır. Tam arama sayfası (itiraz ve cevabı dahil) arama bloğu işi.

### Adım 5 · Kanıt (yeni e-posta) · Konu: Geri dönüş testi örneği

> Merhaba {Ad Bey/Hanım},
>
> Adını veremiyorum ama bir lojistik müşterimizde geri dönüş testi 4 saatten 50 dakikaya indi. {bağ cümlesi ve saat}
>
> Sevgiler,
> Deniz

- Çorlu: "İki tesisli yapınızda testin nasıl kurulacağını 13 Ocak Çarşamba 14:00'te 15 dakika konuşabilir miyiz?"
- Babaeski: "Babaeski için benzer bir testi 13 Ocak Çarşamba 10:00'da 15 dakika konuşabilir miyiz?"
- Ergene (gövde farklı): "İlanınızdaki test şartına en yakın örneğimiz şu: adını veremiyorum ama bir lojistik müşterimizde geri dönüş testi 4 saatten 50 dakikaya indi. 15 Ocak Cuma 14:00'te 15 dakika konuşabilir miyiz?"

Kanıt izni: anonim, Türkiye, Türkçe, tüm kanallar. Firma adı verilmez, sorulsa da verilmez, alıcının o firmayı tanıdığı ima edilmez.

### Adım 6 · Zamanlama ya da yönlendirme sorusu (14 Ocak Perşembe)

Bağlantı kabul edildiyse yalnızca LinkedIn mesajı, edilmediyse yalnızca arama (10:00-12:00). İkisi birden değil.

- **LinkedIn mesajı:** "Merhaba {Ad Bey/Hanım}, bağlantı için teşekkürler. {soru} {son cümle}"
- **Arama:** açılış "Merhaba {Ad Bey/Hanım}, Poyraz Veri'den Deniz. Yedekleme konusunda yazmıştım. İki dakikanız var mı, uygun değilse sonra arayayım." · soru aynı · sesli mesaj "Merhaba {Ad Bey/Hanım}, Poyraz Veri'den Deniz. {sesli mesaj cümlesi} Uygun olduğunuzda e-postama yanıt verebilirsiniz. İyi günler."

| Hesap | Soru | Son cümle (LinkedIn) | Sesli mesaj cümlesi |
| --- | --- | --- | --- |
| Çorlu | İki tesis arası yedekleme kararı ocakta mı netleşiyor, yoksa daha ileride mi? | Ona göre yazayım. | Yedekleme konusunu ne zaman konuşmanın doğru olacağını sormak için aradım. |
| Babaeski | Yedekleme tarafına bakmak takviminizde ne zaman var? | Ona göre yazayım. | Yedekleme konusunu ne zaman konuşmanın doğru olacağını sormak için aradım. |
| Ergene | Yedekleme ve geri dönüş testleri sizin ekibinizde mi, yoksa başka birinin masasında mı? | Doğru kişiye yazmak istiyorum. | Yedekleme konusunda doğru kişiyle konuştuğumdan emin olmak için aradım. |

Ergene'de yönlendirme sorusu soruluyor, çünkü BT'de kararı kimin verdiği araştırmada doğrulanmadı.

### Adım 7 · Kapanış (5. adımın e-postasına yanıt, aynı konu)

> Merhaba {Ad Bey/Hanım},
>
> {kapanış}
>
> Sevgiler,
> Deniz

- Çorlu: "Bu konuyu şimdilik kapatıyorum. İki tesis arası yedekleme kararı yeniden gündeme gelirse bana buradan ulaşabilirsiniz."
- Babaeski: "Bu konuyu şimdilik kapatıyorum. Geri dönüş testi gündeminize girdiğinde bana buradan ulaşabilirsiniz."
- Ergene: "Bu konuyu şimdilik kapatıyorum. Test takvimi konuşulurken tesis dışı bir kopya gündeme gelirse bana buradan ulaşabilirsiniz."

Kadans yanıtsız biterse aynı kişiye 60 gün yeni kadans yok, yeni bir kanca çıkmadıkça.

## 5. Çıkış kuralları

| Ne oldu | Ne yapılır |
| --- | --- |
| Olumlu yanıt, görüşme kabulü (hangi kanaldan olursa) | Kalan bütün adımlar durur. Toplantı Marmara Bölge AE'si ile alınır, devir notu toplantıdan en az 1 iş günü önce. HubSpot aşaması "Toplantı planlandı" (sen işlersin). Kabul ölçütleri: BT karar vericisi ya da etkileyicisi katılıyor, 200+ çalışan, yedekleme ya da felaket kurtarma ihtiyacı konuşuldu, tarih 30 gün içinde. |
| Yönlendirme ("bunu X yürütüyor") | Bu kişi durur. Adı verilen kişi HubSpot kontrolünden sonra 1. adımdan girer, gerekçesi yönlendirme. Adres tahmin edilmez. |
| Şimdi değil | Durur. Verdiği tarih Kişiler'de yeniden bakış tarihi olur. Tarih vermediyse yeni kanca çıkana kadar yeni kadans yok. |
| Olumsuz | Durur, neden HubSpot'a yazılır. Soru sormadıysa karşı e-posta yok. |
| Ret (e-posta, telefon ya da LinkedIn) | Bütün kanallar hemen durur. Ret listesine tarih ve kanalla, HubSpot'ta "Do not contact". |
| Otomatik yanıt (izin) | Dönüş tarihi + 1 iş günü durur, sonra kalan adımlar aralıklarını koruyarak kayar. Kayma bir adımı kanca geçerlilik sonunun ötesine iterse o adım yeniden yazılır. Yılbaşı haftasında beklenir. |
| Bounce | O adrese e-posta durur. Doğrulanmış adres istenir, tahmin edilmez. LinkedIn ve arama sürer. |
| Yanlış kişi ya da şirketten ayrılmış | Durur. Rol doğrulanmış bir kişiyle yeniden girebilir. |
| Yanıtsız çıkışlar | HubSpot'ta başka sahip ya da açık fırsat çıkarsa, hesap müşteri olursa durur ve sahibine bırakılır. Şirketten şikâyet ya da şirket düzeyinde ret o hesapta herkesi durdurur. |

[[KARAR: fiyat, indirim ya da sözleşme şartı sorulursa e-postada yanıtlanmaz, görüşmeye bırakılır · sahibi: Marmara Bölge AE; indirim %5'e kadar satışçı, %5-15 Satış Müdürü, üstü Genel Müdür]]

## 6. Takvim ve yük

- 1 Ocak 2027 Cuma (Yılbaşı) iş günü sayımından çıkarıldı. Ona denk gelen adım yok, kayan tarih yok.
- 31 Aralık resmî yarım gün değil ama yıl sonu olduğu için adım konmadı.
- Pencerede başka resmî tatil yok. 2027 Ramazan Bayramı Mart'ta, pencerenin dışında.

| Tarih | E-posta | LinkedIn | Arama |
| --- | --- | --- | --- |
| 28 Ara Pzt | 3 | | |
| 29 Ara Sal | | 3 istek | |
| 4 Oca Pzt | 3 | | |
| 7 Oca Per | | | 3 (10:00-12:00) |
| 11 Oca Pzt | 3 | | |
| 14 Oca Per | | mesaj ve arama toplam 3 | (10:00-12:00) |
| 20 Oca Çar | 3 | | |

Kapasite: günde en çok 25 e-posta (context), posta kutusu sınırı günde 30. Bu kadansın payı günde en çok 3 e-posta ve 3 arama. Başka işlerle birlikte sınır aşılırsa bu kadansın adımları değil, yeni girişler kaydırılır.

## 7. Takip tablosu

- **Adımlar:** hesap ve adım başına bir satır (21 satır), metinler doldurulmuş. Durum sırası: bekliyor → taslak hazır → gönderildi ya da yapıldı; ya da atlandı, durdu.
- **Kişiler:** kişi başına bir satır. Durum, yeniden bakış tarihi, kanca geçerlilik sonu, LinkedIn bağlantı durumu ve yanıt aramak için iki e-posta konusu.
- **Ret listesi:** Silivri Ambalaj'ın HubSpot Do not contact kaydıyla (2026-10-02) başlıyor. Her işten önce okunur.
- Tabloda e-posta adresi ve telefon yok. Alıcıyı Gmail'de sen eklersin. İstersen kendi sütununu açarsın.
- Gmail bu oturumda bağlı değildi. Metinleri tablodan kopyalayıp Gmail'e yapıştırırsın.

## 8. Açık sorular

1. Önerdiğim saatler (5 Ocak 14:00, 6 Ocak 10:00 ve 14:00, 13 Ocak 10:00 ve 14:00, 15 Ocak 14:00) takviminde boş mu? 15 dakikalık görüşmeyi örnek mesajlardaki gibi senin yaptığını varsaydım. AE'nin katılması gerekiyorsa saatleri onun takvimine göre değiştir.
2. Gmail imzan ad soyad, unvan ve Poyraz Veri'yi içeriyor mu? İçerdiğini varsaydım.

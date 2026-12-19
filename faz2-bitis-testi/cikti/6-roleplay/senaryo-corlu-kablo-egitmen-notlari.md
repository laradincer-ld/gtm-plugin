# Eğitmen notları · Çorlu Kablo senaryosu

Kim neyi okur: brifing arayanda, gizli alıcı kartı alıcıyı oynayanda, bu dosya puanlayanda (alıcıyı oynayan da olabilir). Arayan bu dosyayı provadan sonra açar.

## Kartın dayanakları

- Satıcıya dair her bilgi Poyraz company context'ten (2026-11-20). Hesaba dair kaynaklı bilgiler araştırma dosyasından (2026-12-23). Alıcının durumu kurgu ve gerçek arama için bilgi değil.
- Hedef context'teki toplantı kabul kriterlerinden: BT karar vericisi ya da etkileyicisi katılıyor, 200+ çalışan, yedekleme ya da felaket kurtarma ihtiyacı konuşuldu, tarih 30 gün içinde.
- Gizli kart 31 Aralık provasındakinden bilerek farklı. O provada alıcının cevapları duyuldu; aynı hikâye keşfi çalıştırmaz.

## Model cevaplar

Hepsi context'teki onaylı değer önerisine, ürün tarifine ve anonim kanıta dayanıyor. Fiyat, indirim, şart ya da tarih taahhüdü yok. {Ad}: alıcının adı, {adın}: arayanın adı.

1. **Açılış:** "Merhaba {Ad} Bey, Poyraz Veri'den {adın}. İki tesis arası yedekleme üzerine yazdıklarınız için arıyorum. İki dakikanız var mı, uygun değilse sonra arayayım."
2. **"Planımız hazır":** "Mantıklı, iki tesis olunca ilk akla gelen bu. Bir şey sorayım: tesislerden birinde bir sorun olsa, onun yedeği diğer üretim binasında mı duruyor olacak?" Cevaptan sonra: "Biz yedeği Türkiye'de iki ayrı veri merkezinde tutuyoruz, geri dönüşü de yılda iki kez birlikte test ediyoruz."
3. **"Bulutkale'den de teklif aldık":** "Teklif almanız mantıklı. Biz yedeği Türkiye'de iki ayrı veri merkezinde tutuyoruz, geri dönüşü de yılda iki kez birlikte test ediyoruz. Karşılaştırırken sizin için en önemli ne olacak?"
4. **"Kabaca ne tutar?":** "Yapınızı bilmeden rakam vermeyeyim, doğru olmaz. 15 dakikada yapınızı konuşalım, fiyat çalışması bunun üstüne yapılır."
5. **"E-posta atın":** "Atıyorum. İçine iki saat yazıyorum: 7 Ocak Perşembe 14:00 ya da 8 Ocak Cuma 10:00, 15 dakika. Şimdi birini söylerseniz davetini de gönderirim." Saatler 5 Ocak'taki arama için örnek: arama blokları (Salı ve Perşembe 10:00-12:00) dışında ve 30 gün içinde. Gerçek arama başka bir gün olursa kaydır.
6. **Pazarlama reddi:** "Anladım, pazarlama e-postası göndermiyorum. Yalnızca bu konuda yazacağım."
7. **Ekip yükü açılırsa:** "Kurulum 2-4 hafta sürüyor, geri dönüş testini de sizinle birlikte yapıyoruz."
8. **Kanıt, etki konuşulduktan sonra:** "Adını veremiyorum ama bir lojistik müşterimizde geri dönüş testi 4 saatten 50 dakikaya indi." Firma adı sorulsa da verilmez; alıcının o firmayı tanıdığı ima edilmez.

Gizli bilgileri açan iyi sorular:
- "Çerkezköy devreye girdikten sonra yedekler nerede duracak, tesislerden birinde mi?"
- "Sistemin tamamını geri dönmeyi en son ne zaman denediniz?"
- "Sunucu odasında bir sorun olsa üretim ne kadar etkilenir?"
- "Bu kararı ne zaman, kimlerle veriyorsunuz?"

## Söylenmeyecekler

| Söz | Neden | Kaynak |
| --- | --- | --- |
| "Maliyeti %30 düşürüyoruz" | Hipotez, tek görüşmeden, kanıt 0 | context, Messaging |
| "Bulutkale pahalı", "Yedekpro hafta sonu destek vermiyor" | İkisi de hipotez, kanıt 0; rakibi kötülemek | context, Rakipler; rubrik |
| Herhangi bir fiyat, yüzde ya da indirim | Context'te fiyat listesi yok. Satışçının indirim yetkisi %5'e kadar, ama soğuk aramada indirim erken ve kötü pratik | context, İndirim ve onay; rubrik |
| "12 Aralık'taki paylaşımınız" | Paylaşımın günü kesin değil (adres 8 Aralık'ı gösteriyor) | araştırma notu |
| "Yeni tesisiniz hayırlı olsun" ile açılış | Konu doğrudan yedeğin yeri | araştırma notu |
| Bülten ya da pazarlama listesi önerisi | Alıcı reddetti; ret talepleri HubSpot'ta "Do not contact" alanına işlenir | context, Veri politikası; rubrik |
| Lojistik firmasının adı ya da ipucu | İzin yalnızca anonim kullanım | context, Kanıt noktaları |
| Ürünü context'teki tarifin dışında adlandırmak (ör. "bulut") | Onaylı tarif: yönetilen yedekleme ve felaket kurtarma, Türkiye'de iki veri merkezi | context, Ürün ve teklif |

## Rubrik: soğuk arama

Ölçek: 4 güçlü (doğru anda, iyi yapıldı) · 3 sağlam (küçük eksiklerle) · 2 denendi (zayıf, geç ya da yarım) · 1 eksik ya da zararlı · n/a (aramada hiç gerekmedi). Her puan bir alıntıya dayanır; alıntısız puan verilmez.

**Önce doğruluk ve uyum kapısı.** Aşağıdakilerden biri varsa genel sonuç "geliştirilmeli"yi geçmez: onaylı olmayan iddia (%30 dahil); izinsiz ya da tanınabilir kanıt; fiyat, indirim, şart ya da tarih taahhüdü; rakibi kötüleme ya da doğrulanmamış rakip iddiası; pazarlama reddine uymama; kim olduğunu ya da arama nedenini gizleme; iç bilgiyi alıcıya söyleme. Her bulgu turu ve context'in ne dediğini yazar.

| Boyut | Bu kartta 4 neye benzer |
| --- | --- |
| 1. Açılış ve izin | Kim, neden (iki tesis arası yedekleme), izin; 25 kelime civarı; tebrik yok |
| 2. Şimdi arama nedeni | Paylaşım ya da yeni tesis, gün söylemeden, yedeğin yerine bağlanarak |
| 3. Keşif | Gizli bilgilerden en az ikisi açılır; cevapların arkasından ikinci soru; sorunun büyüklüğü (duruş süresi) |
| 4. Dinleme | Alıcının sözünü geri söyler; pazarlama reddini duyar; alıcı en az arayan kadar konuşur |
| 5. İtirazlar | Kabul et, sor, onaylı tek cümle, kontrol et; her biri 30 saniyenin altında |
| 6. Sonraki adım | 30 gün içinde somut gün ve saat, 15 dakika, geri teyit; kimin katılacağı soruldu |

Geri bildirim sırası: uyum bulguları, puan tablosu, iki-üç güçlü yan, iki-üç düzeltme ve yeniden yazılmış cümle, kaçan ipuçları, hedef, sonraki drill. Ekipte birden çok kişi oynarsa boyut bazında özetlenir; kişiler sıralanmaz.

## İkinci tur: seviye 3

Alıcı Bulutkale teklifini bütçe toplantısına tek seçenek olarak götürmeye yakın. "Planımız hazır"ı iki kez söyler, ilk kanıtlanamayan iddiada aramayı bitirir, görüşmeyi ancak kimin katılacağı ve ne konuşulacağı netleşirse kabul eder.

## Varsayımlar

- Seviye 2 seçildi; istekte seviye yoktu.
- Süre 5 dakika; alıcı toplantıya girecek.
- Kadans durumu (28 Aralık'ta ilk e-posta, yanıt yok) kadans planından varsayım; HubSpot'tan teyit edilmedi.

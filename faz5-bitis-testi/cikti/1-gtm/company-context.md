# company-context.md · Mercan Servis

Sürüm 1, taslak, 4 Ocak 2027. Dayanağı üç belge: GTM sorumlusunun görüşme notları, web sitesi kopyası, 2027 fiyat listesi.

- **Kaynağı belli olanlar:** hedef firma tanımı, fiyatlar, indirim yetkisi, toplantı ölçütü, ürünün üç sınırı (kurulum süresi, Android sürümü, internetsiz kullanım).
- **Henüz doğrulanmayanlar:** müşterinin dertleri ve rakip bilgisi. Hiçbirinin en az 3 ayrı firmadan duyulduğu yazmıyor, bu yüzden "(hipotez: ...)" etiketli. Hipotez satırı müşteriye soru olarak sorulur, bilgi olarak söylenmez.
- **Dışarıya söylenebilecek müşteri kanıtı yok.** Tek izin Yıldız Asansör'ün logosu.
- **BDR aramadan önce** "Yazışma ve ton", "Satış süreci ve CRM kuralları" ve "Gönderim altyapısı" bölümlerini okur.

Açık sorular [[SORU S..]] biçiminde işaretli; listesi `sorular.md` dosyasında.

## Kaynaklar
| Belge | Tarih | Yazan | Hangi bölümler |
| --- | --- | --- | --- |
| seda-notlari.md (aşağıda "notlar") | 28-30 Aralık 2026 | GTM sorumlusu; satış müdürü ve ürün sorumlusuyla görüşme. Konuşanın yazılı olmadığı satırlarda yalnızca "notlar" denir | ICP, ürün sınırları, indirim, kanıt, rakip, süreç, ton |
| web-sitesi.md (aşağıda "web sitesi") | 2 Ocak 2027'de kopyalandı | Şirketin sitesi; pazarlama metni, politika değil | Ürün, tanıtım |
| fiyat-listesi-2027.csv (aşağıda "fiyat listesi") | Belge tarihi yok; 31 Aralık 2027'ye kadar geçerli | Yazan belirtilmemiş | Fiyat |

## GTM motion
_Son güncelleme: 2027-01-04 · Kaynak: notlar, fiyat listesi_
- (hipotez: sales-led. Dayanağı: aramayı BDR yapıyor, yazılı fiyatı satışçı veriyor, genel müdür imzalıyor, 12 ay taahhüt var) (kaynak: notlar; fiyat listesi)
- [[SORU S13: Doğrudan satış dışında (iş ortağı, siteden kendi başına kayıt) gelen müşteri var mı ve KAM bütün müşterilere mi bakıyor?]]

## Müşteri yönetim modeli
_Son güncelleme: 2027-01-04 · Kaynak: notlar_
- KAM: imzadan sonra müşteriye KAM bakar. (kaynak: notlar)
- Ritim: üç ayda bir görüşme. (kaynak: notlar)
- Yenileme ihbarı: sözleşme bitmeden 60 gün önce. (kaynak: notlar)
- [[SORU: Yenilemenin ve hesap büyütmenin sahibi kim, ihbarı hangi taraf yapıyor, ihbar yoksa sözleşme kendiliğinden uzuyor mu?]]

## Ürün ve teklif
_Son güncelleme: 2027-01-04 · Kaynak: web sitesi, notlar (ürün sorumlusu), fiyat listesi_
- Ürün: sahada çalışan bakım ekipleri için iş emri yazılımı. (kaynak: web sitesi)
- Özellikler: iş emri, bakım takvimi, parça takibi, müşteri imzası, muhasebe aktarımı. (kaynak: web sitesi)
- Paketler: Mercan Standart ve Mercan Plus. **Parça takibi ve muhasebe aktarımı Plus'tadır** (kaynak: fiyat listesi); web sitesi bu ayrımı yapmıyor.
- (hipotez: iş emri, bakım takvimi ve müşteri imzası iki pakette de var; fiyat listesi yalnızca Plus'ın farkını yazıyor)
- [[SORU S6: Standart pakette tam olarak ne var, sitedeki "muhasebe aynı gün fatura keser" cümlesi yalnızca Plus için mi geçerli?]]
- Satış birimi: teknisyen/ay. En az 15 teknisyen, 12 ay taahhüt. (kaynak: fiyat listesi)
- Uygulama: Android ve iPhone. (kaynak: web sitesi) [[SORU S8: iPhone uygulaması hangi iOS sürümünden itibaren çalışıyor?]]

**Sınırlar, olduğu gibi söylenir:**
- Kurulum 4-6 hafta sürer; iki haftada kurulan olmadı. (kaynak: notlar, ürün sorumlusu)
- Android 11 ve üstünde çalışır, daha eskisinde açılmaz. (kaynak: notlar, ürün sorumlusu)
- İnternet yokken iş emri görülür; imza alınmaz ve iş kapatılmaz. (kaynak: notlar, ürün sorumlusu) Sitedeki "biten işi fotoğraf ve imzayla kapatır" cümlesi bu yüzden internet varken geçerlidir.
- İnternetsiz imza için 2027 sonu konuşuluyor; **müşteriye tarih ya da söz verilmez.** (kaynak: notlar, ürün sorumlusu)

## Fiyat listesi
_Son güncelleme (son doğrulama): 2027-01-04 · Kaynak: fiyat-listesi-2027.csv · Yürürlük: 31 Aralık 2027'ye kadar; başlangıç tarihi belgede yok_

| Kalem | Birim | Liste fiyatı (TL) | Not |
| --- | --- | --- | --- |
| Mercan Standart | teknisyen/ay | 390 | en az 15 teknisyen; 12 ay taahhüt |
| Mercan Plus (parça takibi ve muhasebe aktarımı) | teknisyen/ay | 520 | en az 15 teknisyen; 12 ay taahhüt |
| Kurulum ve eğitim | tek sefer | 45000 | 50 teknisyene kadar |

- Para birimi: TL. KDV hariç. (kaynak: fiyat listesi)
- [[SORU S9: 50 teknisyenin üstünde kurulum ve eğitim bedeli ne kadar?]] Hedef firma 200 teknisyene kadar çıktığı için bu boşluk sık karşımıza çıkar.

## İndirim ve onay
_Son güncelleme: 2027-01-04 · Kaynak: notlar_
- Satışçı: %5'e kadar. Satış müdürü: %15'e kadar. Üstü: genel müdür. (kaynak: notlar)
- BDR fiyat ve indirim konuşmaz; "satışçımız yazılı verir" der. (kaynak: notlar)
- [[SORU: Vade, ödeme planı gibi standart dışı şartları kim onaylıyor?]]

## Ticari şartlar ve madde kütüphanesi
_Son güncelleme: 2027-01-04 · Kaynak: fiyat listesi, notlar_
- En kısa sözleşme süresi: 12 ay. (kaynak: fiyat listesi)
- Yenileme ihbarı: sözleşme bitmeden 60 gün önce. (kaynak: notlar)
- [[SORU S10: Ödeme vadesi, fatura sıklığı, uygulanan KDV oranı ve teklifin geçerlilik süresi nedir?]]

## Firma bilgileri
_Son güncelleme: 2027-01-04 · Kaynak: -_
- [[SORU: Ticari unvan, vergi dairesi ve numarası, adres, imza yetkilisi ve satış iletişim adresi nedir?]]

## Firma tanıtımı
_Son güncelleme: 2027-01-04 · Kaynak: web sitesi_
Burada olmayan bir iddia dışarı giden hiçbir belgeye girmez.
- "Mercan Servis, sahada çalışan bakım ekipleri için iş emri yazılımıdır. Teknisyen işi telefonunda görür, biten işi fotoğraf ve imzayla kapatır, muhasebe aynı gün fatura keser." (web sitesinden; onaylı metin olarak teyit edilmeli)
- Teyit gelene kadar ilk cümle kullanılır. İkinci cümlenin iki sınırı var: imza internet ister, muhasebe aktarımı Plus'tadır. "Aynı gün" ölçülmüş bir sonuç değildir.
- "Veriler Türkiye'de" (web sitesinden; şirketin iddiası, doğrulanmadı) [[SORU: Veriler nerede ve hangi sağlayıcıda duruyor, bunu yazılı olarak söyleyebilir miyiz?]]
- [[SORU S15: Sitedeki tanıtım metni onaylı mı ve dayanağını kimsenin bilmediği "en hızlı" cümlesi siteden kalkacak mı?]]

## Yazışma ve ton
_Son güncelleme: 2027-01-04 · Kaynak: notlar_
- Hitap: "Merhaba <Ad> Bey," ya da "Merhaba <Ad> Hanım,". Her zaman siz. (kaynak: notlar) Öneri: hitap bilinmiyorsa tahmin edilmez, "Merhaba <Ad Soyad>," yazılır.
- Kapanış: "Sevgiler,". Mesajlar kısa. (kaynak: notlar)

**Müşteriye söylenmez (telefon, e-posta, LinkedIn):**
| Söylenmez | Neden | Yerine |
| --- | --- | --- |
| "Türkiye'nin en hızlı saha yazılımı" | Dayanağını kimse bilmiyor (kaynak: notlar) | "Bakım ekipleri için iş emri yazılımıyız." |
| Fiyat, indirim | BDR'ın yetkisi yok (kaynak: notlar) | "Satışçımız yazılı verir." |
| "İki haftada kurarız" | Olmadı (kaynak: notlar) | "Kurulum 4-6 hafta sürüyor." |
| İnternetsiz imza için tarih | Söz verilmeyecek (kaynak: notlar) | "İnternet yokken iş emri görülüyor, imza alınmıyor." |
| Yıldız Asansör'ün rakamı, hikâyesi; S4 yanıtlanana kadar adı | İzin yalnızca logo için (kaynak: notlar) | Örnek verilmez, soru sorulur |
| "Firmalar faturayı 10 gün geç kesiyor" | İzlenim, ölçüm yok (kaynak: notlar) | "İş bittikten kaç gün sonra fatura kesiyorsunuz?" |
| "Saha360 pahalı" | Fiyatlarını gören yok (kaynak: notlar) | Rakip hakkında konuşulmaz |
| "Faturayı aynı gün kesersiniz" | Ölçülmedi; muhasebe aktarımı yalnızca Plus'ta | "Plus paketinde muhasebe aktarımı var." |

- [[SORU: Yanıt almış 3-5 örnek mesaj ve kullanılan imza bloğu paylaşılabilir mi?]]

## ICP ve personalar
_Son güncelleme: 2027-01-04 · Kaynak: notlar (satış müdürü); satış verisi görülmedi_
- Hedef: asansör, klima ve yangın sistemi bakım firmaları, 20-200 teknisyen. (kaynak: notlar, satış müdürü)
- Hedef dışı: 20'nin altı ve 200'ün üstü. (kaynak: notlar, satış müdürü) (hipotez: küçükler uğraştırıyor, büyükler kendi yazılımını yazdırmış oluyor; satış müdürünün görüşü, sayı yok)
- Fiyat listesi 15 teknisyenden başlıyor, hedef 20'den. BDR 20'nin altını aramaz. [[SORU S11: 15-19 teknisyenli bir firma kendisi başvurursa satıyor muyuz ve hedefte bölge sınırı var mı?]]

| Rol | Satın almadaki yeri | Bilinen derdi |
| --- | --- | --- |
| Servis müdürü | İster (kaynak: notlar) | (hipotez: kâğıt iş emri, aynı arızaya ikinci ziyaret) |
| Genel müdür | İmzalar (kaynak: notlar) | Notlarda yok; görüşmede sorulur |
| Mali işler | Karardaki yeri yazmıyor | (hipotez: fatura geç kesiliyor) |

**Görüşmede erken sorulacak iki uygunluk sorusu** (ürün sınırlarından türetildi):
- "Teknisyenlerinizin telefonları Android 11 ve üstü mü?"
- "İnternetin çekmediği yerlerde imza almanız gerekiyor mu?" (hipotez: makine dairesi ve bodrumda çalışan ekiplerde sık çıkar)

## Messaging
_Son güncelleme: 2027-01-04 · Kaynak: notlar, web sitesi_
Dertlerin kaç firmadan duyulduğu yazmıyor; 3 ayrı firma eşiği dolana kadar hepsi hipotezdir. [[SORU S5: Üç derdin (kâğıt iş emri, geç fatura, ikinci ziyaret) her birini kaç ayrı firmadan duyduk?]]

| Persona | Pain | Değer önerisi | Kanıt (dış: müşteriye söylenebilir / iç: yalnızca bizim için) |
| --- | --- | --- | --- |
| Servis müdürü | (hipotez: iş emri kâğıtta) | Teknisyen işi telefonunda görür; internet varken fotoğraf ve imzayla kapatır (kaynak: web sitesi, notlar) | Dış: yok. İç: notlar, firma sayısı belirsiz |
| Servis müdürü | (hipotez: aynı arızaya iki kez gidiliyor) | [[SORU S7: Aynı arızaya ikinci ziyareti hangi özellik, nasıl azaltıyor?]] | Dış: yok. İç: notlar, firma sayısı belirsiz |
| Mali işler | (hipotez: fatura geç kesiliyor) | Muhasebe aktarımı, yalnızca Plus (kaynak: fiyat listesi) | Dış: yok. İç: satış müdürünün "ortalama 10 gün" izlenimi, ölçüm değil |
| Genel müdür | Bilinmiyor | Yazılmadı | Yok |

**Derdi öğrenmek için sorular** (taslak):
- "İş emirleri teknisyene bugün nasıl ulaşıyor?"
- "İş bittikten kaç gün sonra fatura kesiliyor?"
- "Aynı arızaya ikinci kez gittiğiniz oluyor mu, genelde neden?"

## Rakipler
_Son güncelleme: 2027-01-04 · Kaynak: notlar; satış verisi görülmedi_
- Saha360: rakip. (kaynak: notlar) (hipotez: bizden pahalı; satış müdürünün görüşü, fiyatlarını gören yok)
- (hipotez: en çok "Excel ile idare ediyoruz" diyenlere kaybediyoruz; GTM sorumlusunun izlenimi, sayı yok)
- [[SORU S12: HubSpot'ta son 12 ayın kaybedilen fırsatlarında kayıp nedenleri nedir; kaçında Saha360, kaçında "Excel ile devam" yazıyor?]]

## Partner ekosistemi
_Son güncelleme: 2027-01-04 · Kaynak: -_
- [[SORU: Muhasebe yazılımı üreticisi ya da bayi gibi bir iş ortağımız var mı?]]

## Kanıt noktaları
_Son güncelleme: 2027-01-04 · Kaynak: notlar, web sitesi_
| Kanıt | Tür | Ölçülen sonuç | Kullanım izni | İzin kapsamı (pazar, dil, kanal) | Kaynak |
| --- | --- | --- | --- | --- | --- |
| Yıldız Asansör | Logo | Yok | Yalnızca logo; rakam ve isimle hikâye yasak | Web sitesinde kullanılıyor; diğer kanallar belirsiz [[SORU S4: Yıldız Asansör'ün logo izni yazılı mı, BDR telefonda ya da e-postada "müşterimiz" diyebilir mi?]] | notlar; web sitesi |

- Başka izinli müşteri yok. (kaynak: notlar)
- İsimsiz anlatmak da izne bağlı: müşterinin e-postayla "olur" demesi gerekir. Böyle bir e-posta elimize ulaşmadı. (kaynak: notlar)

## Araçlar
_Son güncelleme: 2027-01-04 · Kaynak: notlar_
| Katman | Araç | Ne için kullanılıyor | Sahibi | Not |
| --- | --- | --- | --- | --- |
| Kayıt sistemi (CRM) | HubSpot | CRM ve ret listesi (kaynak: notlar) | Belirtilmemiş | |
| Yürütme | BDR'ın tablosu | Ret listesinin ikinci kopyası (kaynak: notlar) | BDR | Başka ne tuttuğu yazmıyor |

- [[SORU: Arama, e-posta gönderimi ve firma verisi için hangi araçları kullanıyoruz?]]

## Veri politikası
_Son güncelleme: 2027-01-04 · Kaynak: notlar_
- Müşterinin yazılı izni olmadan adı ve rakamı kullanılmaz. İsimsiz anlatım için de e-postayla onay gerekir. (kaynak: notlar)
- Bu dosyada çalışan adı tutulmaz, rol yazılır. Müşteri kontakları hiç girmez.
- [[SORU S14: Şirket belgelerini ve müşteri verisini yapay zekâ asistanına vermemize izin var mı, hangisi verilemez?]] Bu sürüm yalnızca GTM sorumlusunun verdiği üç belgeyle yazıldı.

## Eşikler
_Son güncelleme: 2027-01-04 · Kaynak: kanıt eşiği notlardan; gerisi değiştirilebilir varsayılanlar_
- **Şirketin kuralı:** bir bilgi bu dosyaya "böyle" diye yazılmadan önce en az 3 ayrı firmadan duyulmuş olmalı. (kaynak: notlar)
- Rakip veya messaging değişikliği için en az kanıt: 3 ayrı firma
- Eskime uyarısı: fiyat listesi 90 gün, diğer bölümler 180 gün
- GTM hedefleri: notlarda yok; raporlar hedef uydurmaz
- BDR: kanca tazeliği (şirket olayı 90 gün, kişi paylaşımı 60 gün), son temas penceresi 90 gün, bir çalışmada en çok 10 hesap
- KAM: taahhüt temposu ±5 puan bandında "yolunda"; başarı planı 90 gün güncellenmezse eskimiş; sponsorla 60 gün temas yoksa "sessiz sponsor"; 12 aydan eski değer kaydı sonuç olarak kullanılmadan önce yeniden doğrulanır; müşterinin 18 aydan eski kaynağı yalnızca arka plandır; yenileme hazırlığı T-180'de başlar (12 aylık sözleşmede bu, sürenin ortasıdır; KAM gözden geçirmeli); ayrılan şampiyona yeni rolünde en erken 30 gün sonra yazılır

## Teklif şablonu ve teslim
_Son güncelleme: 2027-01-04 · Kaynak: -_
- [[SORU: Kullanılan bir teklif şablonu, logo ve renk dosyası var mı, teklifler nereye kaydediliyor?]]

## Satış süreci ve CRM kuralları
_Son güncelleme: 2027-01-04 · Kaynak: notlar_
- **Bir toplantı dört koşulun hepsi varsa sayılır:** karşıda servis müdürü ya da genel müdür var; firmada 20 ve üzeri teknisyen var; karşı taraf bir dert söylemiş; günü belli. (kaynak: notlar)
- Yalnızca mali işlerle alınan toplantı bu ölçüte göre sayılmaz. (ölçütten çıkan sonuç)
- Derdi müşteri kendi söylemiş olmalı; BDR'ın hipotezine "evet" demesi yetmez, kendi cümlesi not edilir. (hipotez: "bir dert söylemiş" ölçütünün yorumu)
- Mevcut müşteriler (Yıldız Asansör dahil) soğuk aranmaz, KAM'a yönlendirilir. (hipotez: KAM kuralından çıkarıldı)
- [[SORU S1: BDR'ın aldığı toplantıyı hangi satışçı devralıyor ve devir notunda ne görmek istiyor?]]

## Gönderim altyapısı
_Son güncelleme: 2027-01-04 · Kaynak: notlar_
- "Aramayın" diyen hiçbir kanaldan aranmaz. (kaynak: notlar) E-posta ve LinkedIn de buna dahildir.
- Ret listesi iki yerde: HubSpot'ta ve BDR'ın tablosunda. (kaynak: notlar)
- Öneri, S2 yanıtlanana kadar: aramadan önce ikisine de bakılır, yeni ret aynı gün ikisine de yazılır.
- [[SORU S2: Ret listesinin aslı HubSpot mu BDR'ın tablosu mu, ikisini kim ve ne sıklıkla eşitliyor?]]
- [[SORU S3: Soğuk arama ve tanıtım e-postası için KVKK ve İYS açısından ne yapmamız gerekiyor, kontrol edildi mi?]]
- Gönderim alan adı, posta kutusu ve günlük sınırlar belgelerde yok; e-posta kadansı bunlar netleşmeden başlatılmaz.

## Değişiklik günlüğü
| Tarih | Bölüm | Değişiklik | Kaynak |
| --- | --- | --- | --- |
| 2027-01-04 | Tümü | İlk sürüm, taslak | notlar, web sitesi, fiyat listesi |

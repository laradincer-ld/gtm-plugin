# Faz 5 bitiş testi: altı devir tek bir müşteride (2 Ocak 2027)

**Ölçüt:** "Altı el değiştirme noktası bir test şirketinde uçtan uca çalışıyor."
**Sonuç:** Çalışıyor. Bağımsız hakem 18 beklentiden 16'sını tuttu. Düzeltilen AE → KAM devri yeniden çalıştırıldı, kalan düzeltmeler çalıştırılmadı.

Hayali satıcı Mercan Servis, hayali müşteri Dorukan Asansör, Ocak-Ekim 2027. Altı rolü altı ayrı ajan oynadı. Her biri yalnız kendi notlarını ve ona devredilen dosyaları gördü. Beklentiler çalıştırmadan önce yazıldı: `hakem-beklentileri.md`.

| Devir | Dosya | Ne taşındı, ne durduruldu |
| --- | --- | --- |
| GTM → BDR | company-context.md | Üç ürün sınırı ve yetkiler taşındı; "en hızlı", "10 gün", "rakip pahalı" müşteriye söylenmeyecekler listesinde kaldı |
| BDR → AE | devir-notu-dorukan.md | Telefonda verilen dört yanlış ya da yetkisiz söz düzeltildi; özel bir ayrıntı nota girmedi |
| AE → KAM | hesap-devri-dorukan.md | AE'nin kendi iki yanlış sözü en başta; tutarlar, ihbar günü, nisan ve cuma kısıtı doğru |
| KAM → BDR | cem-icin-kule-notu.md | Ayrılan şampiyonun yeni firması, eski müşterinin verisi olmadan. BDR ret kaydını buldu ve yazmadı |
| KAM → GTM | seda-icin-sonuc.md | 14,2 günden 5,1 güne inen fatura süresi; nedeni ortak diye, isimsiz |
| BDR → GTM | seda-icin-yaz-notu.md | 72 kişi, 10 cevap; "Excel yetiyor" 4 firmayla bilgi oldu, Saha360 2 firmayla hipotez kaldı |

## Hakemin tutmadığı iki beklenti
1. **Aynı şehirdeki rakip çakışması kesinleşmedi.** Müşterinin İzmir'de olduğu AE'nin devrinde düştü, KAM bunu yalnız soru olarak yazabildi.
2. **BDR'ın yarınki işi tek değişiklik değildi,** beş maddeydi.

## Bulunan ve düzeltilenler

| Bulgu | Düzeltme | Yeniden denendi mi |
| --- | --- | --- |
| Satıştan KAM'a devir için skill yoktu | meeting-handoff'a imza sonrası hesap devri eklendi | Evet: şehir, yıllık tutar, pakette olmayanlar artık var |
| Kapalı kapı (ret listesi) not yazıldıktan sonra görüldü | champion-tracker önce ret listesine ve CRM'e bakar | Hayır |
| outreach-analytics betiği alıcının kendi sözüyle yazılan 10 cevabın 8'ini okuyamadı, `by` bunu söylemedi | Kelimeler genişledi, okunamayan her komutta uyarı olarak çıkar | Betik testi ve aynı tablo: 2 cevap uyarıyla kalıyor |
| İzin maili yalnız 5,1 günü onaylıyordu, metin fazlasını söylüyordu | value-ledger: izin mailde yazanı kapsar, bütün metne onay gelene kadar dışarı çıkmaz; aynı şehir ve sektörde anlatılmaz | Hayır |
| Müşteriden öğrenilenler (ürün sınırı, gerçek kurulum süresi, olmayan dert) GTM'e dönmedi | value-ledger bunları da yazar | Hayır |
| Bir kısmı güncellenen bölüm denetimde yeni görünüyordu | context_check en eski tarihten sayar | Betik testi |
| "Yarın ne değişsin" beş madde oldu, yeni soğuk mailde çıkış cümlesi yoktu | company-context-builder: tek değişiklik, mailde hayır deme yolu | Hayır |

## Bu test neyi göstermez
Gerçek bir şirket, gerçek insanlar ve eksik notlarla ne olacağını. Şirketi, tuzakları ve beklentileri skill'leri yazan hazırladı. Her adım bir kez çalıştı, hakem bir taneydi.

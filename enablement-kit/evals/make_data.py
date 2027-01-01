"""Made-up files for the two cases of enablement-kit. Everything is fictional."""
import os
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "files")
open(f"{H}/poyraz-urun-notu.md", "w", encoding="utf-8").write("""# Poyraz Posta Yedeği · iç ürün notu · Emre (Ürün) · 14 Ocak 2027

- Ne: Microsoft 365 ve Google Workspace'teki posta, takvim ve dosyaların günlük yedeği. Türkiye'deki iki veri merkezimizde, 1 yıl saklama. 1 Şubat 2027'de satışa açılıyor.
- Kime: bulut postaya geçmiş, 200-2.000 kişilik firmalar. BT Müdürü.
- Neden: müşteriler "bulutta zaten yedekli" sanıyor. Sağlayıcı silinen öğeyi sınırlı süre tutuyor; silinen ya da bozulan postayı aylar sonra geri getiremiyorlar. (Son altı ayda 11 müşteri görüşmesinin 7'sinde soruldu: "Silinen bir postayı üç ay sonra geri getirebilir misiniz?" 6'sı "hayır" ya da "bilmiyorum" dedi.)
- Geri getirme: tek posta 10 dakika içinde (kendi testimiz, aralıkta 20 deneme, en uzunu 9 dakika).
- Teams sohbetleri: mayısta geliyor, duyurulmadı.
- Fiyat: kullanıcı başı ayda 45 TL, en az 100 kullanıcı; maliyetimiz 19 TL, marj %58. Yedek müşterilerine ilk üç ay ücretsiz fikri var, Genel Müdür henüz onaylamadı.
- Onaylı cümle (Genel Müdür, 12 Ocak): "Postanız bulutta; yedeği de Türkiye'de, bir yıl boyunca."
- Rakip: Yedekpro'nun posta yedeği yurt dışında duruyormuş (bir müşteri söyledi).
- İlk deneme müşterisi Marmara Ambalaj, 340 kullanıcı; kasımda yanlışlıkla silinen bir klasörü geri getirdiler. Adını kullanmak için henüz sormadık.
- Kimin için değil: 100 kullanıcının altı; 10 yıl saklama isteyenler (bu ürün 1 yıl).
""")
open(f"{H}/poyraz-not.md", "w", encoding="utf-8").write("""# Not · Ayşe (Satış Müdürü) · 20 Ocak 2027 Çarşamba

Yeni ürün 1 Şubat'ta çıkıyor. Salı sabahı (26 Ocak) 09:00-09:30 satış toplantısında ekibe anlatacağım: 3 satışçı (Ceren, Burak, ben), 3 BDR, 2 müşteri yöneticisi. Ürün notu ekte. Geçen sefer 24 slaytla anlatmıştım, kimse kullanmadı. Bu sefer herkes ertesi gün bir görüşmede kullansın istiyorum. Hazırlar mısın? Ceren o gün izinli.
CRM'de (HubSpot) şimdiye kadar posta yedeği için bir alan yok; gerekiyorsa açtırırım.
""")
open(f"{H}/kiyi-partner-notu.md", "w", encoding="utf-8").write("""# Mali müşavir iş ortaklığı · iç not · Mert (Satış Müdürü) · 11 Ocak 2027

- Ege'de 12 mali müşavir ofisi müşterilerini bize yönlendirecek. Her birinin 40-150 şirketi var, çoğu 10-60 kişilik. İlk buluşma 21 Ocak Perşembe 14:00, İzmir, bir saat; 12 ofisten 1-2 kişi.
- Ofisler teknolojiden anlamıyor, anlamak da istemiyor. Müşterilerine ayda bir uğruyorlar; fatura, bordro, e-defter konuşuyorlar. Evrak hâlâ kişisel Gmail'den ve WhatsApp'tan geliyor, şikâyetleri bu.
- Yönlendirme bedeli: ilk yıl lisans bedelinin %8'i konuşuldu, sözleşme hukukta, kesin değil. Genel Müdür "sözleşme imzalanmadan rakam yazmayın" dedi.
- Bizim marjımız Commit'te %14, Flex'te %19. Bulutix daha ucuz veriyor, ofisler sorarsa dikkat.
- En küçük iş: 10 kullanıcı. Daha küçüklere bakmıyoruz.
- Yönlendirmeyi kime yapacaklar: İş Ortağı Yöneticisi Seda, isortagi@kiyibulut.example, 0232 000 00 00. Bir iş gününde dönüyoruz.
- Kayıt: ofis formla bildirir (firma, kişi, müşterinin haberi var mı). 90 gün o ofisin sayılır.
- Müşterinin verisini müşteri onaylamadan göndermesinler.
- 2025 tekstil taşımasının müşterisi Lodos Tekstil (adı verilemez). CRM'de "Aday-C" diye açıyoruz, kazanma oranı %22.
- Ofislerin kendisi de müşteri olabilir (12-30 kişi), ama o gün bunu konuşmayalım.
""")
open(f"{H}/kiyi-not.md", "w", encoding="utf-8").write("""# Not · Mert · 11 Ocak 2027

Mali müşavirlere vereceğim kâğıdı ve 21 Ocak'taki bir saati hazırlar mısın? Kâğıt elden gidecek, sonra da mail atacağım. İş ortaklığı notum ekte.
""")

# Defne Lojistik · ilişki yeniden kurma planı

20 Aralık 2026 · Sahibi: KAM, Karayel Bulut · Bağlam: karayel-company-context.md · Takvim 3. adımdaki QBR planıyla hizalı

**Özet.** Taahhüdü imzalayan CIO Ekim'de ayrıldı. Yerine gelen CIO 4 Ocak 2027'de başlıyor ve onu henüz tanımıyoruz. Hesaba doğrudan ve destekçi olarak tek bir kişi üzerinden erişiyoruz: veri ekibi lideri. Yenileme riski yüksek:
- yazılı bildirim tarihi 30 Ocak 2027, QBR'dan 16 gün sonra;
- taahhüt temposu geride (%47,8 kullanıldı, sürenin %66,7'si geçti);
- yeni CIO önceki işinde AWS'ye geçişi yönetmiş;
- AWS sinyalleri doğrulanmamış.

Plan kısaca şöyle:
- veri ekibi lideri üzerinden tanıştırma;
- QBR'dan önce 30 dakikalık bir dinleme görüşmesi;
- TAM'ın BT altyapı müdürüyle ayrıca görüşmesi;
- QBR'da 31 Mart sonrası için tarih alınması.

Yanımızda götüreceklerimiz:
- Defne'nin kendi öncelikleri;
- doğrulanmış BigQuery kaydı;
- gecikmelerin açık listesi.

Ürün sunumu yapılmayacak.

## Ne değişti

| Değişiklik | Tarih | Kaynak | Durum |
| --- | --- | --- | --- |
| Sponsor CIO ayrıldı | Ekim 2026 | Hesap notları | İç bilgi |
| Eski CIO, Ege Soğuk Zincir'de CIO oldu | 10 Aralık 2026 | Kişinin kendi LinkedIn paylaşımı | Kamuya açık |
| Yeni CIO başlıyor | 4 Ocak 2027 | Hesap notları | Şirket duyurusu görülmedi |
| Yeni CIO önceki şirkette AWS'ye geçişi yönetmiş | 2025 | Basın röportajı (şampiyon notunda anılıyor) | Röportaj pakette yok; teyit edilecek |
| AWS ekibi yeni CIO ile görüşme ayarlamaya çalışıyor | — | Veri ekibi liderinden duyum | Doğrulanmamış |

## Şimdi kim önemli · şampiyon gücü

| Rol | Erişim | Tutum | Önemsediği | Etki | Savunuculuk |
| --- | --- | --- | --- | --- | --- |
| Yeni CIO | Yok; veri ekibi lideri üzerinden | Bilinmiyor | Bilinmiyor; ilk görüşmenin amacı bunu öğrenmek | Yenilemeye ve platforma o karar verir | Yok |
| Veri ekibi lideri | Doğrudan | Destekçi | Rapor süresi, BigQuery maliyeti, tüketimde esneklik (kendi talebi) | Kararı şekillendirir | Var: 20 dakika beyanı, sözlü referans izni |
| BT altyapı müdürü | Doğrudan (QBR'a katılıyor) | Bilinmiyor | GKE taşıması ve P2 kaydı (çıkarım) | Taşıma planında belirleyici | Kanıt yok |
| CFO | Yok | Bilinmiyor | Sevkiyat başına maliyet (Ö2) | Bütçe (çıkarım) | Yok |
| Genel Müdür | Yok | Bilinmiyor | Ö1-Ö3 (Faaliyet Raporu 2025) | Nihai karar | Yok |
| İki uygulamanın sahipleri | Henüz atanmadı | — | — | Taşıma için şart | — |

Hesaba tek kişi üzerinden bağlıyız. Hedef: QBR sonunda CIO ve BT altyapı müdürüyle de doğrudan erişim.

## Ne götürüyoruz

Kaynaklar: strateji haritası (Ö1-Ö3), değer kaydı (D-03 doğrulanmış; D-02 etiketli; D-04 gecikme), QBR deck'i. Açık işler de dürüstçe söylenecek: P2 kaydı bizde açık, uygulama sahipleri atanmadı. "%45 tasarruf" söylenmeyecek.

## İlk 30 gün

| Tarih | Adım | Sahip |
| --- | --- | --- |
| 22 Aralık 2026 Salı | Veri ekibi liderine tanıştırma ricası (taslak 1) | KAM |
| 22 Aralık 2026 | P2 kaydı TAM yöneticisine yükseltilir; kapanış tarihi hedefi 8 Ocak | KAM, TAM |
| 22 Aralık 2026 | Satış Direktörü'ne bilgi verilir. Yöneticiden yöneticiye bir hoş geldin notu düşünülebilir; bağlamda buna dair kural yok, karar sizde | KAM |
| 5-6 Ocak 2027 | Veri ekibi liderinin tanıştırma e-postası (onların adımı; rica edildi) | Veri ekibi lideri |
| 6 Ocak Çarşamba | Tanıştırmanın ardından CIO'ya ilk not (taslak 2) | KAM |
| 7 Ocak Perşembe | TAM ile BT altyapı müdürü arasında P2 ve taşıma görüşmesi | TAM |
| 8 Ocak Cuma ya da 11 Ocak Pazartesi | Dinleme görüşmesi: CIO'nun öncelikleri, strateji haritasındaki 4. ve 5. soru, QBR gündeminin teyidi | KAM |
| 12 Ocak Salı | QBR ön okuma notu (3. adım, mesaj 1), tanışma yapıldıysa | KAM |
| 14 Ocak Perşembe | QBR | KAM, TAM |
| 21 Ocak'a kadar | CIO ile 31 Mart sonrası görüşmesi (QBR kararı K4; yenileme adımı) | KAM |
| 29 Ocak Cuma | Bildirim tarihinden önceki son iş günü | KAM |

8 Ocak'a kadar tanıştırma olmazsa yedek plan: KAM, veri ekibi liderinin onayını alıp CIO'ya doğrudan yazar. Ön okuma notu da tanışma beklenmeden üç katılımcıya birlikte gider.

## Taslaklar (gönderilmedi)

**Taslak 1 · veri ekibi liderine · 22 Aralık 2026**
Konu: Yeni CIO'nuzla tanışma

Merhaba [Ad] Bey/Hanım,

Yeni CIO'nuz 4 Ocak'ta başlıyor. 14 Ocak'taki toplantıdan önce kendisiyle yarım saat konuşabilirsek toplantıyı onun önceliklerine göre kurabiliriz.

İlk haftasında bizi kısa bir e-postayla tanıştırmanız mümkün olur mu? İsterseniz tanıştırmada kullanabileceğiniz iki cümlelik bir not da gönderebilirim.

Saygılarımla,
[Ad Soyad]
Kilit Müşteri Yöneticisi, Karayel Bulut

**Taslak 2 · yeni CIO'ya · tanıştırmanın ardından, hedef 6 Ocak 2027**
Konu: 14 Ocak öncesi kısa bir tanışma

Merhaba [Ad] Bey/Hanım,

[Veri ekibi lideri Ad] Bey/Hanım'ın tanıştırması için teşekkür ederim. Karayel Bulut'ta Defne'nin Google Cloud hesabından ben sorumluyum; teknik tarafta [TAM Ad] ile birlikte çalışıyoruz.

14 Ocak'taki değerlendirme toplantısından önce sizi dinlemek isterim. İlk aylarınızda neye öncelik vereceğinizi bilirsek toplantıyı ona göre hazırlarız. 8 Ocak Cuma 14:00 ya da 11 Ocak Pazartesi 11:00'de 30 dakika uygun olur mu?

Toplantıda geciken iki konuyu da açıkça konuşacağız: iki depo uygulamasının GKE'ye taşınması ve bizim tarafımızda açık olan bir GKE ağ kaydı.

Saygılarımla,
[Ad Soyad]
Kilit Müşteri Yöneticisi, Karayel Bulut

Bağlamda örnek mesaj yok. "Yazışma ve ton" bölümüne gerçekten gönderilmiş 3-5 mesaj eklenirse taslaklar ekibin sesine daha çok benzer.

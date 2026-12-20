# Defne Lojistik × Karayel Bulut · İş değerlendirmesi (slayt taslağı)

Her bölüm bir slayt: başlık, gövde, konuşmacı notu. EBR'a yakın yapı: kapak, 7 slayt, ek.

---

## Kapak

**Defne Lojistik × Karayel Bulut · 2026 değerlendirmesi ve 2027**

- Dönem: Nisan-Kasım 2026 · 14 Ocak 2027, 10:00, online, 60 dakika
- Defne: CIO, veri ekibi lideri, BT altyapı müdürü · Karayel Bulut: kilit müşteri yöneticisi, teknik hesap yöneticisi (TAM)

---

## 1 · Bu toplantıdan dört kararla çıkmak istiyoruz

1. Kalan iki depo uygulaması için uygulama sahipleri
2. Günlük teslimat raporu süresinin nasıl ölçüleceği
3. 2027 ortak hedeflerinin yeniden onayı
4. Yönetici sponsor ve 31 Mart 2027 sonrası için görüşme tarihi

Gündem: öncelikleriniz (5 dk) · 2026'da ne oldu (15 dk) · tamamlanmayanlar (10 dk) · taahhüt (10 dk) · 2027 (10 dk) · kararlar (10 dk)

*Konuşmacı notu:* Kararları baştan söyleyin. Yeni CIO'ya, gündemde değiştirmek istediği bir şey olup olmadığını sorun.

---

## 2 · Önceliklerinizi kendi raporlarınızdan okuduk: kapasite, sevkiyat maliyeti, karbon

- **Kapasite:** "2028'e kadar soğuk zincir kapasitemizi iki katına çıkaracağız." (Faaliyet Raporu 2025). Manisa'da 40.000 m² soğuk hava deposu, tamamlanma 2027 4. çeyrek (KAP, 14 Eylül 2026).
- **Sevkiyat maliyeti:** "Her sevkiyatın maliyetini gün sonunda bilen bir şirket olacağız." (Faaliyet Raporu 2025). Sevkiyat başına maliyet 2025'te 41,2 TL.
- **Karbon:** "Karbon yoğunluğumuzu 2030'a kadar %30 azaltma hedefimiz var." (Faaliyet Raporu 2025)

*Konuşmacı notu:* Bunu sunmayın, sorun: "2027 için doğru üç başlık bunlar mı, eksik olan ne?" Ardından şunlar: Gün sonunda maliyet için bir hedef tarih var mı? Manisa deposu hangi uygulamalarla çalışacak? İlk aylarınızda altyapı tarafında neyi yeniden ele almayı düşünüyorsunuz? Cevaplar 6. slaydı değiştirebilir.

---

## 3 · 2026: BigQuery harcaması %37,5 düştü, rapor 20 dakikaya indi, taşıma 1/3'te kaldı

Hedefler Nisan 2026'da birlikte yazıldı.

| Hedef | Ölçü | Başlangıç | Şimdi | Hedef | Durum |
| --- | --- | --- | --- | --- | --- |
| Günlük teslimat raporu | Raporun hazır olma süresi | 2 saat (Nisan 2026, ölçüm kaydı yok) | 20 dk (veri ekibinizin aktardığı, 28 Kasım 2026) | 15 dk altı | Yaklaşıyor; ölçüm kurulacak |
| Depo uygulamaları GKE'de | Taşınan uygulama | 0/3 | 1/3 (Temmuz 2026) | 3/3, Aralık 2026 | Gecikmede |
| BigQuery maliyeti | 3 aylık BigQuery harcaması | 50.100 USD (Haziran-Ağustos) | 31.300 USD (Eylül-Kasım) | Sayısal hedef konmamıştı | %37,5 düştü |

Teslim edilenler: 1. depo uygulamasının GKE'ye taşınması (Temmuz), BigQuery bölümleme (Eylül), Looker eğitimi (10 Ekim), FinOps incelemesi (Ekim). Eylül toplantısından bize düşen iki aksiyon tamamlandı. Uygulama sahiplerinin atanması açık.

*Dipnot:* USD · fatura verisi 19 Aralık 2026 itibarıyla · Aralık kısmi olduğu için dahil değil.

*Konuşmacı notu:* TAM sunar. Rapor süresini veri ekibi lideri kendi ağzından anlatsın. BigQuery düşüşünü bölümleme projesine bağlarken "bizim okumamız" deyin; sorgu hacmindeki değişim ayrıştırılmadı.

---

## 4 · Tamamlanmayanlar: iki uygulamanın taşınması ve bizde açık bir GKE kaydı

| Konu | Durum | Aksiyon | Sahip | Tarih |
| --- | --- | --- | --- | --- |
| İki depo uygulamasının taşınması | Aralık hedefi kaçtı; uygulama sahipleri atanmadı | Sahipler atanır, ardından yeni taşıma planı çıkarılır | Defne: BT altyapı müdürü · Karayel: TAM | Sahipler 28 Ocak, plan 11 Şubat 2027 |
| GKE ağ yapılandırması (P2 kaydı) | Bizim tarafta, 19 Aralık itibarıyla 3 haftadır açık | Kök neden ve kapanış tarihi paylaşılır | Karayel: TAM | 8 Ocak 2027 |
| Rapor süresinin ölçümü | Tek veri sözlü; ölçüm kaydı yok | İş kayıtlarından haftalık ölçüm | Defne: veri ekibi lideri · Karayel: TAM | 28 Ocak 2027 |

*Konuşmacı notu:* Önce bizdeki P2 kaydını söyleyin. Uygulama sahipleri bir bağımlılık olarak anlatılır, kimse suçlanmaz. P2'nin taşımayı engelleyip engellemediğini BT altyapı müdürüne sorun.

---

## 5 · Taahhüt: sürenin %66,7'si geçti, taahhüdün %47,8'i kullanıldı

- Taahhüt: 600.000 USD, 1 Nisan 2026 – 31 Mart 2027.
- Nisan-Kasım (8 ay) harcaması 287.000 USD. Bu, taahhüdün %47,8'i; sürenin ise %66,7'si geçti. Tüketim süre oranının gerisinde.
- Kalan 4 ayda taahhüde ulaşmak için ayda 78.250 USD harcama gerekiyor.
- Son üç ayın (Eylül-Kasım) ortalaması ayda 35.066,67 USD. Bu tempo sürerse dönem sonu toplamı 427.266,67 USD olur. Bu bir run rate, tahmin değil: kalan iki uygulamanın taşınması bu rakamı değiştirir.
- Son çeyrekte toplam harcama %8,5 düştü (BigQuery %37,5 aşağı, GKE %45,2 yukarı).
- 1-19 Aralık: 15.800 USD. Ay kısmi olduğu için yukarıdaki hesaba girmedi.
- Nisan'daki 5.000 USD onboarding kredisi bu hesapta taahhüde sayıldı. Sözleşmeye göre sayılmıyorsa kullanım oranı %47,0 olur; teyit edilecek.

*Dipnot:* USD · fatura verisi 19 Aralık 2026 · tamamlanmış aylar Nisan-Kasım 2026.

*Konuşmacı notu:* Rakamları verin, yorum katmayın. Kredi ya da taahhütte esneklik sorulursa talebi not aldığımızı söyleyin: onayı Satış Direktörümüz veriyor, kredi tarafı Google'ın onayına bağlı. Dönüşü 21 Ocak'a kadarki görüşmede yapacağız.

---

## 6 · 2027: önceliklerinize göre nerede birlikte çalışabiliriz

- **Sevkiyat maliyeti:** Kasım'daki ilanınıza göre sevkiyat maliyet modeli BigQuery üzerinde gerçek zamanlı hale getiriliyor. Veri platformu hizmetimizle bunun hangi kısmında destek istersiniz?
- **Kapasite:** Manisa deposunda kullanılacak uygulamalar GKE taşıma planına alınmalı mı?
- **Maliyet:** Son çeyrekte GKE harcaması %45,2 arttı, Compute Engine ise %1,8 arttı. Bir sonraki FinOps incelemesinde GKE boyutlandırmasına ve Temmuz'da taşınan uygulamanın eski sunucularına bakmayı öneriyoruz. Bir tasarruf çıkarsa tutarını incelemede ölçeceğiz.
- **Karbon:** Bu alanda bugün bir önerimiz yok. Ölçümü nasıl yaptığınızı dinlemek isteriz.

*Dipnot:* USD · Eylül-Kasım 2026'nın Haziran-Ağustos 2026 ile karşılaştırması.

*Konuşmacı notu:* Bu slaytta fiyat konuşulmaz. Maliyet maddesinin Defne'nin harcamasını düşürebileceğini açıkça söyleyin.

---

## 7 · Kararlar ve sonraki adımlar

| Karar | Defne | Karayel Bulut | Tarih |
| --- | --- | --- | --- |
| Kalan iki depo uygulaması için uygulama sahipleri | BT altyapı müdürü | TAM | 28 Ocak 2027 |
| Rapor süresinin ölçüm yöntemi ve 15 dakika hedefinin tarihi | Veri ekibi lideri | TAM | 28 Ocak 2027 |
| 2027 ortak hedeflerinin yeniden onayı (taşıma tarihi, BigQuery hedefi, maliyet modeline destek) | CIO | Kilit müşteri yöneticisi | 11 Şubat 2027 |
| Yönetici sponsor ve 31 Mart 2027 sonrası için görüşme | CIO | Kilit müşteri yöneticisi | Görüşme 21 Ocak 2027'ye kadar |

Bir sonraki değerlendirme: Nisan 2027 (tarih bu toplantıda belirlenecek).

---

## Ek · Servis bazında aylık harcama (USD)

| Servis | Nis | May | Haz | Tem | Ağu | Eyl | Eki | Kas | Son çeyrek değişim |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BigQuery | 14.000 | 15.500 | 16.200 | 17.100 | 16.800 | 12.100 | 9.800 | 9.400 | −%37,5 |
| Compute Engine | 11.000 | 11.200 | 11.300 | 11.500 | 11.400 | 11.600 | 11.500 | 11.700 | +%1,8 |
| GKE | 3.000 | 3.200 | 3.500 | 6.200 | 6.900 | 7.400 | 8.100 | 8.600 | +%45,2 |
| Cloud Storage | 2.400 | 2.500 | 2.600 | 2.700 | 2.800 | 2.900 | 3.000 | 3.100 | +%11,1 |
| Looker | 2.000 | 2.000 | 2.000 | 2.000 | 2.000 | 2.000 | 2.000 | 2.000 | %0 |
| Toplam | 32.400 | 34.400 | 35.600 | 39.500 | 39.900 | 36.000 | 34.400 | 34.800 | −%8,5 |

*Dipnot:* USD · fatura verisi 19 Aralık 2026 · son çeyrek Eylül-Kasım, önceki çeyrek Haziran-Ağustos 2026 · Aralık kısmi, dahil değil · tutarlar kredi düşülmeden.

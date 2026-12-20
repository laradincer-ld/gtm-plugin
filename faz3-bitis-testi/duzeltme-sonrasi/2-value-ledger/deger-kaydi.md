# Defne Lojistik · başarı planı ve değer kaydı

20 Aralık 2026 · Hazırlayan: KAM, Karayel Bulut · Kurgu şirket, test · **İç belge.** Müşteriye gitmez; QBR'a girebilecek satırlar "Kullanım" sütununda işaretli.
Bağlam: `girdi/karayel-company-context.md` (verilen dosya). Öncelikler: `cikti/1-customer-strategy-decoder/strateji-haritasi.md`. Rakamlar: `defne-faturalama-2026.csv` (19 Aralık'ta alındı) üzerinde `qbr_metrics.py usage`, `--today 2026-12-20` ile çalıştırıldı, yani yarım kalan Aralık dışarıda. Komutlar `commands.txt` dosyasında.

**Özet.** Nisan 2026 başarı planındaki üç hedef strateji haritasına bağlandı. H1 (günlük teslimat raporu 15 dakikanın altında) ve H3 (BigQuery maliyeti) Ö2'ye, yani "her sevkiyatın maliyetini gün sonunda bilmek" önceliğine bağlanıyor. H2 (üç depo uygulamasının GKE'ye taşınması) Ö1'e, yani soğuk zincir kapasitesi ve Manisa'ya bağlanıyor. Bu bağların hepsi bizim okumamız; haritadaki 1. ve 2. sorularla doğrulanacak. Ö3'e (karbon) hedef yazılmadı, çünkü onaylı teklifimizde karşılığı yok.

Plan şu an **taslak**: onu kimin onayladığı kayıtlı değil, sponsor CIO Ekim'de ayrıldı ve Nisan'dan beri kimse yeniden teyit etmedi.

Kayıtta yedi satır var. Tek doğrulanmış sonuç D-06: BigQuery harcaması Haziran–Ağustos'ta 50.100 USD iken Eylül–Kasım'da 31.300 USD oldu (%37,5 düşüş). Bunun Eylül'deki bölümleme projesinden geldiği bizim okumamız; müşteri bunu yazılı olarak teyit etmedi. Geçen QBR'daki "%45 maliyet tasarrufu" ifadesinin (D-02) yöntemi yok; aynı dönemde toplam fatura yalnızca %8,5 düştü. Rapor süresinin 20 dakika olması (D-05) müşterinin beyanı; 2 saatlik başlangıç değeri hiç ölçülmedi. GKE'de Aralık hedefi kaçtı (D-07, 3 uygulamadan 1'i taşındı).

Karpuz kontrolü: GKE harcaması %45,2 arttı ama bu tarafta doğrulanmış bir değer yok, sponsor gitti ve P2 kaydı 3 haftadır bizde açık.

## 1. Başarı planı (sıfırlama taslağı)

Nisan 2026'da müşteriyle birlikte yazıldı; kimin onayladığı kayıtlı değil. Sponsor CIO Ekim'de ayrıldığı için plan, hedeflerin bugünkü sahipleri yeniden onaylayana kadar taslak sayılır. Plan Nisan'dan beri yeniden teyit edilmedi; bağlamın Eşikler bölümünde KAM satırı olmadığı için 90 günlük varsayılan eşik uygulandı, bu yüzden plan **bayat**.

| H | Sonuç (müşterinin sözleri) | Öncelik bağı | Taban (değer, tarih, kaynak) | Ölçüm: metrik · kaynak · ölçen · sıklık | Hedef ve tarih | İlk değer |
| --- | --- | --- | --- | --- | --- | --- |
| H1 | Günlük teslimat raporu 15 dakikanın altında hazır olsun | Ö2, bizim okumamız. Teslimat raporu ile ilandaki gerçek zamanlı maliyet modeli aynı veri hattında mı? (harita sorusu 1) | 2 saat (Nisan 2026, sözlü, ölçüm kaydı yok, yani müşteri beyanı). Bugün yeniden ölçülemez, etiketiyle kalır. | Raporun hazırlanma süresi · raporu üreten işin çalışma kaydı (hangi sistem olduğu müşteriyle belirlenecek) · veri ekibi lideri · haftalık | <15 dk · planda tarih yok, QBR'da belirlenecek | Hissedildi: 28 Kasım'da 20 dk (beyan) |
| H2 | Üç eski depo uygulaması GKE'ye taşınsın | Ö1, bizim okumamız. Manisa deposu bu uygulamalarla mı çalışacak? (harita sorusu 2) | 0/3 (Nisan 2026, başarı planı) | Üretimde GKE'de çalışan uygulama sayısı ve taşınan uygulamada ne iyileştiği (ölçü henüz tanımlanmadı) · GKE dağıtım kayıtları ve müşteri kabulü · TAM ile BT altyapı müdürü · aylık | 3/3, Aralık 2026. **Kaçtı.** Yeni tarih, uygulama sahipleri atandıktan sonra belirlenecek | 1. uygulama Temmuz 2026'da taşındı; ondan gelen değer ölçülmedi |
| H3 | BigQuery maliyeti kontrol altında olsun | Ö2, bizim okumamız. Gerçek zamanlı maliyet modeli BigQuery üzerinde kuruluyor (iş ilanı, 2026-11-05) | Haziran–Ağustos 2026: 50.100 USD (fatura, script). Planda sayısal taban yoktu; dönemi biz seçtik (projeden önceki son üç tam ay). | Aylık BigQuery harcaması · fatura ve `usage` · KAM · aylık, çeyreklik FinOps incelemesinde | Planda sayısal hedef yok, müşteriyle belirlenecek. Ö2'deki model BigQuery kullanımını artıracak; yalnızca bir harcama tavanı koyarsak büyüme başarısızlık gibi görünür. Birim başına bir ölçü önerilir (müşterinin sorgu verisi gerekir). | Eylül 2026 (aylık −%28,0, script) |

**30/60/90 kontrolleri.** 14 Ocak 2027 QBR'ında yeniden teyit edilirse oradan sayılır; hepsi öneridir. 60. gün, taahhüdün bittiği tarihten (31 Mart 2027) iki hafta önceye denk geliyor. Yenilemede kullanılacak kanıt o tarihe kadar hazır olmalı.

| H | 30. gün (13 Şub 2027) | 60. gün (15 Mar 2027) | 90. gün (14 Nis 2027) |
| --- | --- | --- | --- |
| H1 | Ölçüm yöntemi yazılı; süre haftalık kaydediliyor | Ölçülmüş bir seri var; 20 dk'nın ölçülmüş karşılığı belli | <15 dk hedefine göre ölçülmüş durum |
| H2 | Müşteri iki uygulama sahibini atadı; biz P2 kaydını kapattık; taşınan uygulamanın sonuç ölçüsü yazıldı | 2. uygulamanın taşıma tarihi ve kabul kriteri yazıldı; uygulama testte | 2. uygulama üretimde; 3. uygulamanın tarihi belli |
| H3 | Hedef ve birim ölçü kararlaştırıldı; Ocak FinOps incelemesi yapıldı | Aralık ve Ocak tam ay faturaları hedefe göre okundu | 2027 1. çeyrek, tabana göre (fatura, script) |

**Yeniden teyit.** 14 Ocak QBR'ında H1 ve H3 veri ekibi lideriyle, H2 BT altyapı müdürüyle teyit edilecek (sahiplerin bunlar olduğu bizim okumamız, toplantıda sorulacak). Yeni CIO 4 Ocak'ta başlıyor; plan onunla ayrıca konuşulacak. Ö3 için hedef önerilmiyor; haritadaki 3. soru yalnızca dinlemek için.

## 2. Değer kaydı

Kayıt ilk kez 20 Aralık 2026'da dağınık notlardan kuruldu. Satırlar değiştirilmez; düzeltme yeni bir satırla yapılır. "Tarih" sütunu olayın ya da ölçümün tarihidir.

| # | Tarih | H | Tür | Sonuç | Taban | Ölçülen | Dönem | Kaynak | Doğrulayan | Durum | Atıf | Kullanım |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D-01 | 2026-07 | H2 | Teslimat | 1. depo uygulaması GKE'ye taşındı | 0/3 (Nisan 2026) | 1/3. Sonuç henüz ölçülmedi: uygulamada ne iyileştiği 14 Ocak'ta tanımlanacak | Temmuz 2026 | Hesap notları; faturada GKE Haziran'da 3.500, Temmuz'da 6.200 USD (script) | Karayel (iç); müşteri teyidi kayıtlı değil | Teslimat, değer sayılmaz | n/a | İç; QBR'da teslimat olarak |
| D-02 | 2026-09-15 | H3 | Geçmiş iddia | "Defne'ye %45 maliyet tasarrufu sağladık" (Eylül QBR sunumu) | Yok | %45; kimin, nasıl hesapladığı bilinmiyor | Belirsiz | QBR sunumu | Kimse | Yöntemi olmayan tahmin, kanıt değil | n/a | **Hiçbir yerde kullanılmaz.** D-06 bunun yerine geçer. QBR proje ayında yapıldı ve o sırada Eylül faturası kapanmamıştı; rakam faturadan ölçülmüş olamaz. |
| D-03 | 2026-10-10 | H1 (bizim okumamız) | Teslimat | Looker eğitimi (Eylül QBR aksiyonu) | Yok | Sonuç henüz ölçülmedi: eğitim sonrası Looker kullanımı ve rapor sahipliği, kaynağı müşteriyle belirlenecek, 14 Ocak | Ekim 2026 | Hesap notları | Karayel (iç) | Teslimat | n/a | İç; QBR'da teslimat olarak |
| D-04 | 2026-10 | H3 | Teslimat | FinOps maliyet incelemesi (çeyreklik) | Yok | Sonuç henüz ölçülmedi: hangi öneriler uygulandı ve etkisi ne oldu, Ocak incelemesinde | Ekim 2026 | Hesap notları | Karayel (iç) | Teslimat | n/a | İç; QBR'da teslimat olarak |
| D-05 | 2026-11-28 | H1 | Sonuç | Günlük teslimat raporu "artık 20 dakikada hazır" | 2 saat (Nisan 2026, sözlü, ölçülmedi) | 20 dk; <15 dk hedefine ulaşılmadı | 28 Kasım 2026 itibarıyla | Veri ekibi lideri, toplantıda sözlü | Veri ekibi lideri (müşteri), yazılı değil | Müşteri beyanı | Kurulmadı; neyin değiştiği sorulmadı | İç; QBR'da "veri ekibi liderinin aktarımı" etiketiyle, sonuç rakamı olarak değil |
| D-06 | 2026-12-20 | H3 | Sonuç | Aylık BigQuery harcaması düştü | Haziran–Ağustos 2026: 50.100 USD (aylık 16.200 / 17.100 / 16.800) | Eylül–Kasım 2026: 31.300 USD; 18.800 USD (%37,5) düşüş; Kasım'da 9.400 USD | Haziran–Ağustos ile Eylül–Kasım 2026 karşılaştırıldı. Proje ayı Eylül dahil, yani temkinli. Aralık dışarıda. | Faturalama dosyası (iki taraf da görüyor); `usage` | Karayel KAM (script); müşteri yazılı teyit etmedi | **Doğrulanmış** (harcama değişimi) | Bizim okumamız: düşüş Eylül'deki bölümleme projesiyle başlıyor; sorgu hacmi gibi başka nedenler dışlanmadı | İç; Defne ile QBR ve yenileme, "BigQuery harcaması" olarak; toplam faturaya ya da "tasarruf" ifadesine genellenmez. Kamuya açık kullanım yok (yazılı izin yok). D-02'yi düzeltir. |
| D-07 | 2026-12-20 | H2 | Sonuç (olumsuz) | Aralık 2026 hedefi (3/3) kaçtı | 0/3 (Nisan 2026) | 1/3; 2 uygulama bekliyor | Nisan–Aralık 2026 | Hesap notları; Eylül QBR aksiyon listesi | Karayel (iç); müşteriyle teyit edilmedi | Doğrulanmış (durum) | Neden (hesap notları): müşteri uygulama sahiplerini atamadı; bu Eylül QBR aksiyonuydu ve hâlâ açık. Bizim taraftaki GKE P2 kaydı da 3 haftadır açık. | İç; QBR'da açık konu olarak, iki tarafın aksiyonuyla birlikte |

## 3. Karpuz kontrolü

Kullanım (script): toplam harcama Eylül–Kasım'da Haziran–Ağustos'a göre %8,5 düştü (115.000 USD'den 105.200 USD'ye). Aynı dönemde BigQuery %37,5 düştü, GKE %45,2 arttı (16.600 USD'den 24.100 USD'ye). GKE Temmuz'dan Kasım'a her ay büyüdü, ama Temmuz'dan beri yeni taşıma yok.

| Bayrak | Durum | Ne yapılmalı |
| --- | --- | --- |
| Kullanım artıyor, iki çeyrektir doğrulanmış değer yok | **Var, GKE'de.** Bu tarafta yalnızca bir teslimat (D-01) ve kaçan bir hedef (D-07) var | Artışın nedenini TAM ile çıkar; taşınan uygulamanın sonuç ölçüsünü 14 Ocak'ta tanımla; P2 kaydını QBR'dan önce kapat |
| Tabanı olmayan hedef | **Var.** H1'in tabanı ölçülmedi; H3'ün sayısal hedefi yok | H1 için ölçümü şimdi başlat (ilk ölçülmüş değer yeni taban olur); H3 hedefini birim ölçüyle bağla |
| Sponsor gitti | **Var.** CIO Ekim'de ayrıldı, yeni CIO 4 Ocak'ta başlıyor. Rakip görüşmesi duyumu var (hipotez) | Plan taslak sayılır; QBR'da yeniden teyit edilecek. Yeni CIO'ya yalnızca doğrulanmış satırlar sonuç olarak gider, diğerleri etiketleriyle. İlişki planı ayrı bir iş (champion-tracker). |
| Yalnızca müşteri beyanı | Yok (D-06 doğrulanmış); ama H1 yalnızca beyana dayanıyor | Bkz. H1 ölçümü |

İlişki tarafı da zayıf: müşterinin aksiyonu Eylül'den beri açık, bizim P2 kaydımız 3 haftadır açık. Müşteri ayrıca kredi ya da taahhütte esneklik istedi; bu değer kaydının konusu değil ve onayı Satış Direktörü'nde. **Sonuç: karpuz riski var.** BigQuery'deki değer gerçek ve ölçülmüş; GKE'de kullanım artıyor ama değer görünmüyor.

## 4. Not

- **Ne değişti:** Önceden bir değer kaydı yoktu, notlardan kuruldu. %45 iddiası emekliye ayrıldı; yerine D-06 geçti.
- **Doğrulanmamış olanlar ve nasıl doğrulanacağı:**
  - D-05 (20 dk): Raporu üreten işin çalışma kaydından birkaç haftalık süre istenmeli. Nisan'daki 2 saat ölçülemez; eski bir kayıt bulunmazsa beyan olarak kalır.
  - D-06'nın nedeni: QBR'da müşteriye sorulmalı ve yazılı teyit istenmeli. Sorgu hacmi müşterinin kendi sorgu verisinden birlikte kontrol edilmeli.
  - D-07'nin nedeni: BT altyapı müdürüyle teyit edilmeli.
- **QBR'a hazır:** D-06 (nedeni soru olarak), D-01, D-03 ve D-04 teslimat olarak, D-07 açık konu olarak, D-05 etiketiyle. D-02 kullanılmaz.
- **Vaka çalışması:** D-06 aday ama henüz hazır değil. Üç şey eksik: (1) müşterinin nedeni teyit etmesi, (2) Kanıt noktaları bölümüne kaydedilmiş yazılı izin (veri ekibi liderinin sözlü onayı yetmez), (3) izni verecek yetkili rol; yeni CIO henüz başlamadı.

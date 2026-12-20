# Defne Lojistik · strateji haritası

20 Aralık 2026 · Hazırlayan: KAM, Karayel Bulut · Kurgu şirket, test

**Özet.** Defne kendi faaliyet raporunda üç öncelik yazıyor: soğuk zincir kapasitesini 2028'e kadar ikiye katlamak (Manisa, 2027 4Ç), her sevkiyatın maliyetini gün sonunda bilmek, karbon yoğunluğunu 2030'a kadar %30 azaltmak. İkincisi veri platformu işimize en yakın olanı; Kasım'daki iş ilanı maliyet modelinin BigQuery üzerinde kurulduğunu gösteriyor. Birincisine depo uygulamalarının taşınmasıyla dokunabiliriz (bizim okumamız). Üçüncüsüne onaylı teklifimizde karşılık yok. 2027 bütçesi büyük olasılıkla yeni CIO gelmeden kesinleşti (çıkarım). AWS görüşmesi kulis düzeyinde bir hipotez.

## Öncelikler

| # | Kendi sözleri (kaynak, tarih) | Operasyonel anlamı (bizim okumamız) | Raporlanan KPI | Sahibi (rol) | Süre / tutar |
| --- | --- | --- | --- | --- | --- |
| Ö1 | "2028'e kadar soğuk zincir kapasitemizi iki katına çıkaracağız." (Faaliyet Raporu 2025, GM mesajı, 2026-03-20) · "Manisa'da 40.000 m² soğuk hava deposu yatırımı için yönetim kurulu kararı alınmıştır" (KAP, 2026-09-14) | Yeni depolar devreye girecek; depo uygulamaları ve altyapı bu büyümeyi taşımalı | Kapasite göstergesi pakette yok | Genel Müdür; yatırım kararı YK | 2028 · Manisa 1,2 milyar TL, 2027 4Ç |
| Ö2 | "Her sevkiyatın maliyetini gün sonunda bilen bir şirket olacağız." (FR 2025, GM, 2026-03-20) · "sevkiyat maliyet modelini BigQuery üzerinde gerçek zamanlı hale getirecek ekibe" (iş ilanı, 2026-11-05) | Operasyon ve maliyet verisi her gün, sonra gerçek zamanlı bir araya gelmeli | Sevkiyat başına maliyet: 41,2 TL (2025) | GM (hedef); CFO (maliyet); veri ekibi (model) | Tarih verilmemiş |
| Ö3 | "Karbon yoğunluğumuzu 2030'a kadar %30 azaltma hedefimiz var." (FR 2025, GM, 2026-03-20) | Emisyon düzenli ölçülüp raporlanmalı | Ton-km başına emisyon (değer pakette yok) | GM; sürdürülebilirlik sahibi belirsiz | 2030 |

Raporlanan diğer KPI: zamanında teslimat oranı %93,4 (2025); hedef belirtilmemiş.

Öncelik sayılmayanlar:
- AWS: "Sektör kulisine göre Defne Lojistik bulut tarafında AWS ile görüşüyor." (ekonomi sitesi, 2026-11-20; şirket açıklaması yok). Hesap notlarında veri ekibi liderinden aynı yönde bir duyum var. Hipotez.
- "Tüm sistemlerimizi şirket içinde tutmayı tercih ediyoruz." (Lojistik Dergisi, 2024-05-02, eski GM Yardımcısı). 18 aydan eski, yalnızca arka plan; bugünkü Google Cloud kullanımıyla da çelişiyor.

## Bütçe ve karar döngüsü

- Hesap dönemi takvim yılı; bütçe Ekim-Kasım'da YK onayından geçiyor (FR 2025, belirtilmiş).
- 2027 bütçesi yeni CIO 4 Ocak 2027'de başlamadan onaylanmış olmalı; CIO'nun değişiklikleri yıl içi revizyonla gelir (çıkarım).
- Manisa yatırımı 2027 sonuna kadar capex'i bağlıyor; aynı zamanda yeni depo sistemleri için ihtiyaç doğuruyor (çıkarım).
- Taahhüdümüz 31 Mart 2027'de bitiyor, yani mali yılın ortasında; yenilemenin 2027 bütçesinde hangi kalemde durduğu bilinmiyor.

## Nasıl yardımcı oluruz

| Öncelik | Yardım (onaylı tanım) | Kanıt | Yardım etmediği yer |
| --- | --- | --- | --- |
| Ö1 | "Yönetilen GKE ve veri platformu hizmeti"; "Taşıma projeleri adam/gün ile". GKE'ye taşınmayı bekleyen depo uygulamaları Manisa için zemin olabilir (bizim okumamız, doğrulanacak) | İzinli kanıt yok | Fiziksel kapasite, inşaat, depo otomasyonu |
| Ö2 | "Yönetilen GKE ve veri platformu hizmeti"; "çeyreklik FinOps maliyet incelemesi" | Anonim vaka: bir perakende zincirinde BigQuery aylık maliyeti bölümleme ve kümeleme ile %35 düştü (2025). Defne'nin kendi Eylül sonucu değer kaydında ölçülecek | Hangi maliyetin sevkiyata yazılacağı Defne'nin iş kuralı |
| Ö3 | Onaylı teklifte karşılığı yok | Yok | Emisyon ölçümü ve metodolojisi. Haritada kalıyor; teklif buna uydurulmadı |

## Toplantıda doğrulanacak sorular

1. (Ö2) "Gün sonunda maliyet" için hedef tarih var mı? İlandaki gerçek zamanlı model ile günlük teslimat raporu aynı veri hattının parçası mı?
2. (Ö1) Manisa deposu hangi uygulamalarla çalışacak; GKE'ye taşınmayı bekleyen iki depo uygulaması bunların arasında mı?
3. (Ö3) Ton-km başına emisyon bugün nerede, nasıl hesaplanıyor? Sürdürülebilirlik raporu planlanıyor mu?
4. (Bütçe) 2027 bütçesinde bulut harcaması nasıl planlandı; 31 Mart sonrası dönem hangi kalemde?
5. (Yeni CIO) İlk aylarında altyapı ve platform stratejisini yeniden değerlendirmeyi planlıyor mu? (Rakip adı anılmadan sorulur.)
6. (KPI) Zamanında teslimat oranı için 2027 hedefi nedir?

## Kaynaklar

- Güncel: Faaliyet Raporu 2025 (2026-03-20), KAP açıklaması (2026-09-14), iş ilanı (2026-11-05).
- Hipotez: ekonomi sitesi haberi (2026-11-20). Arka plan: Lojistik Dergisi röportajı (2024-05-02).
- Bulunamadı: sürdürülebilirlik raporu. Pakette yok (web araması yapılmadı): yatırımcı sunumu, finansal tablolar, basın bültenleri.
- İç kaynak: hesap notları (Aralık 2026). Bağlantılar pakette yok; hepsi defne-kamu-kaynaklari.md'den.

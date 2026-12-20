# Defne Lojistik · başarı planı ve değer kaydı

20 Aralık 2026 · Kaydın sahibi: KAM, Karayel Bulut · Bağlam: karayel-company-context.md · Öncelik kodları (Ö1-Ö3): 1-customer-strategy-decoder/strateji-haritasi.md

**Özet.** Kayıt bugün açıldı. Nisan'daki başarı planını kabul eden sponsor Ekim'de ayrıldı, H2'nin tarihi (Aralık 2026) doldu. Plan yeni CIO ile yeniden kabul edilmeli; aşağıdaki yenileme bir taslak. Tek doğrulanmış sonuç BigQuery: Eylül-Kasım harcaması Haziran-Ağustos'a göre %37,5 düştü (50.100 → 31.300 USD, fatura, script). Düşüşü Eylül bölümleme projesine bağlamamız bizim okumamız. Rapor süresi 20 dakika ama bu müşteri beyanı; 2 saatlik başlangıç hiç ölçülmedi ve 15 dakika hedefi henüz tutmadı. GKE taşıması 1/3'te kaldı. Eylül QBR'ındaki "%45 tasarruf" iddiasının yöntemi yok; o tarihte Eylül faturası bile oluşmamıştı. D-01 olarak kayda geçti ve D-03 ile düzeltildi. Karpuz testi kısmi çıktı: değer kısmen gerçek, ilişki zayıf, iki hedef gecikmede.

## Başarı planı · yenileme taslağı (müşteriyle kabul edilmedi)

30/60/90 kontrolleri 14 Ocak 2027 QBR'ından sayılıyor: 13 Şubat, 15 Mart, 14 Nisan 2027.

**H1 · "Günlük teslimat raporu 15 dakikanın altında hazır olsun"** · Ö2'ye bağlı (bizim okumamız)
- Başlangıç: 2 saat (Nisan 2026 planı; ölçüm kaydı yok, müşteri beyanı).
- Ölçüm: rapor işinin başlangıç-bitiş süresi, iş/zamanlayıcı kayıtlarından; veri ekibi ve TAM ölçer, haftalık.
- Hedef: 15 dakikanın altı; tarih QBR'da kararlaştırılacak. İlk değer hissedildi (Kasım'da 20 dk, beyan).
- 30: ölçüm kuruldu, 4 haftalık veri var · 60: haftalık medyan raporlanıyor · 90: hedef tutuyor mu.
- Kabul: Nisan 2026, eski sponsor dönemi. Yeni tarih kabul edilmedi.

**H2 · "Üç eski depo uygulaması GKE'ye taşınsın"** · Ö1'e bağlı (bizim okumamız)
- Başlangıç: 0/3 (Nisan 2026). Şimdi 1/3 (Temmuz 2026).
- Ölçüm: üretimde GKE'de çalışan uygulama sayısı ve eski sunucuların kapatılması (Compute Engine faturası); TAM ve BT altyapı, aylık.
- Hedef: 3/3. Aralık 2026 tarihi kaçtı; yeni tarih uygulama sahipleri atanınca konacak.
- 30: sahipler atandı, GKE ağ kaydı (P2) kapandı · 60: 2. uygulama taşındı · 90: 3. uygulama taşındı.
- Kabul: Nisan 2026. Yeni tarih kabul edilmedi.

**H3 · "BigQuery maliyeti kontrol altında olsun"** · Ö2'ye bağlı
- Başlangıç: Nisan'da sayısal başlangıç yazılmamıştı. Proje öncesi faturadan alındı: Haziran-Ağustos 2026, 3 ayda 50.100 USD (script).
- Ölçüm: aylık BigQuery harcaması, fatura; KAM, aylık ve FinOps incelemesinde.
- Hedef: sayısal hedef yok. QBR'da Eylül-Kasım seviyesinin (3 ayda 31.300 USD) korunması önerilecek. İlk değer Ekim 2026'da geldi.
- Kabul: Nisan 2026, sayısal hedef olmadan.

**H4 (aday) · "Sevkiyat maliyet modeli BigQuery'de gerçek zamanlı"** (Defne iş ilanı, 2026-11-05) · Ö2. Müşteriyle konuşulmadı. Bizden destek isteyip istemedikleri QBR'da sorulacak.

## Değer kaydı

| # | Sonuç | Başlangıç | Ölçülen | Dönem | Kaynak | Doğrulayan | Durum | Kullanım |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D-01 | "Defne'ye %45 maliyet tasarrufu sağladık" (15 Eylül 2026 QBR sunumu) | yok | %45 | belirsiz | belirsiz; hesabı yapan belli değil | kimse | tahmin, yöntemi yok | Kullanılmaz; D-03 düzeltiyor |
| D-02 | Günlük teslimat raporu süresi | 2 saat (Nisan 2026, ölçümsüz) | 20 dk | Nisan → 28 Kasım 2026 | Veri ekibi lideri, toplantıda sözlü | Müşteri, sözlü | müşteri beyanı | İç; QBR'da etiketle |
| D-03 | BigQuery harcaması, Eylül bölümleme projesi sonrası | 50.100 USD (Haz-Ağu 2026) | 31.300 USD (Eyl-Kas 2026): −18.800 USD, −%37,5 | Haz-Kas 2026 | Fatura dosyası (2026-12-19), qbr_metrics.py | KAM, iki tarafın gördüğü faturadan | doğrulanmış (harcama); projeye bağlanması bizim okumamız | İç, QBR, yenileme. Kamuya: hayır |
| D-04 | GKE taşıması (olumsuz) | 0/3 (Nisan 2026) | 1/3; Aralık hedefi kaçtı | Nis-Ara 2026 | Proje kaydı; GKE aylık 3.500 → 6.200 USD, Haz → Tem (script) | KAM/TAM | doğrulanmış | İç, QBR |
| D-05 | Looker eğitimi (10 Ekim), FinOps incelemesi (Ekim): sonuç ölçülmedi | — | ölçülmedi | Ekim 2026 | Eylül QBR aksiyonları | KAM | teslimat, değer değil | QBR'da teslimat olarak |

Hepsi 2026-12-20'de kaydedildi. Rakamlar `script-ciktisi-usage-nis-kas.json` dosyasından alındı; Aralık kısmi olduğu için dışarıda tutuldu.

- **D-03 yöntemi:** son çeyrek (Eyl-Kas) önceki çeyrekle (Haz-Ağu) karşılaştırıldı. Proje ayı olan Eylül "sonra" penceresine girdiği için rakam temkinli. Aynı dönemde toplam fatura %8,5 düştü (115.000 → 105.200 USD); toplamda %45'lik bir düşüş yok. Doğrulanmayan kısım düşüşün kaynağı: bölümleme mi, sorgu hacmi mi? Bunun için SKU bazında BigQuery tüketimi (taranan veri) istenecek ve veri ekibi liderinden yazılı teyit alınacak.
- **D-01:** %45 bugün yalnızca en yüksek ay en son ayla kıyaslanırsa çıkıyor (Temmuz 17.100 → Kasım 9.400 USD, script'in aylık değerleri). 15 Eylül'de bu veri yoktu.
- **Referans izni:** veri ekibi lideri "Bu BigQuery sonucunu başkalarına anlatabilirsiniz" dedi, ama sözlü. Kanıt noktaları'na yazılı izinle girer; izni kimin verebileceği de belirsiz. Bunu ilk CIO görüşmesinde istemeyin, yenilemenin yönü netleştikten sonra isteyin.

## Karpuz testi

Toplam harcama son çeyrekte %8,5 düştü. Yani kabuk da tam yeşil değil.
1. **Sponsor gitti** (Ekim), yeni CIO ile tanışmadık. → QBR'dan önce tanışma (ilişki planı).
2. **H1'in ölçülmüş başlangıcı yok**, tek kayıt müşteri beyanı. → QBR'da ölçüm yöntemi kararı.
3. **GKE harcaması son çeyrekte %45,2 arttı ama H2 1/3'te.** Kullanım artıyor, hedef ilerlemiyor. Compute Engine aynı dönemde %1,8 arttı: Temmuz'da taşınan uygulamanın eski sunucuları açık mı? Bu bir soru, tespit değil. → Sonraki FinOps incelemesinde ele alınacak.
4. **Doğrulanmamış %45** yeni CIO önünde tekrarlanırsa güven kaybettirir. → Yalnızca D-03 kullanılacak.
5. **Doğrulanmış tek değer (D-03) tüketimi düşürüyor.** Taahhüt temposuna etkisi QBR'da script ile hesaplanacak; bu adımda hesaplanmadı.

## QBR'a hazır olanlar

- Sonuç olarak: D-03. Etiketli: D-02 ("veri ekibinizin aktardığı"). Gecikme olarak: D-04, sebepleriyle (uygulama sahipleri atanmadı; P2 bizde açık). Teslimat olarak: D-05. Kullanılmayacak: D-01.
- Vaka çalışması adayı: D-03, yazılı izin gelirse.

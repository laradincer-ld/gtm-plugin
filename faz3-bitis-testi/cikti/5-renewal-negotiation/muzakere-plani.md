# Defne Lojistik · yenileme müzakere planı (iç, müşteriyle paylaşılmaz)

20 Aralık 2026 (T-101) · Sahibi: KAM · Bağlam: karayel-company-context.md · Girdiler: 1-4. adımların çıktıları

**Özet.** T-180 ve T-120 kaçtı; hizalama için 14 Ocak QBR'ı kullanılacak. Seçenekler 21 Ocak'a, yazılı yön kararı 29 Ocak'a sıkıştı. Taahhüt run rate'e göre yaklaşık 427 bin USD'de kapanacak, eksik tüketim bedeli yaklaşık 86 bin USD. Önerim, "Mart'ta 3 yıl" yerine Ocak'ta seçenekleri yan yana koymak. Hedef 24 ay, ilk yıl run rate seviyesinde. Eksik tüketim yalnızca son basamakta, yeni bir taahhütle birlikte konuşulur.

## Gerçekler

- **Sözleşme:** 600.000 USD, 1 Nisan 2026 – 31 Mart 2027. Otomatik yenileme yok; yazılı bildirim dönem sonundan 60 gün önce (30 Ocak 2027 Cumartesi). Eksik tüketimin %50'si faturalanır. Fiyat liste fiyatından %4 indirimli; hizmet bedeli ayrı.
- **Tempo** (QBR script 03): %47,8 kullanıldı, sürenin %66,7'si geçti. Run rate ayda 35.066,67 USD; dönem sonu 427.266,67 USD; açık −172.733,33 USD (kredi sayılmazsa −177.733,33, script 04).
- **Değer:** D-03 doğrulanmış, D-02 müşteri beyanı, D-04 gecikme. **İlişki:** risk yüksek. Müşteri esneklik istiyor.
- **Google fiyat değişikliği:** 1 Nisan 2027'den geçerli olarak bazı servislerde (iç duyuru, 2026-12-01). Servisler ve oranlar elimizde yok.
- **Eksik bilgiler:** bağlamda Ticari şartlar, Fiyat listesi ve Rakipler yok. Bilinmeyenler: fiyat kilidi ve endeksleme, kredinin sayılıp sayılmadığı, faturanın liste mi net mi olduğu, Karayel'in Google'a karşı taahhüdü.

## Takvim

| Adım | Normal | Bu hesapta |
| --- | --- | --- |
| T-180 iç inceleme / T-120 hizalama | 2 Ekim / 1 Aralık 2026 | Kaçtı; bugün inceleme, 14 Ocak'ta QBR |
| T-90 teklif | 31 Aralık 2026 | 21 Ocak'a kadar seçenekler |
| T-60 bildirim | 30 Ocak 2027 | 29 Ocak Cuma'ya kadar yazılı yön kararı |
| T-30 imza | 1 Mart 2027 | Ramazan Bayramı'ndan önce (yaklaşık 9-11 Mart; teyit edin) |

Kaybettiğimiz: ayrı bir EBR ve değer ölçümü için süre. Bir AWS seçeneği varsa bizden önce şekillenmiş olabilir.

## Alternatifler

| Alternatif | Olasılık | Dayanak | Müşteriye maliyeti | Bize maliyeti |
| --- | --- | --- | --- | --- |
| Run rate seviyesinde küçük yenileme | Yüksek | Run rate, esneklik talebi | Düşük | Hacim düşer |
| Taahhütsüz devam | Orta | Hipotez | İndirim kalkar | Güvence kalmaz |
| AWS'ye geçiş | Orta | Hipotez: kulis haberi, duyum, CIO'nun geçmişi | Üç ürünü taşımak; maliyet modeli BigQuery'de kuruluyor; eksik tüketim yine ödenir | Hesabın tamamı |
| Doğrudan Google ya da şirket içi | Düşük | Kanıt yok / 2024 röportajı | Yüksek | Hesabın tamamı |

Bizim alternatiflerimiz: mevcut şartla yenileme (gerçekçi değil, yeni bir açık yaratır), run rate seviyesinde yenileme, çok yıllı yenileme, taahhütsüz yeniden satış, hesabı bırakmak.

## Pozisyon

| | Açılış | Hedef | Walk-away |
| --- | --- | --- | --- |
| Yıllık taahhüt | 420.800 USD (12 × run rate) artı taşımaya bağlı ek dilim | 420.800 USD | Bunun altında taahhüt indirimi yok; taahhütsüz devam |
| Süre | 12, 24, 36 ay yan yana | 24 ay | 12 ay |
| Fiyat | %4 indirim | %4 | Ek indirim yalnızca 36 ay ya da ön ödemeyle |
| Eksik tüketim (~86.366,67 USD) | Sözleşme hükmü | Yeni taahhüde bağlanır | Yeni taahhüt olmadan feragat yok |

420.800 ve 86.366,67 USD script çıktısından türetildi; script dışında hesaplandı.

## Taviz merdiveni

Ucuzdan pahalıya. Her seferinde tek basamak; karşılığı alınmadan verilmez.

| # | Veririz | Karşılığında | Onaylayan |
| --- | --- | --- | --- |
| 1 | Taşıma atölyesi, TAM zamanı (adam/gün) | 28 Ocak'a kadar uygulama sahipleri ve tarihli plan | Onay kuralı eksik |
| 2 | Google taşıma kredisi başvurusu (sonuç için söz yok) | Planlanan iş yükleri yeni taahhüde girer | Satış Direktörü ve Google |
| 3 | Kademeli taahhüt | 24 ay | Satış Direktörü |
| 4 | %4'ün üzerinde ek indirim | 36 ay ya da ön ödeme, artı yazılı referans izni | Satış Direktörü |
| 5 | Eksik tüketimi yeni döneme bağlamak | 29 Ocak'a kadar yazılı yön, en az 24 ay, yılda en az 420.800 USD | Satış Direktörü; Google tarafı için kural eksik |

5. basamağın sınırı: run rate'teki yıllık brüt marj yaklaşık 38.454 USD (%9 × 427.266,67, türetildi). Tam feragat bunun iki katından fazlasına mal olur.

## İtirazlar

| İtiraz | Cevap | Basamak |
| --- | --- | --- |
| "Taşıma gecikti, esneklik istiyoruz" | Gecikmenin iki tarafı var: P2 kaydı bizde, uygulama sahipleri sizde. Tarihli bir planla değerlendiririz | 1, sonra 2 |
| "Yeni CIO platformu değerlendirecek" | Taahhütsüz seçenek de masada | 3 |

## Riskler ve roller

- **Riskler:** AWS değerlendirmesi; 29 Ocak'a kadar yön kararı çıkmaması; P2 kaydının açık kalması; fiyat duyurusunun ayrıntısının olmaması.
- **Roller:** KAM seçenekleri ve takvimi, TAM taşıma planını yürütür; Satış Direktörü onaylar, isterse CIO görüşmesine katılır.
- **Karar sizde ve Satış Direktörü'nde:** "Mart'ta 3 yıl" önerisi bildirim tarihinden sonraya düşüyor. Bu plan 36 ayı açılış değil, seçenek olarak tutuyor.

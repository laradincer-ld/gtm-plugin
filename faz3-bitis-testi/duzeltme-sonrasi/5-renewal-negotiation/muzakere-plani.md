# Defne Lojistik · yenileme müzakere planı (iç, müşteriyle paylaşılmaz)

20 Aralık 2026 · KAM, Karayel Bulut · Bağlam: `girdi/karayel-company-context.md` · Rakamlar: `commands.txt` K1-K5

**Özet.** Bugün T-101. T-180 ve T-120 geçti, yazılı bildirim tarihine 41 gün var. İç stratejideki "Mart'ta 3 yıllık taahhüt önermek" bu tarihten sonraya düşüyor. Önerim: yapıyı ve fiyatlı teklifi bildirimden önce vermek; çok yıllı dönem tek talep değil, seçeneklerden biri olur. Hedef: 1 Mart'ta imzalanmış, run rate'e göre boyutlanmış bir taahhüt, fiyat yapısı aynı. Defne'nin en olası alternatifi küçük ya da kısa bir yenilemeyle zaman kazanıp platformu değerlendirmek; AWS tarafı hipotez. Satış Direktörü onayı gerekenler `onay-talebi.md`'de.

## Durum

- Sözleşme: 600.000 USD, 1 Nisan 2026 – 31 Mart 2027, otomatik yenileme yok. Fesih/yenileme bildirimi dönem sonundan 60 gün önce, yazılı. Eksik kalan tutarın %50'si faturalanır. Fiyat Google listesi −%4, hizmet bedeli ayrı. Fiyat kilidi ve endeksleme özette yok.
- Tempo (K1): %47,8 tüketildi, sürenin %66,7'si geçti. Run rate dönem sonunda 427.266,67 USD gösteriyor (tahmin değil). Eksik tüketim bedeli 86.366,67 USD, kredi sayılmazsa 88.866,67 USD (K2).
- Değer: doğrulanmış tek kayıt D-03 (BigQuery −%37,5); "%45" kullanılmaz. Google 1 Nisan 2027'de bazı liste fiyatlarını değiştiriyor, ayrıntı elimizde yok.

## Takvim (T = 31 Mart 2027)

| Tarih | T | Adım |
| --- | --- | --- |
| 23 Ara Çar | T-98 | Satış Direktörü ile plan; sözleşme ve Google duyurusu okunur |
| 8 Oca Cum | T-82 | Onaylar elde; CIO dinleme görüşmesi (8 ya da 11 Ocak) |
| 14-15 Oca | T-76/75 | QBR (fiyat yok), ertesi gün müşteri notu (`musteri-notu.md`) |
| 20 Oca Çar | T-70 | Yenileme görüşmesi: yapı ve esneklik talebine yanıt |
| 26 Oca Sal | T-64 | Fiyatlı teklif (T-90'ın yerine) |
| 29 Oca Cum | T-61 | Bildirim için son iş günü (T-60, 30 Ocak, Cumartesi) |
| 1 Mar Pzt | T-30 | İmza hedefi |

Kaybettiğimiz: ayrı bir EBR'a vakit yok ve 2027 bütçesi biz konuşmadan onaylandı (çıkarım).

## Alternatifler

| Alternatif | Olasılık | Kanıt | Defne'ye maliyeti | Bize maliyeti |
| --- | --- | --- | --- | --- |
| Küçük ya da kısa yenileme, bu arada değerlendirme | Yüksek | Tempo, esneklik talebi | Düşük | Taahhüt geliri |
| AWS'ye geçiş ya da Manisa iş yüklerini oraya koymak | Orta, hipotez | Kulis haberi, duyum, CIO'nun 2025 AWS geçişi | BigQuery'deki maliyet modeli, rapor hattı ve GKE taşınır | Hesap ya da büyümesi |
| Bildirimsiz bitiş, doğrudan Google, şirket içi | Düşük | Kanıt yok | Yönetilen hizmet gider | Hesap |

600.000 USD ile yenileme gerçekçi değil; yedeğimiz taahhütsüz tüketim. Defne'nin olası hedefi (hipotez): bedelden kurtulmak ve zaman.

## Pozisyon

| | Açılış | Hedef | Bırakma / eskalasyon |
| --- | --- | --- | --- |
| Fiyat | Mevcut yapı | Aynı | Ek indirim yalnızca R4 ile |
| Süre | Aynı ve daha uzun dönem yan yana | En az mevcut uzunluk | Taahhütsüz devam |
| Hacim | 420.800 USD/yıl (K1) + taşıma planının büyümesi | ≥ 420.800 USD/yıl | Altı yalnızca R3 ile |

Bizim fiyat artışımız yok. Google'ın değişikliği indirimli yapı üzerinden Defne'ye yansır (çıkarım); ayrıntı gelmeden söylenmez. R3-R5 birlikte istenirse Satış Direktörü'ne çıkarız; marj tabanı bağlamda yok.

## Taviz merdiveni (ucuzdan pahalıya, her seferinde bir basamak)

| # | Veririz | Karşılığında | Onaylayan | Bize maliyeti |
| --- | --- | --- | --- | --- |
| R1 | Öne çekilmiş FinOps incelemesi, TAM'ın taşıma planı | Uygulama sahipleri (28 Ocak), yönetici sponsor | KAM (teklife dahil) | Ekip zamanı |
| R2 | Google taşıma kredisi başvurusu | Tarihli taşıma planı, 29 Ocak'a kadar yazılı yenileme bildirimi | Satış Direktörü ve Google; söz verilmez | Düşük |
| R3 | Run rate altında taahhüt | Daha uzun dönem | Satış Direktörü | Taahhüt geliri |
| R4 | Ek indirim | Çok yıllı dönem, ≥ 420.800 USD/yıl | Satış Direktörü | Puan başına yılda 4.208-4.383,33 USD, brüt kârın %11,1-11,6'sı (K4) |
| R5 | Eksik tüketim bedelini yeni taahhüde eklemek | Çok yıllı imza 1 Mart'a kadar, yeni başarı planı | Satış Direktörü; Google tarafında kural yok | Bedelin tamamına kadar, ertelenmiş ve riskte |

K4: 420.800 × 0,01 (tutar liste ise) ya da 420.800 / 0,96 × 0,01 (net ise); brüt kâr 420.800 × 0,09 = 37.872 USD (marj tüketime uygulandı varsayımı).

## Kim ne yapar, riskler

- KAM yürütür, fiyat ve taahhüt rakamını yalnızca onaylı teklifte verir. Satış Direktörü 20 Ocak'a katılır (öneri), TAM P2'yi ve taşıma planını anlatır. Marj, sağlık puanı ve AWS adı söylenmez. Eksik tüketim tutarı 20 Ocak'ta sözlü ve run rate etiketiyle açılır (karar sizde).
- Riskler: 29 Ocak'a kadar fesih bildirimi gelebilir; P2 20 Ocak'ta açıksa elimiz zayıflar.
- Eksik: krediyi sayma kuralı, bildirimsiz durum, tutarların liste mi net mi olduğu, taahhütsüz yapının fiyatı, Karayel'in Google'a taahhüdü.

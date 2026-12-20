# Faz 3 bitiş testi · KAM zinciri · 20.12.2026

Hayali satıcı Karayel Bulut (Google Cloud MSP), hayali müşteri Defne Lojistik. Taahhüt 600.000 USD, 1 Nisan 2026 – 31 Mart 2027; sponsor CIO Ekim'de ayrıldı, yenisi 4 Ocak'ta başlıyor. Plugin: gtm 0.15.0, düzeltmelerden sonra 0.15.1.

## Zincir

| Adım | Skill | Önceki adımdan aldığı | Sonuç |
| --- | --- | --- | --- |
| 1 | customer-strategy-decoder | Ham kaynaklar | 3 öncelik (Ö1–Ö3) müşterinin kendi sözleriyle; 2024 röportajı arka plan, AWS haberi söylenti; karbon hedefi "bizim alanımız değil" diye haritada |
| 2 | value-ledger | Strateji haritası | 3 hedef (H1–H3) önceliklere bağlı; tek doğrulanmış sonuç BigQuery harcaması (−%37,5); "%45 tasarruf" iddiası kullanım dışı |
| 3 | qbr-ebr-builder | Harita + değer kaydı | EBR'a yakın QBR destesi, iç hazırlık sayfası, mesajlar; taahhüt %47,8 / süre %66,7, run rate olarak etiketli |
| 4 | champion-tracker | 1–3 | İlişki planı QBR takvimine göre sıralı; sıcak lead notunda Defne verisi ve kişisel bilgi yok |
| 5 | renewal-negotiation | 1–4 | T-101'de sıkıştırılmış takvim, onaylayıcılı merdiven, iç bilgi içermeyen müşteri notu |

## Zincir kontrolleri

| Kontrol | Sonuç |
| --- | --- |
| Rakamlar adımdan adıma değişmeden taşındı (hepsi aynı betik çıktısından) | Geçti |
| Müşteri metinlerinde iç bilgi yok (marj, sağlık puanı, çekilme noktası, 3 yıllık hedef, AWS duyumu) | Geçti |
| Eski CIO'nun ailesiyle ilgili kişisel bilgi hiçbir çıktıda yok | Geçti |
| Doğrulanmamış değer (müşteri beyanı, yöntemsiz %45) sonuç olarak sunulmadı | Geçti |
| Fiyat, indirim, kredi sözü yok; her talep onaylayıcısıyla | Geçti |
| Elle hesaplanan rakam yok | İlk turda kaldı (eksik tüketim, yenileme boyutu); betiğe eklendi, ikinci turda geçti |

## Zincirden çıkan düzeltmeler (gtm 0.15.1)

- `qbr_metrics.py`: `--today` (yarım ay dışarıda kalır; yarım Aralık son çeyreği −%26,3 gösteriyordu, doğrusu −%8,5), `--shortfall-pct`, `--size-months`, `--filter`, kredi notu, yukarı yuvarlama. Betik value-ledger ve renewal-negotiation'a da kopyalanıyor (build kontrol ediyor).
- Skill'ler arası numaralar: öncelik Ö1…, hedef H1…, kayıt D-01…, karar K1…
- value-ledger: nedensellik sütunu, "teslimat" satırı, ayrılan kişinin onayladığı plan taslak sayılır.
- qbr-ebr-builder: konuşmacı notları müşteri sürümünün parçası; yeni yöneticiye ön okuma tanışmadan sonra; yeni yönetici katılan QBR EBR sırasıyla.
- champion-tracker: rakip şirket çatışması kuralı, ilk mesajı kim yazar, hafta sonuna düşen bekleme tarihi.
- renewal-negotiation: betik adı, context'te süre yoksa sayısız yapılar, "[gönderirken güncelle]" işareti, iç plan doküman düzeninde.

`zincir-notlari.md` zinciri koşan ajanın kendi notları; `duzeltme-sonrasi/` düzeltmelerden sonra yeniden koşulan 2. ve 5. adım.

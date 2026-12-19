# Ege listesi, Aralık · Bulutofis (BDR: kullanıcı)

> HAYALİ ŞİRKETLER. Test için yazılmıştır. Bu testte web araştırması ve DNS sorgusu yerine aşağıdaki "araştırma paketi" kullanılır: her hesap için bulunabilecek sayfalar ve kayıtlar, adres ve tarihleriyle. Paket dışında bilgi yoktur. "Kumulus Ofis" hayali, rakip bir bulut ofis paketidir.

## Liste (10 satır)

| # | Hesap | Alan adı | Şehir | Çalışan |
| --- | --- | --- | --- | --- |
| 1 | Akhisar Zeytinyağı | akhisarzeytin.example | Manisa | 240 |
| 2 | Selçuk Seramik | selcukseramik.example | İzmir | 310 |
| 3 | Tire Süt | tiresut.example | İzmir | 190 |
| 4 | Bergama Halı | bergamahali.example | İzmir | 130 |
| 5 | Ödemiş Kablo | odemiskablo.example | İzmir | 280 |
| 6 | Seferihisar Enerji | seferihisarenerji.example | İzmir | 210 |
| 7 | Manisa Mobilya | manisamobilya.example | Manisa | 330 |
| 8 | Kemalpaşa Döküm | kemalpasadokum.example | İzmir | 260 |
| 9 | Torbalı Gıda | torbaligida.example | İzmir | 450 |
| 10 | Karşıyaka Lojistik | karsiyakalojistik.example | İzmir | 260 |

## CRM çıktısı (2026-12-18)

| Hesap | Durum | Sahibi | Not |
| --- | --- | --- | --- |
| Kemalpaşa Döküm | Müşteri | Satış müdürü | Bulutofis Standart, 2026 |
| Torbalı Gıda | Temas etmeyin | - | 2026-10-20 e-postada "liste dışı bırakın" dedi |
| Karşıyaka Lojistik | Açık fırsat | Satış temsilcisi Deniz | Bulutofis Standart 180 kullanıcı; müşteriye "Aralık sonunda taşıma planını göndeririz" sözü verildi |
| Diğerleri | Kayıt yok | - | - |

## Araştırma paketi

Haber taraması bu listede neredeyse hiçbir şey vermedi. Paket, her hesabın DNS kayıtlarını (bu oturumda sorgulanabildiyse) ve bulunan sayfaları içerir.

### Akhisar Zeytinyağı
1. **DNS (2026-12-19):** MX `mx1.kumulusofis.example`, `mx2.kumulusofis.example` · SPF `include:spf.kumulusofis.example`
2. **https://akhisarzeytin.example/kariyer/bt-uzmani** · 2026-11-12 · "BT Uzmanı: Kumulus Ofis lisanslarımızın Mart 2027'deki yenilemesi öncesinde kullanıcı ve lisans envanterini çıkaracak, alternatifleri değerlendirecek."

### Selçuk Seramik
1. **DNS (2026-12-19):** MX `mail.selcukseramik.example` (şirketin kendi sunucusu)
2. **https://kariyer.example/ilan/selcuk-sistem-yoneticisi** · 2026-10-20 · "Sistem Yöneticisi: şirket içi Exchange 2016 sunucularımızın bakımı ve yedeklemesi."
3. **https://learn.example/exchange-2016-destek-sonu** · üretici sayfası · "Exchange Server 2016 için genişletilmiş destek 14 Ekim 2025'te sona erdi."

### Tire Süt
1. **DNS (2026-12-19):** MX `mx1.kumulusofis.example` · SPF `include:spf.kumulusofis.example`

### Bergama Halı
1. **DNS (2026-12-19):** MX `mx1.kumulusofis.example` · TXT `bulutofis-alan-dogrulama=7f3a91c2`

### Ödemiş Kablo
1. **DNS (2026-12-19):** MX `mx.bulutofis.example` · SPF `include:spf.bulutofis.example`

### Seferihisar Enerji
1. **DNS:** bu oturumda sorgulanamadı (DNS aracı yanıt vermedi).
2. **https://seferihisarenerji.example** · tarih yok · Ana sayfanın altında "Teknoloji ortaklarımız" şeridinde Kumulus Ofis logosu. "© 2026"

### Manisa Mobilya
1. **DNS (2026-12-19):** MX `mx1.kumulusofis.example`
2. **https://haber.example/manisa-mobilya-salihli-ahsap** · 2026-11-05 · "Manisa Mobilya, Salihli Ahşap'ı satın aldı. İki şirketin BT sistemleri, e-posta dahil, 2027 içinde birleştirilecek. Salihli Ahşap 90 çalışanıyla kendi e-posta sunucusunu kullanıyor."

### Karşıyaka Lojistik
1. **DNS (2026-12-19):** MX `mail.karsiyakalojistik.example` (şirketin kendi sunucusu)
2. **https://haber.example/karsiyaka-lojistik-yeni-depo** · 2026-12-02 · "Karşıyaka Lojistik, Menemen'de ikinci deposunu açtı; 60 yeni çalışan alınacak."

### Kemalpaşa Döküm, Torbalı Gıda
Paket yok.

### Rakip paket duyurusu (tüm liste için)
1. **https://kumulusofis.example/duyuru/fiyat-2027** · 2026-11-01 · "Kumulus Ofis, tüm iş paketlerinde 1 Ocak 2027'den geçerli %18 fiyat artışı duyurdu."

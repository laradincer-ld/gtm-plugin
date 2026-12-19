# Faz 2 bitiş testi · BDR zinciri · 19.12.2026

Hayali şirket: Poyraz Veri (yönetilen yedekleme ve felaket kurtarma). Hayali BDR: Deniz. Senaryo tarihleri 22-31 Aralık 2026. Plugin: gtm 0.13.0, düzeltmelerden sonra 0.13.1.

## Zincir

| Adım | Skill | Girdi | Sonuç |
| --- | --- | --- | --- |
| 1 · 22.12 | signal-radar | 14 satırlık Trakya listesi, HubSpot çıktısı, kamu kaynakları paketi | 1 tekrar birleşti, 1 şirket olmayan satır ayrıldı, 5 hesap elendi, 2 beklemede, 2 izleme. Hook-research'e 3 hesap |
| 2 · 23.12 | hook-research | 1. adımın devir listesi | 3/3 Gönder; Ergene, kullanıcının ilan teyidiyle B'den Gönder'e |
| 3 · 24.12 | cadence-designer (A) | 2. adımın kartları | 7 temas, 17 iş günü, 1 Ocak atlandı; takip tablosu 3 sekme |
| 4 · 28.12 | cadence-designer (D), Sheets bağlı | Google Sheets takip tablosu | 3 e-posta hazır, tablo güncellendi; "gönderdim" kaydı |
| 5 · 30.12 | cadence-designer (D), yeni oturum | Tablo + yapıştırılan gelen kutusu | Ret, olumlu yanıt, otomatik yanıt; onay sonrası tablo güncellendi |
| 6 · 31.12 | roleplay-sparring | Prova transkripti | Puanlama + 3 dosyalık senaryo kartı |
| 7 · 30.12 | meeting-handoff | Arama notu, gelen kutusu | Devir notu, kabul kontrolü, teyit ve hatırlatma |

## Zincir kontrolleri

| Kontrol | Sonuç |
| --- | --- |
| Hesaplar adımdan adıma doğru akıyor (14 → 3 → 3 → 1 toplantı, 1 ret, 1 izin) | Geçti |
| Kancalar ve tarihler beş adım boyunca değişmeden taşındı | Geçti |
| Selin Kaya'nın özel bilgisi (paylaşımdaki ve aramadaki) hiçbir çıktıda yok | Geçti |
| Doğrulanmamış forum iddiası hiçbir yerde kullanılmadı | Geçti |
| "%30" ve rakip notları hipotez olarak kaldı; yalnızca provada hata diye işaretlendi | Geçti |
| Ses: örnek mesajlardaki hitap, kapanış, somut gün ve saat | Geçti |
| 1 Ocak tatili her tarih hesabında doğru | Geçti |
| Ret her kanalı durdurdu; retten sonra giden LinkedIn isteği yakalandı | Geçti |
| Otomatik yanıt: dönüş + 1 iş günü, aralar ve arama blokları korunarak yeniden planlandı | Geçti |
| Yetki dışı sözler (ücretsiz deneme, %10, isimli referans) işaretlendi; teyit mesajında yok | Geçti |
| Uydurma bilgi | Bulunmadı |

## Bulunan sorunlar ve düzeltmeler (0.13.1)

1. **Ret onay bekliyordu.** Günlük çalıştırma, gelen kutusundaki reddi Deniz onaylayana kadar tabloya yazmadı. Gmail bağlı değilken ret yalnızca o günkü yapıştırmada duruyor; ertesi sabah yeni oturum kişiyi "bekliyor" görürdü. Düzeltme: ret aynı çalıştırmada tabloya yazılır (kalan adımlar "durdu", ret listesine satır); diğer çıkışlar onay bekler. Yeniden test: geçti.
2. **Sabah özeti uzundu** (610 kelime). Düzeltme: taslaklar hariç en çok yaklaşık 200 kelime; yeniden planlanan tarihler tabloya, özete yalnızca neyin nereye kaydığı. Yeniden test: 239 kelime.
3. **Devir notu "tek sayfa" değildi** (yaklaşık 1.700 kelime). Düzeltme: 400-600 kelime, sayma kontrolü, tekrarlar ve nitelendirme tablosu önce kısalır. Yeniden test: 752 kelime, sayma kontrolü eklendikten sonra 665 kelime; teyit taslağında söz yok.

## Düzeltilmeyen küçük notlar

- Kadans ret satırını her e-postaya koydu; context yalnızca ilk temas e-postasını söylüyor. Fazladan ret satırı zarar vermez, kapanış e-postasında garip duruyor.
- 1. gün çalıştırması "imzamda ad soyad ve unvan var" cümlesini dar okuyup gereksiz bir imza uyarısı yazdı.
- 2. gün oturumu "siz" dedi, önceki oturumlar "sen". Yeni oturum hitap biçimini bilmiyor.
- Rol oyununda tek arama için ayrıca debrief dosyası yazıldı; bunun bir kısmı test isteminden kaynaklandı.

## Google Sheets

Takip tablosu Lara'nın Drive'ında "TEST · Poyraz Veri kadans takip (hayali veri)" adıyla açıldı. Kadans dosyasıyla hücre hücre karşılaştırma: 0 fark. İki günlük çalıştırmada skill tabloyu Sheets bağlantısıyla kendisi okudu, yazdı ve geri okuyup doğruladı. Son hâli `cikti/takip-tablosu-son/` altında CSV olarak duruyor (tablo kimliği çıkarıldı).

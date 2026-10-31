# company-context.md · Nirengi Siber Güvenlik

_İlk taslak · 2026-09-26 · GTM Müdürü için hazırlandı; şirketin kendi klasöründe ve Claude projesinin talimatlarında durur._
_Her satır kaynağını taşır. "(hipotez: ...)" doğrulanmamış çıkarımdır; "[[SORU Sx: ...]]" sorular.md'deki açık sorudur, numarasız sorular düşük önceliklidir. Kişi adları yerine roller yazıldı._

## Kaynaklar
| Belge | Tarih | Yazan | Hangi bölümler |
| --- | --- | --- | --- |
| nirengi-web-sitesi.md — nirengi.example ana sayfa, /hizmetler, /hakkimizda, /is-ortaklari, /kariyer ve altbilgi | 2026-09-20 (kayıt tarihi) | Şirket, kamuya açık web sitesi (yazan birim belirtilmemiş) | Ürün ve teklif, Firma bilgileri, Firma tanıtımı, ICP, Partner ekosistemi, GTM motion (kariyer ilanları) |
| nirengi-hizmet-brosuru-2025.md | Mart 2025 | Pazarlama ekibi | Ürün ve teklif (paket kapsamları), Kanıt noktaları, Firma tanıtımı |
| nirengi-fiyat-listesi-2026.csv | Yürürlük 2026-01-01 | Belirtilmemiş | Fiyat listesi, Ticari şartlar (para birimi, KDV, kur) |
| nirengi-satis-direktoru-eposta.md — hoş geldin e-postası | 2026-09-15 | Satış Direktörü | İndirim ve onay, Ticari şartlar, Müşteri yönetim modeli, Partner ekosistemi, Rakipler, Kanıt noktaları (referans izinleri) |
| nirengi-crm-export-2026-q1-q3.csv — 14 fırsat, kapanışlar 2026-02-14 ile 2026-09-10 arası | Export tarihi belirtilmemiş | CRM kayıtları (sistem adı bilinmiyor) | GTM motion, ICP, Rakipler, İndirim ve onay (liste karşılaştırması) |

- Web ve broşür pazarlama metnidir: kamuya açık, ama tekliflerde kullanılacak onaylı metin olduğu teyit edilmedi.
- Broşür 18 aylık; paket kapsamları için kullanıldı, fiyat ve bugünkü teklif için değil. İçindeki rakamlar doğrulanmadı.
- İndirim, onay ve ticari şartlar için tek kaynak Satış Direktörü e-postası; kuralların sahibi o ve belirttiği roller.
- CRM export'undan yalnızca sayılar ve toplamlar alındı; müşteri adları ve iletişim kişileri alınmadı (bkz. Veri politikası).

## GTM motion
_Son güncelleme: 2026-09-26 · Kaynak: Satış Direktörü e-postası (2026-09-15), CRM export Q1-Q3 2026, web sitesi (2026-09-20)_
- Motion: (hipotez: hibrit, partner ağırlıklı — yeni satışın çoğu bayilerden ve Splunk/Microsoft co-sell'den, yanında finans odaklı doğrudan kurumsal satış; self-serve yok. Kanıtlar aşağıda) [[SORU S1: Yeni satışın ne kadarı bayi, Splunk co-sell, Microsoft co-sell ve doğrudan satıştan geliyor?]]
- "Anlaşmaların önemli kısmı bayilerden ve Splunk/Microsoft co-sell'den geliyor." (kaynak: Satış Direktörü e-postası, 2026-09-15)
- Q1-Q3 2026'da 14 fırsatın 8'i partner kaynaklı (4 co-sell: 2 Splunk, 2 Microsoft; 4 bayi), 5'i doğrudan, 1'i etkinlik. (kaynak: CRM export)
- Kazanma: co-sell 4 fırsatın 4'ü, bayi 4'ün 2'si, doğrudan 5'in 2'si, etkinlik 1'in 0'ı. Kazanılan 8 fırsatın 6'sı partner kaynaklı. (kaynak: CRM export)
- Web sitesinde yalnızca "Uzmanla görüşün" ve "Teklif isteyin" çağrıları var; fiyat sayfası, deneme ya da kendi kendine satın alma yok. (kaynak: web ana sayfa, 2026-09-20)
- Açık pozisyonlar: Kanal Yöneticisi (Ankara; bayi ağını büyütmek, Splunk/Microsoft co-sell fırsatlarını yönetmek) ve Kıdemli Kurumsal Satış Yöneticisi (İstanbul; finans sektöründe yeni müşteri). (kaynak: web /kariyer, 2026-09-20)
- Kazanılan tutarın kaynağa göre dağılımı (hesaplama, CRM Q1-Q3 2026; toplam 610.900 USD, tutar alanının tanımı belirsiz [[SORU S4]]): co-sell 457.200 USD (~%75), bayi 129.600 USD (~%21), doğrudan 24.100 USD (~%4). Bu, dönemin yeni fırsatlarıdır; şirketin toplam gelir dağılımı değildir.

## Müşteri yönetim modeli
_Son güncelleme: 2026-09-26 · Kaynak: Satış Direktörü e-postası (2026-09-15)_
- Segmente göre karışık: en büyük 15 hesap KAM modelinde; kalan müşterilerin sahibi yok. (kaynak: Satış Direktörü e-postası)
- En büyük 15 hesabı Satış Direktörü ve iki kıdemli satışçı yönetiyor; her birinin yıllık hesap planı var. (kaynak: Satış Direktörü e-postası)
- Kalan müşteriler için ayrı bir müşteri başarısı ekibi yok, destek ekibi bakıyor; Satış Direktörü'ne göre "bunu toparlamamız lazım". (kaynak: Satış Direktörü e-postası)
- Kalan müşterilerin yenilemesi ve ek satışı kimin sorumluluğunda, bu grupta kaç müşteri var: [[SORU S2: 15 hesap dışındaki müşterilerin yenileme ve ek satışını kim takip ediyor, hedef model ne, kaç müşteri var?]]
- (hipotez: broşürdeki "60'tan fazla kurumsal müşteri" doğruysa 45'ten fazla müşteri sahipsiz; rakam Mart 2025 tarihli ve doğrulanmadı)
- İlk 15 hesapta yenileme ve büyüme: (hipotez: hesap sahibinin yıllık hesap planının parçası; e-posta bunu açıkça söylemiyor)

## Ürün ve teklif
_Son güncelleme: 2026-09-26 · Kaynak: web sitesi (2026-09-20), hizmet broşürü (Mart 2025), fiyat listesi 2026, Satış Direktörü e-postası (2026-09-15)_

Aşağıdaki açıklamalar web sitesinden ve broşürden alındı; tekliflerde kullanılacak onaylı metin oldukları teyit edilmedi. [[SORU S13: Web'deki tanıtım ve hizmet metinleri tekliflerde kullanılabilecek onaylı metin mi?]]

**Yönetilen SOC** — "7/24 izleme, SIEM yönetimi, tehdit avcılığı. Standart ve Gelişmiş paketler; EPS (saniyedeki olay sayısı) bazında." (web sitesinden, /hizmetler; onaylı metin olarak teyit edilmeli)
- SOC Standart: "7/24 izleme ve SIEM yönetimi, 500 EPS'e kadar"; kimler için: "Orta ölçekli kurumlar". (kaynak: broşür, Mart 2025)
- SOC Gelişmiş: "Standart + tehdit avcılığı, 2.000 EPS'e kadar"; kimler için: "Bankalar, enerji şirketleri". (kaynak: broşür, Mart 2025)
- Çelişki: web tehdit avcılığını SOC'un genel tanımında sayıyor; broşüre göre yalnızca Gelişmiş pakette. [[SORU S15: Tehdit avcılığı yalnız Gelişmiş pakette mi (broşür), yoksa tüm SOC'ta mı (web)?]]
- Satış birimi: aylık SOC bedeli + tek seferlik kurulum. (kaynak: fiyat listesi 2026)
- SOC'ta minimum süre 12 ay. (kaynak: Satış Direktörü e-postası)

**Sızma testi** — "Harici ve dahili, yıllık." (web sitesinden; onaylı metin olarak teyit edilmeli). Kapsam: 50 dış IP ve 1 iç ağ segmentine kadar, yıllık. (kaynak: broşür; fiyat listesi 2026). Birim: proje / yıl. Fazla IP ayrıca fiyatlanır. (kaynak: fiyat listesi 2026)

**Olay müdahale** — "Yıllık saat paketi (retainer)." (web sitesinden; onaylı metin olarak teyit edilmeli). Yıllık 40 saat; broşüre göre "SOC müşterileri" için. (kaynak: broşür; fiyat listesi 2026) [[SORU: Olay müdahale yalnız SOC müşterilerine mi satılıyor, 40 saati aşan kullanım nasıl fiyatlanıyor?]]

**Güvenlik farkındalık eğitimi** — "Tüm çalışanlar için çevrim içi eğitim ve oltalama simülasyonu." (web sitesinden; onaylı metin olarak teyit edilmeli). Birim: kullanıcı / yıl, en az 100 kullanıcı. (kaynak: broşür; fiyat listesi 2026)

Paket seçim kuralları:
- 500 EPS'e kadar SOC Standart, 2.000 EPS'e kadar SOC Gelişmiş. (kaynak: broşür; fiyat listesi 2026)
- 2.000 EPS üstü için özel teklif hazırlanır. (kaynak: broşür, Mart 2025; fiyat listesinde karşılığı yok)
- Teklif öncesi EPS'i kimin, nasıl ölçtüğü: [[SORU S15]]

Hızlı teklifte zorunlu bilgiler: (hipotez: fiyat birimlerinden çıkarım) SOC için EPS ve paket, taahhüt süresi (12/24/36 ay); sızma testi için dış IP ve iç segment sayısı; farkındalık eğitimi için kullanıcı sayısı; fırsatın kaynağı (doğrudan, bayi, co-sell), çünkü bayi fiyatlaması belirsiz [[SORU S8]].

## Fiyat listesi
_Son güncelleme (son doğrulama): 2026-09-26 · Kaynak: nirengi-fiyat-listesi-2026.csv · Yürürlük: 2026-01-01_
| Kalem | Birim | Liste fiyatı (USD) | Not |
| --- | --- | --- | --- |
| SOC İzleme – Standart | aylık | 4800 | 500 EPS'e kadar |
| SOC İzleme – Gelişmiş | aylık | 8900 | 2.000 EPS'e kadar |
| Kurulum – Standart | tek seferlik | 12000 |  |
| Kurulum – Gelişmiş | tek seferlik | 18000 |  |
| Sızma testi (50 dış IP + 1 iç segment) | proje / yıl | 14500 | Fazla IP ayrıca fiyatlanır |
| Olay müdahale retainer (40 saat) | yıllık | 9600 |  |
| Farkındalık eğitimi | kullanıcı / yıl | 35 | En az 100 kullanıcı |

Para birimi: USD. "Faturalar TCMB döviz satış kuru üzerinden TL düzenlenir." (kaynak: fiyat listesi 2026)
KDV dahil mi, hariç mi: "Tüm fiyatlar USD ve KDV hariçtir." (kaynak: fiyat listesi 2026); oran [[SORU S9]]
Taahhüde göre fiyat kuralı: SOC'ta 24 ay taahhüde %8, 36 aya %12, yalnızca aylık SOC bedeline; Satış Direktörü onayıyla. (kaynak: Satış Direktörü e-postası; fiyat listesinde yok)
Hizmet günlük bedelleri: fiyat listesinde adam/gün ya da saat ücreti yok. 50'yi aşan dış IP ve 40 saati aşan olay müdahale için fiyat yok. [[SORU S15]]
Minimumlar: SOC en az 12 ay (kaynak: Satış Direktörü e-postası); farkındalık eğitimi en az 100 kullanıcı (kaynak: fiyat listesi 2026).
Güncellik: listenin hâlâ geçerli olduğu ve 2027 listesinin zamanı sahibiyle teyit edilmedi. [[SORU S10: 2026 listesi hâlâ geçerli mi, 2027 listesi ne zaman yürürlüğe giriyor, yılı aşan tekliflerde hangisi geçerli?]]

Hesaplama (fiyat listesinde yazmaz; CRM karşılaştırması için): 12 aylık SOC bedeli Standart 57.600 USD, Gelişmiş 106.800 USD; kurulumla ilk yıl Standart 69.600 USD, Gelişmiş 124.800 USD.

## İndirim ve onay
_Son güncelleme: 2026-09-26 · Kaynak: Satış Direktörü e-postası (2026-09-15); CRM export Q1-Q3 2026 ile liste karşılaştırması_
- Satış temsilcisi: %5'e kadar kendisi verir. (kaynak: Satış Direktörü e-postası)
- %5 ile %15 arası: Satış Direktörü onayı. (kaynak: Satış Direktörü e-postası)
- %15 üstü: Genel Müdür onayı. (kaynak: Satış Direktörü e-postası)
- Standart taahhüt indirimleri: SOC'ta 24 ay %8, 36 ay %12; yalnızca aylık SOC bedeline uygulanır, kuruluma değil; bunlar da Satış Direktörü onayından geçer. (kaynak: Satış Direktörü e-postası)
- Taahhüt indirimiyle ek indirim birleşirse onay seviyesi: [[SORU S3: Taahhüt indirimi üstüne ek indirim verilince onay toplam orana göre mi belirlenir?]]
- 30 günden uzun vade: CFO onayı. (kaynak: Satış Direktörü e-postası)
- Yurt dışı müşteride vergi uygulaması: mali müşavir onaylamadan yazılmaz. (kaynak: Satış Direktörü e-postası)
- Bayi marjları bayi sözleşmelerinde; oranları finans biliyor. (kaynak: Satış Direktörü e-postası) [[SORU S8: Bayi satışında müşteriye liste fiyatı mı uygulanıyor, marj nasıl hesaplanıyor?]]

CRM'de görünen pratik (hesaplama: Q1-Q3 2026 CRM tutarları 2026 liste fiyatlarıyla karşılaştırıldı; iç bilgi, müşteriye söylenmez):
- Kazanılan 8 fırsatın 6'sı bir liste kombinasyonuna birebir denk: 3 SOC fırsatı 12 aylık liste SOC bedeli (kurulum yok), 1 SOC fırsatı 12 aylık liste SOC bedeli + liste kurulum, 1 sızma testi ve 1 olay müdahale liste fiyatında. (kaynak: CRM export; fiyat listesi 2026)
- 2 kazanılan SOC fırsatı hiçbir liste kombinasyonuna denk gelmiyor: bayi kaynaklı biri "12 ay + kurulum" toplamının %3,4 üstünde, co-sell kaynaklı biri %4,8 altında. [[SORU S4: CRM'deki yıllık tutar neyi gösteriyor, kurulumdan vazgeçiliyor mu ve kim onaylıyor?]]
- Kazanılan hiçbir fırsatta aylık SOC bedelinde görünür bir indirim ya da 24/36 ay taahhüt indirimi yok. (kaynak: CRM export)
- Kaybedilen 6 fırsatın 6'sı da liste fiyatıyla kayıtlı; Kalkan MSSP'ye fiyattan kaybedilen 4 fırsat dahil. [[SORU S5: Kalkan'a kaybedilen fırsatlarda indirim ya da taahhüt seçeneği sunuldu mu?]]
- Kurulum bedeli kazanılan 6 SOC fırsatının 1'inde açıkça tutara dahil, 3'ünde hiç yok. (hipotez: kurulumdan vazgeçiliyor ya da tutar alanı yalnızca yıllık SOC bedelini tutuyor) [[SORU S4]]

## Ticari şartlar ve madde kütüphanesi
_Son güncelleme: 2026-09-26 · Kaynak: Satış Direktörü e-postası (2026-09-15), fiyat listesi 2026_
Teklifin "Ödeme Koşulları" bölümü yalnızca bu maddelerden kurulur. Maddeler e-postadan kural olarak alındı; tekliflerde kullanılacak resmi ifadeleri yok. [[SORU: Bu kurallar için hukukun onayladığı madde metinleri var mı?]]
- Ödeme vadesi: 30 gün; daha uzun vade CFO onayıyla. (kaynak: Satış Direktörü e-postası)
- Faturalama: SOC ay başında faturalanır; kurulumun yarısı siparişte, yarısı devreye almada. (kaynak: Satış Direktörü e-postası)
- Sızma testi, olay müdahale ve farkındalık eğitiminin faturalama zamanı: [[SORU S9: Hangi tarihin kuru, KDV oranı ve SOC dışı hizmetlerin faturalama zamanı?]]
- KDV: fiyatlar KDV hariçtir (kaynak: fiyat listesi 2026); oran [[SORU S9]]
- Kur maddesi: fiyatlar USD; faturalar TCMB döviz satış kuru üzerinden TL düzenlenir (kaynak: fiyat listesi 2026); hangi tarihin kuru esas alındığı [[SORU S9]]
- Teklif geçerlilik süresi: 30 gün. (kaynak: Satış Direktörü e-postası)
- Minimum sözleşme süresi: SOC'ta 12 ay. (kaynak: Satış Direktörü e-postası)
- Koşullu maddeler: SOC'ta 24 ay taahhüde %8, 36 aya %12, yalnızca aylık SOC bedeline (kaynak: Satış Direktörü e-postası); sızma testinde 50'yi aşan dış IP ayrıca fiyatlanır (kaynak: fiyat listesi 2026).
- Yurt dışı müşterilerde vergi uygulaması: mali müşavir onaylamadan yazılmaz. (kaynak: Satış Direktörü e-postası)

## Firma bilgileri
_Son güncelleme: 2026-09-26 · Kaynak: web sitesi altbilgisi ve /is-ortaklari (2026-09-20)_
- Ticari unvan: Nirengi Siber Güvenlik Hizmetleri A.Ş. (kaynak: web altbilgisi, 2026-09-20)
- Adres: Örnek Mah. Deneme Cad. No: 1, Ataşehir / İstanbul (kaynak: web altbilgisi, 2026-09-20)
- Vergi dairesi ve numarası: [[SORU S12: Vergi dairesi ve numarası, imza yetkilisi, ISO/IEC 27001 kapsamı ve geçerliliği?]]
- İmza yetkilisi (rol ve ad): [[SORU S12]]
- Satış iletişim adresi: satis@nirengi.example (kaynak: web altbilgisi, 2026-09-20)
- Çözüm ortaklığı başvuruları: partner@nirengi.example (kaynak: web /is-ortaklari, 2026-09-20)

## Firma tanıtımı
_Son güncelleme: 2026-09-26 · Kaynak: web sitesi /hakkimizda ve /is-ortaklari (2026-09-20), broşür (Mart 2025)_
Burada olmayan bir iddia dışarı giden hiçbir belgeye girmez.
- Tanıtım metni (web sitesinden, kelimesi kelimesine; onaylı metin olarak teyit edilmeli [[SORU S13]]): "Nirengi Siber Güvenlik, 2016'dan bu yana finans, enerji ve kamu sektöründeki kurumsal müşterilere yönetilen güvenlik hizmetleri sunar. İstanbul'daki güvenlik operasyon merkezimizde 7/24 çalışan 40 kişilik analist ekibimizle izleme, tehdit avcılığı, sızma testi ve olay müdahale hizmetleri veriyoruz."
- İş ortaklıkları: Splunk — Yetkili MSSP iş ortağı; Microsoft — Microsoft Sentinel için Solutions Partner (Security); Ankara, İzmir ve Bursa'da 6 bölgesel çözüm ortağı. (kaynak: web /is-ortaklari, 2026-09-20) Program seviyeleri ve geçerlilik tarihleri: [[SORU: Splunk ve Microsoft ortaklıklarının seviye ve geçerlilik tarihleri?]]
- Sertifikalar: ISO/IEC 27001 — web "ISO/IEC 27001 sertifikalıyız", broşür "ISO/IEC 27001 sertifikalı SOC" diyor; kapsam (şirket mi, SOC mu) ve geçerlilik tarihi yok. [[SORU S12]]
- Dayanağı teyit edilene kadar dışarı giden belgelerde kullanılmayacak ifadeler: "Türkiye'nin en hızlı SOC'u" (web ana sayfa), "%98 müşteri memnuniyeti" ve "60'tan fazla kurumsal müşteri" (broşür, Mart 2025). [[SORU S14: Bu ifadelerin güncel dayanağı var mı; Anadolu Enerji izni neyi kapsıyor?]]

## ICP ve personalar
_Son güncelleme: 2026-09-26 · Kaynak: web sitesi (2026-09-20), broşür (Mart 2025), CRM export Q1-Q3 2026_
- Şirketin söylediği hedef: "Finans, enerji ve kamu kurumları için 7/24 yönetilen güvenlik hizmetleri." (kaynak: web ana sayfa, 2026-09-20)
- Paket hedefleri: SOC Standart orta ölçekli kurumlar, SOC Gelişmiş bankalar ve enerji şirketleri. (kaynak: broşür, Mart 2025)
- Yeni müşteri önceliği finans: Kıdemli Kurumsal Satış Yöneticisi ilanı "finans sektörüne yeni müşteri kazanımı" için. (kaynak: web /kariyer, 2026-09-20)
- Q1-Q3 2026'daki 14 fırsat: finans 6 (4 kazanıldı, 2 kaybedildi), enerji 4 (4 kazanıldı), kamu 2 (2 kaybedildi), lojistik 1 (kaybedildi), sağlık 1 (kaybedildi). (kaynak: CRM export)
- Ürüne göre: SOC Gelişmiş 5 fırsatta 4 kazanç, SOC Standart 5 fırsatta 2 kazanç, sızma testi 2'de 1, olay müdahale 1'de 1, farkındalık eğitimi 1'de 0. (kaynak: CRM export)
- Kazanılan fırsatlarda müşteri büyüklüğü 350 ile 3.200 çalışan arası; kazanılan SOC fırsatlarında 600 ile 3.200 arası. (kaynak: CRM export)
- (hipotez: bu dönemde en iyi dönüşen segmentler enerji ve finans, en iyi dönüşen paket SOC Gelişmiş. Kamu 2 fırsatla eşiğin altında; sinyal, örüntü değil)
- Satın alma komitesi (personalar, pain, başarı ölçütü): [[SORU S7: Kazanılan SOC fırsatlarında kararı hangi roller verdi, kamu hâlâ öncelikli mi, hangi durumda fırsat açılmıyor?]]
- Diskalifiye kriterleri: [[SORU S7]] Bilinen sınırlar: 2.000 EPS üstü özel teklif (kaynak: broşür); farkındalık eğitiminde en az 100 kullanıcı (kaynak: fiyat listesi 2026).

## Messaging
_Son güncelleme: 2026-09-26 · Kaynak: web sitesi (2026-09-20), broşür (Mart 2025), Satış Direktörü e-postası, CRM export Q1-Q3 2026_
Yazılı bir messaging belgesi materyallerde yok. [[SORU: Persona bazlı bir messaging belgesi ya da rakip kartı var mı?]] Aşağıdaki tablo mevcut malzemeden derlendi; persona ve pain sütunları görüşmelerle doldurulacak.
| Persona | Pain | Değer önerisi | Kanıt (dış: müşteriye söylenebilir / iç: yalnızca bizim için) |
| --- | --- | --- | --- |
| Banka ve finans kurumları (persona [[SORU S7]]) | [[SORU S7]] | 7/24 izleme ve SIEM yönetimi, tehdit avcılığı (SOC Gelişmiş) (broşürden; onaylı metin olarak teyit edilmeli) | Dış: bir katılım bankasında ortalama tespit süresi 45 dk'dan 12 dk'ya (isimsiz). İç: Q1-Q3 2026 finansta 6 fırsattan 4 kazanç |
| Enerji şirketleri (persona [[SORU S7]]) | [[SORU S7]] | 7/24 izleme ve SIEM yönetimi, tehdit avcılığı (SOC Gelişmiş) (broşürden; onaylı metin olarak teyit edilmeli) | Dış: Anadolu Enerji isimle referans (ölçülen sonuç yok [[SORU S14]]). İç: Q1-Q3 2026 enerjide 4 fırsattan 4 kazanç |
| Fiyata duyarlı alıcı, Kalkan MSSP ile rekabet | Fiyat (iç: 6 kaybın 4'ünde kayıp nedeni) | [[SORU S5]] Satış Direktörü'ne göre farkımız tehdit avcılığı ve bankacılık tecrübesi (tek kaynak, CRM ile doğrulanmadı) | İç: Q1-Q3 2026 CRM kayıp nedenleri |
- Web ana sayfa başlığı: "Türkiye'nin en hızlı SOC'u. Tehditleri siz fark etmeden durduruyoruz." (kaynak: web, 2026-09-20). Dayanağı teyit edilene kadar giden belgelerde kullanılmaz. [[SORU S14]]
- Broşür iddiası "Ortalama tespit süresini dakikalara indiren tehdit avcılığı ekibi": tek dayanağı isimsiz katılım bankası sonucu. (kaynak: broşür, Mart 2025)

## Rakipler
_Son güncelleme: 2026-09-26 · Kaynak: CRM export Q1-Q3 2026, Satış Direktörü e-postası (2026-09-15)_
- Kalkan MSSP: Q1-Q3 2026'da kaybedilen 6 fırsatın 4'ünde rakip; dördünde de kayıp nedeninde fiyat var (biri "Tehdit avcılığı gerekmedi / fiyat"). Kaybedilen tutar toplamı 236.500 USD (hesaplama). (kaynak: CRM export) — 4 bağımsız fırsat, örüntü eşiğini aşıyor.
- Kalkan kayıplarının dağılımı: ürün — SOC Standart 2, SOC Gelişmiş 1, sızma testi 1; sektör — finans 2, kamu 1, sağlık 1; kaynak — doğrudan 3, bayi 1. Doğrudan satışta kaybedilen 3 fırsatın 3'ü de Kalkan'a fiyattan. (kaynak: CRM export)
- Satış Direktörü: "Kalkan MSSP bizi son dönemde fiyatta kırıyor. Ama tehdit avcılığında ve bankacılık tecrübesinde gerideler." (kaynak: e-posta, 2026-09-15) Güçlü yanlarımız tek kaynağa dayanıyor; CRM'de Kalkan'a kaybedilen 4 fırsatın 2'si finans sektöründe.
- CRM'de rakip alanı yalnızca kaybedilen fırsatlarda dolu; kazanılan fırsatlarda Kalkan'la karşılaşılıp karşılaşılmadığı bilinmiyor. (kaynak: CRM export) [[SORU S5]]
- Sinyal (tek fırsat): "Tehdit avcılığı gerekmedi / fiyat" kaydı, farklılaştırıcımızın her alıcıda değer görmediğini gösterebilir; kayıt SOC Standart teklifine ait, broşüre göre Standart tehdit avcılığı içermiyor. [[SORU: Bu kayıttaki "tehdit avcılığı gerekmedi" ne anlama geliyor?]]
- Diğer rakipler: CRM'de kayıt yok. [[SORU: Kalkan dışında hangi MSSP'lerle karşılaşıyoruz?]]

## Partner ekosistemi
_Son güncelleme: 2026-09-26 · Kaynak: web sitesi /is-ortaklari ve /kariyer (2026-09-20), Satış Direktörü e-postası (2026-09-15), CRM export Q1-Q3 2026_
- Splunk (üretici): Yetkili MSSP iş ortağı. (kaynak: web /is-ortaklari) Splunk fırsatları Splunk'ın portalında deal registration ile kaydedilir; kaydedilmezse koruma olmaz. (kaynak: Satış Direktörü e-postası)
- Microsoft (hyperscaler/üretici): Microsoft Sentinel için Solutions Partner (Security). (kaynak: web /is-ortaklari) Co-sell fırsatlarının nerede, kim tarafından kaydedildiği: [[SORU: Microsoft co-sell fırsatları nasıl kaydediliyor, kayıt olmadan koruma kaybı var mı?]]
- Bölgesel bayiler (reseller): Ankara, İzmir ve Bursa'da 6 çözüm ortağı. (kaynak: web /is-ortaklari) Marj oranları bayi sözleşmelerinde, finans biliyor. (kaynak: Satış Direktörü e-postası) [[SORU S8]]
- Partner kaynaklı pay (CRM Q1-Q3 2026): 14 fırsatın 8'i, kazanılan 8 fırsatın 6'sı, kazanılan tutarın ~%96'sı (hesaplama). Co-sell 4 fırsatın 4'ü, bayi 4 fırsatın 2'si kazanıldı. (kaynak: CRM export)
- Açık rol: Kanal Yöneticisi (Ankara) — bayi ağını büyütmek, Splunk/Microsoft co-sell fırsatlarını yönetmek. (kaynak: web /kariyer) Partner programının bugünkü sahibi ve GTM Müdürü'yle iş bölümü: [[SORU S6: GTM Müdürü kime raporluyor ve kapsamı ne?]]

## Kanıt noktaları
_Son güncelleme: 2026-09-26 · Kaynak: broşür (Mart 2025), Satış Direktörü e-postası (2026-09-15), web sitesi (2026-09-20)_
| Kanıt | Tür | Ölçülen sonuç | Kullanım izni | Kaynak |
| --- | --- | --- | --- | --- |
| Bir katılım bankasında 18 aydır sürdürülen SOC hizmeti | Anonim referans | Ortalama tespit süresi 45 dk'dan 12 dk'ya (Mart 2025 itibarıyla; güncelliği teyit edilmedi) | İsim vermeden kullanılabilir | broşür, Mart 2025; Satış Direktörü e-postası, 2026-09-15 |
| Anadolu Enerji | İsimle referans | Yok [[SORU S14]] | İsimle kullanılabilir, yazılı izni var; kapsamı bilinmiyor [[SORU S14]] | Satış Direktörü e-postası, 2026-09-15 (iç: CRM'de 2026 SOC Gelişmiş kazancı) |
| 2016'dan bu yana kurumsal müşterilere hizmet | Şirket bilgisi | - | Web'de yayında | web /hakkimizda; broşür |
| İstanbul'da 7/24 çalışan 40 kişilik analist ekibi | Şirketin iddiası; doğrulanmadı | - | Web'de yayında | web /hakkimizda, 2026-09-20 |
| ISO/IEC 27001 | Sertifika; kapsam ve geçerlilik bilinmiyor | - | [[SORU S12]] | web /hakkimizda; broşür |
| 60'tan fazla kurumsal müşteri | Şirketin iddiası; doğrulanmadı, Mart 2025 | - | Teyit edilene kadar kullanılmaz [[SORU S14]] | broşür, Mart 2025 |
| %98 müşteri memnuniyeti | Şirketin iddiası; ölçüm yöntemi bilinmiyor | - | Teyit edilene kadar kullanılmaz [[SORU S14]] | broşür, Mart 2025 |

## Araçlar
_Son güncelleme: 2026-09-26 · Kaynak: CRM export Q1-Q3 2026, Satış Direktörü e-postası (2026-09-15)_
| Katman | Araç | Ne için kullanılıyor | Sahibi | Not |
| --- | --- | --- | --- | --- |
| Kayıt sistemi (CRM) | Adı bilinmiyor [[SORU: CRM hangi sistem, sahibi kim?]] | Fırsat kaydı: ürün, sektör, çalışan sayısı, kaynak, tutar, durum, kayıp nedeni, rakip, iletişim kişisi (kaynak: CRM export) | Bilinmiyor | Rakip alanı yalnızca kayıplarda dolu; tutar alanının tanımı belirsiz [[SORU S4]] |
| Partner portalı | Splunk portalı | Splunk fırsatlarında deal registration (kaynak: Satış Direktörü e-postası) | Bilinmiyor | Microsoft tarafı [[SORU: Microsoft co-sell kaydı nerede?]] |
| AI ve ajan | Claude | GTM Müdürü bu context'i kurmak için kullanıyor (2026-09-26) | GTM Müdürü | Şirket izni [[SORU S11: İç belgeler Claude gibi bir AI asistanla kullanılabilir mi?]] |
- Veri, sinyal, orkestrasyon ve yürütme katmanları (veri sağlayıcı, e-posta sekansı, görüşme kaydı, pazarlama otomasyonu) için materyallerde bilgi yok. [[SORU: Satış ve pazarlamada CRM dışında hangi araçlar kullanılıyor?]]

## Veri politikası
_Son güncelleme: 2026-09-26 · Kaynak: Satış Direktörü e-postası (2026-09-15), web altbilgisi (2026-09-20), bu dosyanın hazırlanışı_
- Claude'a hangi verinin verilebileceği: [[SORU S11]] Bu ilk taslak, kullanıcının eklediği 5 materyalle, şirket izni henüz sorulmadan hazırlandı.
- Bu dosyada uygulanan kural: kişi adları yerine roller; müşteri iletişim kişilerinin adı, e-postası ve telefonu ile çalışanların kişisel telefonları alınmadı; yalnızca kurumsal rol adresleri (satis@, partner@) var. (kaynak: bu dosyanın hazırlanışı, 2026-09-26)
- CRM export'u müşteri iletişim kişilerinin ad, e-posta ve telefonlarını içeriyor; bu dosyaya yalnızca sayılar ve toplamlar alındı. (kaynak: CRM export)
- Müşteri adları: isimle yalnızca Anadolu Enerji kullanılır (yazılı izni var); katılım bankası referansı isimsiz kullanılır. (kaynak: Satış Direktörü e-postası) CRM'deki diğer müşteriler adıyla anılmaz, sektör ve büyüklükle tarif edilir; CRM kaydı kullanım izni değildir.
- KVKK: web sitesinde KVKK Aydınlatma Metni yayında (kaynak: web altbilgisi, 2026-09-20). Şirketin iç KVKK ve AI kullanım kuralı: [[SORU S11]]

## Eşikler
_Son güncelleme: 2026-09-26 · Kaynak: değiştirilebilir varsayılanlar_
- Eskime uyarısı: fiyat listesi 90 gün, diğer bölümler 180 gün
- Rakip veya messaging değişikliği için en az kanıt: 3 bağımsız fırsat ya da görüşme

## Teklif şablonu ve teslim
_Son güncelleme: 2026-09-26 · Kaynak: materyallerde yok_
- Şablon bulunana kadar standart teklif yapısı kullanılır (varsayılan).
- Şablon, marka rengi, yazı tipi, logo, dosya adı kalıbı ve e-posta taslağı ayarları: [[SORU: Kurumsal teklif şablonu (Word) ve logo dosyaları nerede, teklif e-postalarında kim CC'de olmalı?]]

## Değişiklik günlüğü
| Tarih | Bölüm | Değişiklik | Kaynak |
| --- | --- | --- | --- |
| 2026-09-26 | Tüm bölümler | İlk taslak kuruldu | Kaynaklar tablosundaki 5 materyal |

# Sinyal radarı: Trakya üretim ve lojistik listesi

Poyraz Veri · BDR: Deniz · Tarama tarihi: 2026-12-22 (Salı) · Teklif: Poyraz Yedek (yönetilen yedekleme ve felaket kurtarma)

**Kısa cevap:** Çorlu Kablo ile başla. Şirketin kendi haber sayfasına göre Çerkezköy'deki ikinci tesisi 2026-12-08'de üretime başladı (14 gün önce). İki tesis arasında yedek konusu, context'teki persona derdiyle birebir örtüşüyor. Yarın hook-research'e üç hesap gidiyor: Çorlu Kablo, Babaeski Plastik, Ergene Tekstil (sonuncusunda önce teyit gerekiyor).

---

## 1. Kapsam

| Kalem | Sayı | Hesaplar |
| --- | --- | --- |
| Listedeki satır | 14 | |
| Birleştirilen tekrar | 1 | 12. satır "Çorlu Kablo A.Ş.", 1. satır "Çorlu Kablo" ile birleştirildi (aynı alan adı corlukablo.example, aynı şehir ve çalışan sayısı) |
| Şirket değil, ayrıldı | 1 | Trakya Lojistik Kümesi (varsayım: sektör kümelenmesi ya da birlik; çalışan sayısı yok). Açık sorulara bakın |
| Taramadan önce elenen | 5 | Tekirdağ Lojistik, Silivri Ambalaj, Çerkezköy Metal, Saray Seramik, Edirne Mobilya |
| Taranan | 7 | Çorlu Kablo, Babaeski Plastik, Ergene Tekstil, Kırklareli Cam, Hayrabolu Un, Lüleburgaz Gıda, Muratlı Otomotiv |
| Hesap tutarı | 14 = 1 + 1 + 5 + 7 | |

| Taranan 7 hesabın dağılımı | Sayı |
| --- | --- |
| A | 2 |
| B | 1 |
| C (izleme) | 2 |
| Beklemede | 2 |
| Taramadan sonra elenen | 0 |
| Bulunamayan | 0 |
| Toplam | 7 |

- **Liste baştan sona tarandı.** Parçaya bölmeye gerek olmadı, çalışma yarıda kalmadı.
- **Kaynaklar:** yalnızca listedeki kamu kaynakları paketi, HubSpot çıktısı (2026-12-21) ve Poyraz company context (2026-11-20). Web araması, bağlı veri sağlayıcısı ya da posta kutusu kullanılmadı. Paket her hesap için en çok iki kayıt veriyor, bu da hesap başına iki aramalık bütçeye denk. Pakette ne varsa hepsi okundu.
- **CRM kontrolü:** Sahiplik, ret ve son temas kontrolleri 2026-12-21 tarihli HubSpot çıktısına göre yapıldı. 21-22 Aralık'taki değişiklikler bu çıktıda görünmez. Sekans aracı olmadığı için aktif sekans kontrolü "son temas" alanından yapıldı.
- **Kişisel veri:** Radar şirket düzeyinde çalışır, bu dosyada kişi adı, profil bağlantısı ya da iletişim bilgisi yok. Paketteki kişi paylaşımları puanlamada kullanılmadı, yalnızca hook-research'e "pakette var" diye not düşüldü.

## 2. Kullanılan sinyal haritası

Teklif yönetilen bir yedekleme ve felaket kurtarma hizmeti olduğu için `signal-types.md`'deki "Güvenlik ve yönetilen hizmetler" sütunu esas alındı. Context'teki persona notu ("yeni tesis ya da yeni bilgi işlem yöneticisi geldiğinde konu açılıyor") yeni tesisi orta yerine güçlü saydırdı. Bir sonraki çalışmadan önce bu haritayı düzeltebilirsin.

| Sinyal | Güç | Neden | Nereye bakılır |
| --- | --- | --- | --- |
| Yeni tesis, depo ya da üretim alanı açılışı | Güçlü | Persona: yedek üretimle aynı binada duruyor, yeni tesis konuyu açıyor (context) | Şirket haber sayfası, haber |
| Satın alma rolünde yeni lider (BT Müdürü, BT Altyapı Yöneticisi) | Güçlü | Persona: yeni bilgi işlem yöneticisi geldiğinde konu açılıyor (context) | Şirketin duyurusu ya da şirket sayfası |
| Teklife bağlı ilan (metinde yedekleme, felaket kurtarma, geri dönüş testi ya da iş sürekliliği geçiyor) | Güçlü | İhtiyacı adıyla söylüyor | Şirket kariyer sayfası, ilan siteleri (ilanın yayında görüldüğü tarih) |
| İlanda ya da duyuruda adı geçen destek sonu veya göç (yedekleme yazılımı, depolama, sunucu) | Güçlü | Değişim zaten planlanmış demek | İlan metni, şirket duyurusu |
| Kapasite yatırımı ya da hızlı çalışan artışı | Orta | BT yükünü büyütür ama yedeklemeyi tek başına gündeme getirmez | Haber, şirket sayfası |
| Bilgi güvenliği belgesi, denetim ya da yedeklemeye dokunan son tarihli düzenleme | Orta | Bu belgelerin kapsamında yedekleme de var, ama son tarih yoksa zamanlama zayıf | Şirket haber sayfası |

**Bekletme sinyalleri:** rakiple yeni sözleşme (Bulutkale, Yedekpro) · hâlâ süren olay (fidye yazılımı, kesinti, veri sızıntısı) · işten çıkarma ya da maliyet kısma · başka şirkete satılma (eleme ya da yönlendirme) · kapanma veya iflas (eleme).

**Kullanılmayanlar:** Fon turu bu ölçekteki üretim firmalarında nadir görülüyor. İhale de kullanılmadı, çünkü kamu kurumları ICP dışı.

**Eşikler (context):** şirket olayı için tazelik penceresi 90 gün · hook-research'e bir çalışmada en çok 8 hesap · son temas penceresi 60 gün.

## 3. Sıralı tablo

Yaşlar 2026-12-22'ye göre hesaplandı.

| Kademe | Hesap | Sinyal | Tarih | Yaş | Kaynak | Uyum notu |
| --- | --- | --- | --- | --- | --- | --- |
| A | Çorlu Kablo | Çerkezköy'deki ikinci tesis üretime başladı, 180 yeni çalışan (yeni tesis, güçlü) | 2026-12-08 | 14 gün | Şirketin kendi haber sayfası: corlukablo.example/haberler/cerkezkoy-tesisi | Yüksek: 640 çalışan, Tekirdağ, üretim. İki tesis olunca yedeğin nerede durduğu sorusu doğrudan açılıyor |
| A | Babaeski Plastik | Yeni BT Müdürü göreve başladı (satın alma rolünde yeni lider, güçlü) | 2026-12-01 | 21 gün | Şirket sayfası duyurusu: linkedin.example/company/babaeski-plastik/post-1201 · HubSpot kaydı da değişikliği gösteriyor (iç veri) | Yüksek: 340 çalışan, Kırklareli, üretim. Context'teki "yeni bilgi işlem yöneticisi" tetikleyicisi |
| B | Ergene Tekstil | BT Altyapı Uzmanı ilanı: yedekleme ve felaket kurtarma süreçlerinin yönetimi, yılda en az iki geri dönüş testi (teklife bağlı ilan, güçlü) | 2026-11-20 (ilan tarihi; bugün yayında olduğu görülmedi) | 32 gün | İş ilanı sitesi: kariyer.example/ilan/ergene-bt-altyapi | Yüksek: 900 çalışan, Tekirdağ, üretim. Tek kaynak ve ilan sitesinde, bu yüzden B. Yayında olduğu teyit edilirse A'ya çıkar |
| C | Kırklareli Cam | Pencere içinde olay yok. Arka plan: yeni fırın yatırımını tamamladı (puanlanmadı) | 2026-07-10 | 165 gün (90 günlük pencerenin dışında) | Haber: haber.example/kirklareli-cam-yatirim | Yüksek: 700 çalışan, Kırklareli, üretim |
| C | Hayrabolu Un | Paket içinde bu hesaba ait olay bulunamadı. Bu "hiçbir şey olmuyor" demek değil | - | - | Şirket sitesinde haber yok. Paketteki 2026-12-05 tarihli haber Konya'daki aynı adlı başka bir şirkete ait, kullanılmadı | Yüksek: 230 çalışan, Tekirdağ, gıda üretimi (ICP alt sınırına yakın) |
| Beklemede | Lüleburgaz Gıda | Fidye yazılımı saldırısı, üretim iki gündür durmuş, inceleme sürüyor (hâlâ süren olay) | 2026-12-15 | 7 gün | Haber: haber.example/luleburgaz-gida-fidye | Yüksek: 450 çalışan. Olay sürerken temas açılmaz |
| Beklemede | Muratlı Otomotiv | Bulutkale ile 3 yıllık yedekleme hizmeti sözleşmesi imzalandı (rakiple yeni sözleşme) | 2026-12-10 | 12 gün | Haber: haber.example/muratli-bulutkale | Yüksek: 520 çalışan. Yedekleme kararı üç yıllığına verilmiş |

## 4. Hook-research'e devir listesi (yarın, 2026-12-23)

Üç hesap var: önce A'lar, sonra B. Context'te üst sınır 8 olsa da liste C ile doldurulmadı. Listede tarihli bir son tarih (ihale vb.) yok, o yüzden öne alınması gereken bir karar da yok.

**1. Çorlu Kablo (A)**
- Başlangıç sinyali: 2026-12-08 tarihli şirket haberi. Çerkezköy'deki ikinci tesis üretime başladı ve 180 yeni çalışan alındı.
- Neden şimdi: Context'teki persona derdi yeni bir tesisle açılıyor. Ekibin yanıt alan ilk temas örneği de aynı kalıpta, yeni depo üzerinden yazılmış.
- Hook-research için not: Pakette BT tarafından 2026-12-12 tarihli bir kişi paylaşımı var (paketteki 2. kaynak). Radar bunu puanlamadı, kişi kancası olarak orada değerlendirilsin.
- HubSpot'ta bu hesap için BT rolünde bir kişi kaydı var. Çıktıda sahip ve son temas görünmüyor. Yazmadan önce sahip alanına HubSpot'ta bir kez bak.

**2. Babaeski Plastik (A)**
- Başlangıç sinyali: 2026-12-01 tarihli şirket sayfası duyurusu. Yeni BT Müdürü göreve başladı.
- Neden şimdi: Context'e göre yeni bilgi işlem yöneticisi geldiğinde konu açılıyor. HubSpot kaydı da değişikliği doğruluyor. Bu iç veridir, alıcıya söylenecek bir şey değil.
- Hook-research için not: Pakette 2026-12-03 tarihli bir kişi paylaşımı var (paketteki 2. kaynak). Paylaşımda iş önceliklerinin yanında özel hayatla ilgili bilgiler de geçiyor. O kısım hiçbir mesajda, kancada ya da notta kullanılmamalı.

**3. Ergene Tekstil (B, önce teyit)**
- Başlangıç sinyali: 2026-11-20 tarihli ilan. BT Altyapı Uzmanı aranıyor; görev tanımında yedekleme, felaket kurtarma ve yılda en az iki geri dönüş testi var. Bu ihtiyaç onaylı değer önerisindeki "geri dönüşü yılda iki kez birlikte test ediyoruz" ile aynı alana düşüyor.
- Önce teyit:
  - İlanın bugün hâlâ yayında olduğunu şirketin kariyer sayfasında ya da ilan sitesinde gör ve görüldüğü tarihi yaz. Yayındaysa hesap A'ya çıkar. Kalkmışsa sinyal "ilan tarihi 2026-11-20, yayında görülmedi" olarak kalır.
  - BT tarafında şu an kimin karar verdiğini teyit et. HubSpot'ta BT Altyapı Yöneticisi rolünde bir kişi kaydı var.
- Kullanılmayacak: 2026-12-05 tarihli anonim forum yorumu (forum.example/trakya-bt/ergene) BT liderliğinde değişiklik olduğunu iddia ediyor. Doğrulanmadığı için sinyal sayılmadı ve alıcıya söylenecek bir şey değil.
- Açı için not: İlan, şirketin bu işi içeride kurmak istediği anlamına da gelebilir. Hook-research bunu pain hipotezini kurarken tartsın.

Toplantı alınırsa üç hesap da Trakya'da olduğu için Marmara Bölge AE'sine gider. Devir notu toplantıdan en az 1 iş günü önce yazılır (context).

## 5. Beklemede, elenen ve izleme listesi

### Beklemede

| Hesap | Neden | Ne zaman yeniden bakılır |
| --- | --- | --- |
| Lüleburgaz Gıda | 2026-12-15'te fidye yazılımı saldırısı oldu, haberde inceleme sürüyor deniyor. Olay sürerken kimse yazmaz, aramaz, "yardımcı olabiliriz" de demez | 2027-01-12'de yalnızca kontrol et. Şirket üretimin normale döndüğünü ve incelemenin kapandığını kamuya açıkça duyurmadan temas yok. Kapandıktan sonra da saldırıyı açılış cümlesi yapıp yapmamaya hook-research karar versin |
| Muratlı Otomotiv | 2026-12-10 tarihli habere göre Bulutkale ile 3 yıllık yedekleme sözleşmesi imzalanmış. Rakip hakkındaki notlarımız hipotez (kanıt sayısı 0), bu yüzden geçiş argümanı olarak kullanılamaz | Haberde başlangıç ve bitiş tarihi yok. Kaba tahminle yenileme dönemi 2029'da, tarih teyit edilince netleşir. Daha erken tetik: BT liderliğinde değişiklik |

### Elenen (taramadan önce)

| Hesap | Neden | Not |
| --- | --- | --- |
| Tekirdağ Lojistik | Mevcut müşteri: 2025'ten beri Poyraz Yedek kullanıyor, son temas 2026-12-02 | Sahibi Marmara Bölge AE'si. BDR listesine girmez |
| Silivri Ambalaj | "Do not contact": 2026-10-02'de e-postayla ret | Hiçbir kanaldan temas yok |
| Çerkezköy Metal | Açık fırsat: teknik görüşme yapıldı, son temas 2026-12-14 | Sahibi Marmara Bölge AE'si |
| Saray Seramik | Başka sahip (BDR-2) ve son 60 gün içinde temas: 2026-11-25'te ilk e-posta gitti, yanıt yok | 60 günlük pencere 2027-01-24'te kapanıyor, ama hesap BDR-2'de. Pakette 2026-11-05 tarihli ISO 27001 belgesi haberi var (sarayseramik.example/haberler/iso27001, 47 gün). Radar bunu puanlamadı, istersen BDR-2'ye not olarak iletebilirsin |
| Edirne Mobilya | ICP dışı: 120 çalışan, alt sınır 200 | Çalışan sayısı 200'ü geçerse yeniden bakılır |

### İzleme listesi (C)

| Hesap | Neye bakılacak | Sonraki tarama |
| --- | --- | --- |
| Kırklareli Cam | Yeni fırının devreye girmesiyle gelecek yeni hat ya da tesis, BT liderliğinde değişiklik, ilan metninde yedekleme veya felaket kurtarma | 2027-01-19 |
| Hayrabolu Un | Şirketin kendi sitesinde yeni değirmen, depo ya da kapasite haberi; BT ilanı; yeni BT lideri. Her sonuçta şehri kontrol et, Konya'daki aynı adlı şirketle karışıyor | 2027-01-19 |

## 6. Listede yok ama görüldü

Yok. Taramada görülen tek liste dışı şirket Konya'daki Hayrabolu Un Sanayi. Bölge ICP dışında kaldığı için (ICP: Trakya ve Marmara) eklenmedi.

## 7. Varsayımlar ve açık sorular

**Varsayımlar**
- Yaşlar, mesajda verilen 2026-12-22 tarihine göre hesaplandı. HubSpot çıktısının 2026-12-21 tarihli olması bununla tutarlı. Çalışma ortamının saati farklı bir gün gösteriyordu, ama birkaç günlük fark hiçbir hesabın kademesini değiştirmiyor.
- HubSpot çıktısında Çorlu Kablo, Ergene Tekstil ve Babaeski Plastik için kişi kaydı var ama durum, sahip ve son temas boş. Bu üç hesap sahipsiz ve temassız kabul edildi.
- Trakya Lojistik Kümesi adı ve çalışan sayısının olmaması nedeniyle şirket değil, sektör kümelenmesi ya da birlik sayıldı.
- Babaeski Plastik'in şirket sayfası duyurusu, şirketin kendi duyurusu (birinci derece kaynak) olarak değerlendirildi.

**Açık sorular**
1. Trakya Lojistik Kümesi gerçekten bir şirket mi? Değilse alıcı olarak listeden çıkar. Üyelerine ulaşmak için bir kanal olarak düşünülüyorsa bu radarın değil, ayrı bir partner ya da etkinlik çalışmasının işi.
2. Sinyal haritası doğru mu? Özellikle ISO 27001 gibi belge ve denetim haberlerini orta saymak ekibin deneyimine uyuyor mu?
3. Saray Seramik'teki ISO 27001 notunu BDR-2'ye iletmek ister misin?

# gtm

> 🇬🇧 This document is also available in English: [README.md](README.md)

Hangi şirkette çalışırsan çalış kullanabileceğin go-to-market skill'leri. Skill'ler yöntemi taşır; şirkete özel her bilgi (fiyat listesi, indirim yetkileri, ticari şartlar, firma bilgileri, teklif şablonu) ayrı bir **company-context** dosyasında durur ve bu plugin'e hiç girmez. Şirket değiştirdiğinde plugin aynı kalır, yalnızca context dosyası yenilenir.

## İçindekiler

| Skill | Ne yapar |
| --- | --- |
| company-context-builder | Şirket materyallerinden (web sitesi, broşür, fiyat listesi, iç notlar, CRM export'u) company-context dosyasını kurar: her satırın kaynağı ve tarihi olur, çıkarımlar "hipotez" diye işaretlenir, eksikler rol bazlı soru listesine döner; yeni başlayan için 30/60/90 planı çıkarır. Araç yığınını altı katmanda FRIC ile değerlendirir. Win-loss, müşteri sesi ya da yeni fiyat listesiyle context'i günceller; değişiklikleri önce onaya sunar. Şirketin elinde varsa satış süreci, gönderim altyapısı, veri sağlayıcılar, otomasyon ve iç yönlendirme için isteğe bağlı bölümler yazar; şirketin bilerek tutmadığı bölümleri "kapsam dışı" karar olarak kaydeder. |
| gtm-strategy-report | Bir segment, adı belli yeni bir müşteri ya da öne çıkarılacak bir ürün için GTM strateji raporu ve 8-10 slaytlık yönetim sunumu hazırlar. Motion, ICP, fiyatlar, kanıtlar, partnerler ve rakipler context'ten gelir; her iddia kaynak, hesaplama ya da hipotez diye etiketlenir. KPI hedefi ve sektör rakamı uydurmaz; fiyat ve indirim kararlarını sahibine bırakır. Partner sunumu iç veri içermeden, olduğu gibi paylaşılabilir hazırlanır. |
| partner-co-sell | Partnerle yapılan işi planlar ve gözden geçirir. Ortak kampanya planı (hedef hesaplar, ortak değer, roller, takvim, lead ve kayıt kuralları, bütçe ya da MDF talebi, KPI'lar) ve partner QBR'ı (plana göre sonuçlar, sorunlar, karşılıklı talepler, gelecek çeyrek) hazırlar; ikisinin de iç sürümü ve iç veri içermeyen, partnerle paylaşılabilir sürümü olur. Deal registration kontrolünde hangi fırsatın kayda hazır olduğunu, neyin eksik olduğunu, çakışmaları ve süresi dolmak üzere olan kayıtları gösterir, portal için taslak hazırlar. Bütçe taahhüt etmez, kayıt göndermez. |
| signal-radar | Uzun bir hesap listesini tarihli satın alma sinyalleri için tarar ve sıralar. Her hesaba kısa ve sabit bir tarama yapar; yalnızca tarihli ve kaynaklı şirket olaylarını sayar (yatırım, lansman, teklifle ilgili ilan, satın alma rolüne yeni yönetici, büyüme, ihale, platform hareketi). Bir ofis paketi gibi mevcut bir aracın yerine geçen tekliflerde alıcının bugünkü teknoloji yığınına da bakar: MX kaydı uyumu ve açıyı belirler, yenileme tarihi, destek sonu ya da birleşme gibi tarihli olaylar sinyal sayılır; DNS sorgusu yapılamazsa sağlayıcıyı tahmin etmez, kontrol listesine yazar. Hesapları uyum ve sinyale göre katmanlara ayırır, en iyi grubu hook-research'e verir. Rakiple yeni imzalamış, işten çıkarma yapan ya da olay yaşayan hesapları bekletir; müşterileri, açık fırsatları ve ret kayıtlarını eler. Şirket düzeyinde çalışır: kişi verisi toplamaz, kimseyle temas etmez. |
| hook-research | BDR'ın hedef hesaplarını ilk temastan önce araştırır: her hesap için tarihli bir kişi kancası, tarihli bir şirket olayı ve context'teki messaging'e bağlanan bir pain hipotezi, hepsi kaynağıyla; sonunda karar verir: gönder, önce doğrula ya da gönderme. ICP dışı, mevcut müşteri, açık fırsat ya da yakın zamanda temas edilen hesapları eler; kanca uydurmaz, kişilerin özel hayatını kullanmaz. Göndermez, sekansa eklemez. |
| cadence-designer | Çok adımlı outreach kadansı tasarlar ve sonuçlarını inceler. Her adımın kendi nedeni vardır (kanca, soru, kanıt, başka bir rol, yönlendirme sorusu, saygılı kapanış); boş bir "takip ediyorum" adımı yoktur. hook-research'ten yalnızca "gönder" kararı alan hesaplar girer. Çıkış kuralları yanıtı, yönlendirmeyi, herhangi bir kanaldan gelen reddi, bounce'u, ofis dışı otomatik yanıtını ve sönen ürün sinyalini kapsar. Tarihler resmî tatilleri atlar, gönderim saati alıcının saat dilimine göre ayarlanır, günlük yük satışçının kapasitesini aşmaz. Taslaklar gönderenin kendi diliyle yazılır: context'teki örnek mesajlar uzunluğu, hitabı, kapanışı ve soru soruş biçimini belirler. Sekans aracı varsa içe aktarmaya hazır bir CSV verir; yoksa kadansı gün gün yürütür: Google Sheets'te bir takip tablosu, o günün e-postaları alıcısız taslak olarak, arama ve LinkedIn görevleri, posta kutusunda bulunan yanıt, bounce ve ofis dışı yanıtlar satışçının onayına sunulur, ret ise hemen kaydedilir. İncelemede her adımın oranını doğru tabanla hesaplar, açılma oranıyla karar vermez, küçük örneklemi etiketler ve kadanstan çıkmış kişilere yeniden yazılmışsa yakalar. Yalnızca taslak hazırlar; göndermez, sekansa yüklemez. |
| call-block-sheet | Arama bloğundan önce tek sayfa hazırlar: arama sırasına göre her kişi için tarihli kanca, tek cümlelik açılış, keşif sorusu, olası itiraz ve context'ten cevabı, sesli mesaj ve söylenmeyecekler. Ret kaydı, başka sahibi olan ya da araştırmanın beklettiği hesapları listeden çıkarır. Bloktan sonra notları sonuç tablosuna, tarihli sonraki adımlara, CRM not taslaklarına ve kaydedilecek retlere çevirir; aramaz, göndermez, CRM'e onaysız yazmaz. |
| roleplay-sparring | Satış rol oyunu. Ekip ya da bir rol oyunu aracı için senaryo kartları hazırlar: satışçının brief'i, ondan ayrı gizli alıcı kartı (araca yapıştırılabilir persona talimatı olarak), eğitmen notları ve rubrik. Canlı pratikte alıcıyı Claude oynar: "mola" ile ara verilir, "bitir" ile puanlamaya geçilir. Bir pratik kaydını alıntılı kanıtla puanlar; önce doğruluk ve uyuma bakar: yanlış iddia, yetki dışı indirim, izinsiz müşteri adı, yok sayılan ret. Rolü oynar, gerçek kişiyi değil. |
| meeting-handoff | Alınan ilk toplantıyı AE'ye temiz devreder. Tek sayfalık devir notunda alıcının kendi sözleri, BDR'ın yorumu ve bilinmeyenler ayrı durur; verilen her söz "koru / düzelt / AE onaylasın" diye işaretlenir, yetki dışındakilerin karar sahibi yazılır. Kabul kontrolü yapar (kabul, netleştir ya da iade) ve no-show'u azaltan mesajları taslak olarak hazırlar: teyit, hatırlatma, erteleme cevabı, tek no-show takibi. Sales-led, PLG ve partner kaynaklı toplantılar için dalları var; göndermez, davet oluşturmaz, CRM'e onaysız yazmaz. |
| gtm-analytics | Kazanılan ve kaybedilen fırsatlar ile pipeline hakkındaki soruları bir CRM dışa aktarımından ya da tablodan yanıtlar. Önce veriyi kontrol eder (mükerrer kayıt, para birimi, tarih, eksik değer, sonucu sızdıran alan), sonra her rakamı bir betikle hesaplar: segment, kaynak, büyüklük ya da rakibe göre kazanma oranı, örneklem büyüklüğü ve güven aralığıyla; ICP'nin bir kural olarak testi (kaç kazanılmış fırsatı kaçırırdı, kaç kaybedilmişi içeri alırdı); yalnızca yeterli veri varsa ve yalnızca ayrılmış fırsatlarda puanlanan bir model. Segment ve para birimine göre hızı, bekleyen açık fırsatları, dört atıf modelini yan yana (nedenselliği yalnızca kontrol grubunun gösterdiği notuyla) ve CAC, geri ödeme süresi ve magic number'ı yalnızca senin verdiğin rakamlardan çıkarır. Kur vermeden para birimi çevirmez, dış kıyas değerlerini hedef yapmaz, tahmin sorusunu mevcut hızla yanıtlar ve kararı sana bırakır, context değişikliklerini onayına tablo olarak sunar. |
| proposal-builder | Tek satırlık bir brief'ten ya da keşif notlarından fiyatlı teklif hazırlar: fiyatları hesaplar, onay özetini gösterir, sonra şirket şablonunu doldurur (ya da standart düzende yazar), PDF ve Word üretir, gönderim e-postasını taslak olarak hazırlar. Revizyon (v2, v3), değişiklik özeti, SOW taslağı ve takip mesajları da dahil. |
| biz-writing-kit | Türkçe ve İngilizce iş yazışmaları: toplantı talebi, cevapsız takip, fiyat güncellemesi bildirimi, yenileme hatırlatması, referans ve tanıştırma isteği, kamu kurumlarına resmî yazı; e-posta ve satış materyallerinin TR↔EN uyarlaması. Ton, imza ve iddialar company-context'ten gelir; yalnızca taslak hazırlar, göndermez. |
| customer-strategy-decoder | Müşterinin kendi kamuya açık kaynaklarından (faaliyet raporu, yatırımcı sunumu, KAP açıklamaları, röportajlar, iş ilanları) tek sayfalık strateji haritası çıkarır: müşterinin kendi sözleriyle, kaynağı ve tarihi belli 3-5 öncelik, raporladığı KPI'lar, bütçe döngüsü, rol bazında sahipler, teklifin nereye oturduğu ve nereye oturmadığı, sonraki toplantıda doğrulanacak sorular. Bilgi ve çıkarım ayrı tutulur; 18 aydan eski kaynak yalnızca arka plandır. |
| value-ledger | Müşteri başlangıcında başarı planını yazar (hedef sonuç, başlangıç değeri, nasıl ölçüleceği, ilk değer tarihi, 30/60/90 kontrolleri) ve teslim edilen değerin kaydını tutar. Her kayıt doğrulandı, müşteri söyledi ya da tahmin olarak işaretlenir ve nerede kullanılabileceğini söyler; yerinde sayan ve olumsuz sonuçlar da kalır, kamuya kullanım yazılı izin ister, her gözden geçirmede karpuz kontrolü yapılır (kullanım yeşil, değer ya da ilişki zayıf). |
| qbr-ebr-builder | Mevcut bir müşteri için QBR ya da EBR hazırlar: beş soru üzerine kurulu müşteri sunumu (ne ilerledi, ne gecikti, yenileme ya da taahhüt riski, müşterinin hedefine bağlı fırsatlar, alınacak kararlar), iç hazırlık sayfası, toplantı öncesi ve sonrası taslaklar. Taahhüt tüketimi dahil her rakam bir betikten gelir, run rate'ler öyle etiketlenir; iç sağlık puanı, marj ve yenileme stratejisi müşteri sunumuna girmez. |
| champion-tracker | Şampiyon ya da sponsor ayrıldığında veya yeni bir yönetici geldiğinde: rol bazında paydaş görünümü, yenilemeye riski, sahipleri ve tarihleri belli ilk 30 gün planı ve tanıştırma taslakları. Ayrılan şampiyonun yeni şirketi BDR için sıcak lead olur; yalnızca kamuya açık, tarihli, şirket düzeyinde bilgiyle, müşteri verisi ve kişisel bilgi taşınmadan. |
| renewal-negotiation | Yenilemeyi sözleşmenin tarihlerinden hazırlar: T-180/T-90 takvimi, iki tarafın alternatifleri ve çekilme noktası, teslim edilen değere dayanan fiyat değişikliği gerekçesi, her ödünün bir karşılığı ve onaylayıcısı olan merdiven. İç plan ve iç bilgi içermeyen müşteri notu yazar; yetkinin ötesinde fiyat, indirim, kredi ya da şart söylemez. |

Tek plugin, üç skill ailesi: GTM, BDR ve KAM. BDR akışı: signal-radar → hook-research → cadence-designer → call-block-sheet → roleplay-sparring → meeting-handoff; gtm-analytics sonuçlarını okur. Tek bir müşteri için KAM akışı: customer-strategy-decoder → value-ledger → qbr-ebr-builder → kilit kişi değişirse champion-tracker → renewal-negotiation. Rol bazında paylaşmak için her skill ayrı `.skill` paketi olarak da çıkar.

## Kurulum

1. Plugin'i yükle: Claude uygulamasında `gtm.plugin` dosyasını, Claude Code'da `lara-gtm` marketplace'inden `gtm` plugin'ini.
2. Şirketin için bir `company-context.md` hazırla: "Yeni işe başladım, materyaller ekte, context'i kur" demen yeterli, company-context-builder kurar. Doldurulan dosyayı Claude projesinin dosyalarına ya da talimatlarına koy veya sohbete ekle. Her skill onu aynı sırayla arar (eklediğin ya da adını verdiğin dosya, proje, kurulu bir şirket context skill'i) ve hangisini kullandığını söyler.
3. Şirketin hazır bir Word teklif şablonu varsa bir kez işaretlenmesi gerekir. Claude bunu seninle birlikte yapar (`references/template-onboarding.md`). Şablon yoksa standart düzen kullanılır: Kapak, İçindekiler, 1 Özet, 2 Firmamızın Tanıtımı, 3 Kapsam, 4 Çözüm, 5 Fiyatlandırma, 6 Ödeme Koşulları.

## Nasıl kullanılır

- "Ege Tekstil için teklif çıkar: Standart 120 kişi, 1 yıl taahhüt, %10 indirim, 3 gün taşıma."
- "Dünkü görüşmenin notları ekte, müşteriye gidecek teklifi hazırla."
- "Müşteri v1'e dönüş yaptı, v2'yi hazırla ve değişiklik özetini çıkar."
- "Yeni işe başladım, şirketin materyalleri ekte. Context'i kur ve 30/60/90 planımı çıkar."
- "Araç yığınımızı değerlendir: Salesforce, HubSpot, Apollo, Outreach..."
- "Win-loss özeti ve yeni fiyat listesi ekte, context'i güncelle."
- "Flex müşterilerine fiyat güncellemesini bildiren e-postayı yaz, İngilizcesini de hazırla."
- "Belediyeden gelen bilgi talebi yazısına resmî cevap hazırla."
- "Bu haftanın hedef listesi ekte, yazmadan önce her hesabı araştır, kanca var mı?"
- "Yarın 10:00'da arama bloğum var, arama sayfamı hazırla." / "Blok bitti, notlarım bunlar, kayda çevir."
- "Finans sektörü için GTM stratejisi ve yönetim sunumu hazırla; Microsoft ekibi için partner versiyonu da lazım."
- "Ege Market'i kazanmak için hesap planı ve 8 slaytlık sunum hazırla, toplantı notum ekte."
- "Google ekibiyle ortak kampanya planı hazırla, partnerle paylaşılacak versiyonu da lazım." / "Bu fırsatlardan hangileri kayda hazır?"
- "Bu hedef listeden kimle başlayalım? Sinyal tara, en iyi 10'u araştırmaya ver."
- "Müşteriyi sen oyna, CISO'ya soğuk arama pratiği yapalım, zor ol." / "Pratik kaydım ekte, beni puanla."
- "Rol oyunu aracımız için üç senaryo kartı hazırla."
- "Toplantı aldım, notlarım ekte: AE'ye devir notunu ve teyit mesajını hazırla." / "Müşteri toplantıya gelmedi, takip mesajını yaz."
- "Dünkü araştırmada 'gönder' çıkan hesaplar için pazartesi başlayan bir kadans kur, sequence aracı için CSV de ver." / "Geçen çeyreğin adım adım sonuçları ekte: hangi adım çalışıyor, neyi değiştirelim?"
- "Son iki yılın kapanmış fırsatları ekte: neden kazanıp neden kaybediyoruz, ICP'miz tutuyor mu?" / "Pipeline'ı gerçekten hangi kanal getiriyor? Atıf modellerini karşılaştır."

## Değişmeyen kurallar

- Her rakam fiyat motorundan gelir; elle hesaplanmış tutar teklife girmez.
- Belge üretilmeden önce fiyat özeti onayına sunulur.
- Strateji raporu KPI hedefi ya da kaynaksız pazar rakamı uydurmaz; hedef yoksa "belirlenecek" yazar.
- Fiyat, indirim, vade ve sözleşme şartı kararlarını skill vermez; onay gereken yerde onaylayanı söyler, müşteri taleplerini işaretli bırakır.
- E-posta hiçbir zaman gönderilmez, yalnızca taslak hazırlanır; alıcı eklenmez.
- Company-context'te "Kapsam dışı" işaretli bölüm şirket kararıdır: soru sorulmaz, uyarı eklenmez. Hipotez olarak işaretli satır soruyu yönlendirebilir ama müşteriye iddia olarak söylenmez.
- Her skill için tek uzunluk kuralı: sohbetteki yanıt taslaklar hariç en fazla 250 kelime civarı; bir belge en fazla 250 kelime civarı tek bir özetle açılır; tek sayfalık çıktı 600 kelimenin altında kalır. İstenmeyen dosya üretilmez.
- Her oran dayandığı sayıyla (k/n) gösterilir; küçük örneklem etiketlenir, senin vermediğin bir kurla para birimi çevrilmez.
- Taslaklar gönderenin diliyle, context'teki örnek mesajlara bakılarak yazılır ve gösterilmeden önce yapay zekâ izlerine karşı kontrol edilir.
- Firma tanıtımı ve ödeme koşulları yalnızca company-context'teki onaylı metinlerden yazılır.
- İç veri (win-loss, ürün kullanım verisi, başka müşterinin bilgisi, iç fiyatlar) müşteriye ya da partnere giden hiçbir metne girmez.
- Kişilerin özel hayatı (sağlık, aile) ve kişisel profillerden ya da paylaşımlardan alınan iletişim bilgileri hiçbir çıktıya girmez. Rol oyununda rol oynanır, gerçek kişi değil.
- Satışçının verdiği ama tutulamayacak sözler (indirim, garanti, izni olmayan referans) devirde işaretlenir ve müşteriye giden mesajlarda tekrarlanmaz.
- Context'e kişisel veri (müşteri kontaklarının ad, e-posta, telefonu) ve izinsiz müşteri adı girmez; çalışan adları yalnızca şirket karar verirse iç yönlendirme bölümüne girer. Marj, maliyet ve prim bilgisi context'e değil, erişimi kısıtlı ayrı bir dosyaya yazılır. Context değişiklikleri onayın olmadan uygulanmaz.

## Gerekenler

python-docx, LibreOffice ve poppler; şablonsuz düzen için Node ve `docx` paketi. Eksik olan varsa Claude kurar ya da neyin eksik olduğunu söyler.

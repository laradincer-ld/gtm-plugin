# gtm

Hangi şirkette çalışırsan çalış kullanabileceğin go-to-market skill'leri. Skill'ler yöntemi taşır; şirkete özel her bilgi (fiyat listesi, indirim yetkileri, ticari şartlar, firma bilgileri, teklif şablonu) ayrı bir **company-context** dosyasında durur ve bu plugin'e hiç girmez. Şirket değiştirdiğinde plugin aynı kalır, yalnızca context dosyası yenilenir.

## İçindekiler

| Skill | Ne yapar |
| --- | --- |
| company-context-builder | Şirket materyallerinden (web sitesi, broşür, fiyat listesi, iç notlar, CRM export'u) company-context dosyasını kurar: her satırın kaynağı ve tarihi olur, çıkarımlar "hipotez" diye işaretlenir, eksikler rol bazlı soru listesine döner; yeni başlayan için 30/60/90 planı çıkarır. Araç yığınını altı katmanda FRIC ile değerlendirir. Win-loss, müşteri sesi ya da yeni fiyat listesiyle context'i günceller; değişiklikleri önce onaya sunar. Şirketin elinde varsa satış süreci, gönderim altyapısı, veri sağlayıcılar, otomasyon ve iç yönlendirme için isteğe bağlı bölümler yazar; şirketin bilerek tutmadığı bölümleri "kapsam dışı" karar olarak kaydeder. |
| gtm-strategy-report | Bir segment, adı belli yeni bir müşteri ya da öne çıkarılacak bir ürün için GTM strateji raporu ve 8-10 slaytlık yönetim sunumu hazırlar. Motion, ICP, fiyatlar, kanıtlar, partnerler ve rakipler context'ten gelir; her iddia kaynak, hesaplama ya da hipotez diye etiketlenir. KPI hedefi ve sektör rakamı uydurmaz; fiyat ve indirim kararlarını sahibine bırakır. Partner sunumu iç veri içermeden, olduğu gibi paylaşılabilir hazırlanır. |
| hook-research | BDR'ın hedef hesaplarını ilk temastan önce araştırır: her hesap için tarihli bir kişi kancası, tarihli bir şirket olayı ve context'teki messaging'e bağlanan bir pain hipotezi, hepsi kaynağıyla; sonunda karar verir: gönder, önce doğrula ya da gönderme. ICP dışı, mevcut müşteri, açık fırsat ya da yakın zamanda temas edilen hesapları eler; kanca uydurmaz, kişilerin özel hayatını kullanmaz. Göndermez, sekansa eklemez. |
| call-block-sheet | Arama bloğundan önce tek sayfa hazırlar: arama sırasına göre her kişi için tarihli kanca, tek cümlelik açılış, keşif sorusu, olası itiraz ve context'ten cevabı, sesli mesaj ve söylenmeyecekler. Ret kaydı, başka sahibi olan ya da araştırmanın beklettiği hesapları listeden çıkarır. Bloktan sonra notları sonuç tablosuna, tarihli sonraki adımlara, CRM not taslaklarına ve kaydedilecek retlere çevirir; aramaz, göndermez, CRM'e onaysız yazmaz. |
| biz-writing-kit | Türkçe ve İngilizce iş yazışmaları: toplantı talebi, cevapsız takip, fiyat güncellemesi bildirimi, yenileme hatırlatması, referans ve tanıştırma isteği, kamu kurumlarına resmî yazı; e-posta ve satış materyallerinin TR↔EN uyarlaması. Ton, imza ve iddialar company-context'ten gelir; yalnızca taslak hazırlar, göndermez. |
| proposal-builder | Tek satırlık bir brief'ten ya da keşif notlarından fiyatlı teklif hazırlar: fiyatları hesaplar, onay özetini gösterir, sonra şirket şablonunu doldurur (ya da standart düzende yazar), PDF ve Word üretir, gönderim e-postasını taslak olarak hazırlar. Revizyon (v2, v3), değişiklik özeti, SOW taslağı ve takip mesajları da dahil. |

Tek plugin; GTM, BDR ve KAM skill aileleri yol haritasına göre eklenecek. Rol bazında paylaşmak için her skill ayrı `.skill` paketi olarak da çıkar.

## Kurulum

1. Plugin'i yükle.
2. Şirketin için bir `company-context.md` hazırla: "Yeni işe başladım, materyaller ekte, context'i kur" demen yeterli, company-context-builder kurar. Doldurulan dosyayı Claude projesinin talimatlarına ya da bağlı bir klasöre koy.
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

## Değişmeyen kurallar

- Her rakam fiyat motorundan gelir; elle hesaplanmış tutar teklife girmez.
- Belge üretilmeden önce fiyat özeti onayına sunulur.
- Strateji raporu KPI hedefi ya da kaynaksız pazar rakamı uydurmaz; hedef yoksa "belirlenecek" yazar.
- Fiyat, indirim, vade ve sözleşme şartı kararlarını skill vermez; onay gereken yerde onaylayanı söyler, müşteri taleplerini işaretli bırakır.
- E-posta hiçbir zaman gönderilmez, yalnızca taslak hazırlanır; alıcı eklenmez.
- Firma tanıtımı ve ödeme koşulları yalnızca company-context'teki onaylı metinlerden yazılır.
- Context'e kişisel veri (müşteri kontaklarının ad, e-posta, telefonu) ve izinsiz müşteri adı girmez; çalışan adları yalnızca şirket karar verirse iç yönlendirme bölümüne girer. Marj, maliyet ve prim bilgisi context'e değil, erişimi kısıtlı ayrı bir dosyaya yazılır. Context değişiklikleri onayın olmadan uygulanmaz.

## Gerekenler

python-docx, LibreOffice ve poppler; şablonsuz düzen için Node ve `docx` paketi. Eksik olan varsa Claude kurar ya da neyin eksik olduğunu söyler.

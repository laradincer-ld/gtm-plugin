# company-context.md · <Şirket>

<!--
Bu dosya şirkete özeldir ve taşınabilir plugin'e hiç girmez. Şirketin kendi klasöründe ve Claude projesinin talimatlarında durur.
Her bölüm başlığının hemen altındaki satıra son güncelleme tarihi ve kaynak yazılır; okuyan herkes görsün diye yorum satırında değil, metinde durur.
Her bilgi satırı kaynağını taşır: (kaynak: dosya, sayfa/URL, tarih). Çıkarım "(hipotez: ...)" diye, bilinmeyen "[[SORU: ...]]" diye işaretlenir. Hipotez satırı soruyu ve açıyı yönlendirir; müşteriye iddia olarak söylenmez.
İngilizce bir context'te başlıklar sağdaki adlarla yazılır; context_check.py iki dili de tanır.
Şirketin bilerek tutmadığı bir bölümün başlığının altına tek satır yazılır: **Kapsam dışı (<rol ya da ad>, <tarih>):** <ne, ve bilgi nerede duruyor>. Bu bir karardır, boşluk değildir; soru açılmaz, eskime uyarısı verilmez.
Yalnızca bazı kişilerin görebileceği bilgi (marj, maliyet oranı, prim kuralı, bayi marjı) bu dosyaya girmez; yanındaki ayrı bir dosyada durur, bu dosyadaki ilgili bölüm yalnızca o dosyanın adını verir.
İsteğe bağlı bölümler (tablonun sonunda) yalnızca malzeme varsa yazılır; yoksa eksik sayılmaz.

Bölüm                                   English heading                        En çok kullanan
Kaynaklar                               Sources                                Hepsi (bu dosyanın dayandığı belgeler)
GTM motion                              GTM motion                             Hepsi
Müşteri yönetim modeli                  Customer management model              KAM
Ürün ve teklif                          Product and offer                      GTM, KAM (proposal-builder)
Fiyat listesi                           Price list                             GTM, KAM (proposal-builder)
İndirim ve onay                         Discounts and approvals                GTM, KAM (proposal-builder, renewal-negotiation)
Ticari şartlar ve madde kütüphanesi     Commercial terms and clause library    GTM, KAM (proposal-builder)
Firma bilgileri                         Legal entity                           GTM, KAM (proposal-builder)
Firma tanıtımı                          Company introduction                   Hepsi
Yazışma ve ton                          Correspondence and tone                Hepsi (biz-writing-kit)
ICP ve personalar                       ICP and personas                       GTM, BDR, KAM
Messaging                               Messaging                              BDR, GTM
Rakipler                                Competitors                            GTM, BDR, KAM
Partner ekosistemi                      Partner ecosystem                      GTM, KAM
Kanıt noktaları                         Proof points                           Hepsi
Araçlar                                 Tools                                  Hepsi
Veri politikası                         Data policy                            Hepsi
Eşikler                                 Thresholds                             Hepsi
Teklif şablonu ve teslim                Proposal template and delivery         proposal-builder
Değişiklik günlüğü                      Change log                             -

İsteğe bağlı bölümler (Teklif şablonu ve teslim'den sonra, Değişiklik günlüğü'nden önce):
Satış süreci ve CRM kuralları           Sales process and CRM rules            GTM, BDR, KAM
Gönderim altyapısı                      Sending infrastructure                 BDR
Veri sağlayıcılar                       Data providers                         BDR, GTM
Otomasyon ve veri ambarı                Automation and warehouse               GTM
Kişiler ve iç linkler                   People and internal links              Hepsi (yalnızca şirket içi)
-->

## Kaynaklar
| Belge | Tarih | Yazan | Hangi bölümler |
| --- | --- | --- | --- |
|  |  |  |  |

## GTM motion
_Son güncelleme: YYYY-AA-GG · Kaynak: _
- Motion: sales-led / PLG / partner-led / hibrit (hibritse segment bazında hangisi)
- Dayandığı kanıt
- Gelirin kaynak kırılımı (doğrudan, partner, self-serve), biliniyorsa

## Müşteri yönetim modeli
_Son güncelleme: YYYY-AA-GG · Kaynak: _
- KAM / CSM / scaled / segmente göre karışık / henüz sahibi yok
- Hangi müşteri hangi modelde (ör. ilk 20 hesap KAM, geri kalanı scaled)
- Yenileme ve büyüme kimin sorumluluğunda
- Değerlendirme ritmi: QBR/EBR hangi hesaplarda, ne sıklıkla, müşteri tarafında kimle

## Ürün ve teklif
_Son güncelleme: YYYY-AA-GG · Kaynak: _
- Satılan ürün ve hizmetler, paketler
- Her ürün/hizmet için 2-3 cümlelik onaylı açıklama (teklifin "Çözüm" bölümü bundan yazılır)
- Fiyat modeli ve satış birimi (koltuk, tüketim, proje, adam/gün, çıktı temelli...)
- Paket seçim kuralları (ör. "500 EPS üstü Gelişmiş paket")
- Satılmayan birimler (ör. "uç nokta bazlı fiyatımız yok")
- Hızlı teklifte zorunlu bilgiler

## Fiyat listesi
_Son güncelleme (son doğrulama): YYYY-AA-GG · Kaynak: · Yürürlük:_
Sütun seçim kuralı (birden fazla fiyat sütunu varsa):
| Kalem | Birim | Liste fiyatı | Not |
| --- | --- | --- | --- |
|  |  |  |  |

Para birimi:
KDV dahil mi, hariç mi:
Taahhüde göre fiyat kuralı:
Hizmet günlük bedelleri:
Minimumlar:

## İndirim ve onay
_Son güncelleme: YYYY-AA-GG · Kaynak: _
- Kim, hangi orana kadar indirim verebilir (rol olarak)
- Standart taahhüt indirimleri
- Standart dışı ticari şartları (vade, ödeme planı, ceza maddesi...) kim onaylar

## Ticari şartlar ve madde kütüphanesi
_Son güncelleme: YYYY-AA-GG · Kaynak: _
Teklifin "Ödeme Koşulları" bölümü yalnızca bu maddelerden kurulur.
- Ödeme vadesi
- Faturalama sıklığı ve zamanı
- KDV uygulaması ve oranı
- Kur maddesi (döviz bazlı fiyatlarda)
- Teklif geçerlilik süresi
- Minimum sözleşme süresi
- Koşullu maddeler
- Yurt dışı müşterilerde vergi uygulaması kimin onayıyla belirlenir

## Firma bilgileri
_Son güncelleme: YYYY-AA-GG · Kaynak: _
- Ticari unvan
- Vergi dairesi ve numarası
- Adres
- İmza yetkilisi (rol ve ad)
- Satış iletişim adresi (kurumsal adres, kişisel numara değil)

## Firma tanıtımı
_Son güncelleme: YYYY-AA-GG · Kaynak: _
Burada olmayan bir iddia dışarı giden hiçbir belgeye girmez.
- Onaylı tanıtım metni (1-2 paragraf) ve onaylayan
- İş ortaklıkları ve yetkinlikler
- Sertifikalar (geçerlilik tarihiyle)

## Yazışma ve ton
_Son güncelleme: YYYY-AA-GG · Kaynak: _
- Varsayılan dil ve hitap (ör. "Merhaba Ayşe Hanım," mevcut müşteriye; "Sayın Ayşe Yılmaz," ilk resmî temasta)
- Kapanış ve imza bloğu (ad, unvan, şirket, kurumsal telefon ya da adres)
- Marka ve ürün adlarının yazımı
- Kaçınılacak ifadeler ve verilmeyecek sözler
- Örnek mesajlar: şirketten birinin gönderdiği ve yanıt alan 3-5 gerçek mesaj (ilk temas, takip, teklif sonrası gibi türüyle ve diliyle; müşteri adı ve kişisel bilgi çıkarılmış ya da izinli). Skill'ler taslakları bu mesajların uzunluğuna, hitabına, kapanışına ve soru soruş biçimine göre yazar
- E-posta alt bilgisi (gizlilik, KVKK, ticari ileti ret metni gerekiyorsa)
- Resmî yazılarda antet, sayı düzeni ve imza yetkilisi

## ICP ve personalar
_Son güncelleme: YYYY-AA-GG · Kaynak: _
- Hedef segmentler (sektör, büyüklük, bölge) ve dayandığı veri
- Satın alma komitesi: personalar, her birinin pain'i ve başarı ölçütü
- Diskalifiye kriterleri

## Messaging
_Son güncelleme: YYYY-AA-GG · Kaynak: _
| Persona | Pain | Değer önerisi | Kanıt (dış: müşteriye söylenebilir / iç: yalnızca bizim için) |
| --- | --- | --- | --- |
|  |  |  |  |

## Rakipler
_Son güncelleme: YYYY-AA-GG · Kaynak: _
- Rakip: nerede karşılaşılıyor, nerede kazanılıyor ve kaybediliyor, kanıt sayısı ve kaynağı

## Partner ekosistemi
_Son güncelleme: YYYY-AA-GG · Kaynak: _
- Partner türü (hyperscaler, üretici, ISV, reseller, danışmanlık), program seviyesi
- Co-sell ve deal registration kuralları
- Partner kaynaklı gelir payı, biliniyorsa

## Kanıt noktaları
_Son güncelleme: YYYY-AA-GG · Kaynak: _
| Kanıt | Tür | Ölçülen sonuç | Kullanım izni | İzin kapsamı (pazar, dil, kanal) | Kaynak |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

## Araçlar
_Son güncelleme: YYYY-AA-GG · Kaynak: _
| Katman | Araç | Ne için kullanılıyor | Sahibi | Not |
| --- | --- | --- | --- | --- |
| Kayıt sistemi (CRM) |  |  |  |  |
| Veri (ambar, veri sağlayıcılar) |  |  |  |  |
| Sinyal |  |  |  |  |
| Orkestrasyon |  |  |  |  |
| Yürütme (sekans, gönderim) |  |  |  |  |
| AI ve ajan |  |  |  |  |

## Veri politikası
_Son güncelleme: YYYY-AA-GG · Kaynak: _
- Claude'a hangi veri verilebilir, hangisi verilemez
- Kişisel veri kuralı (KVKK/GDPR), anonimleştirme
- Müşteri adları hangi koşulda kullanılabilir (referans izni)
- Çalışan adları tutuluyor mu: tutuluyorsa "Çalışan adları bilerek tutuluyor (<karar veren>, <tarih>)" satırı; adlar yalnızca "Kişiler ve iç linkler" bölümünde
- Kısıtlı yan dosyalar (marj, maliyet, prim): dosya adı ve kimin okuyabileceği

## Eşikler
_Son güncelleme: YYYY-AA-GG · Kaynak: değiştirilebilir varsayılanlar_
- Eskime uyarısı: fiyat listesi 90 gün, diğer bölümler 180 gün
- Rakip veya messaging değişikliği için en az kanıt: 3 bağımsız fırsat ya da görüşme
- GTM hedefleri (KPI, hedef değer, dönem, sahibi): şirket belirlediyse yazılır; yoksa boş kalır, raporlar hedef uydurmaz
- BDR: kanca tazeliği (şirket olayı 90 gün, kişi paylaşımı 60 gün), son temas penceresi 90 gün, bir çalışmada en çok 10 hesap
- KAM: taahhüt temposu ±5 puan bandında "yolunda"; başarı planı 90 gün güncellenmezse eskimiş; sponsorla 60 gün temas yoksa "sessiz sponsor"; 12 aydan eski değer kaydı sonuç olarak kullanılmadan önce yeniden doğrulanır; müşterinin 18 aydan eski kaynağı yalnızca arka plandır; yenileme hazırlığı T-180'de başlar; ayrılan şampiyona yeni rolünde en erken 30 gün sonra yazılır

## Teklif şablonu ve teslim
_Son güncelleme: YYYY-AA-GG · Kaynak: _
- Şablon dosyası ve konumu (yoksa proposal-builder'ın standart yapısı kullanılır)
- Şablon işaretleri, fiyat tablosu yeri, koşullu bloklar
- Dosya adı kalıbı, çıktı biçimleri
- E-posta taslağı ayarları (CC, konu, gövde, imza) ve kayıt klasörü
- Şablon yoksa: marka rengi, yazı tipi ve logo dosyası

## Satış süreci ve CRM kuralları
_Son güncelleme: YYYY-AA-GG · Kaynak: _
- Lead ve fırsat açma kuralları, nitelendirme çerçevesi ve kapıları (ör. SPIN, MEDDPICC)
- Fırsat aşamaları, her aşamanın çıkış kriteri ve olasılığı
- Bekletme ve kapatma kuralları, zorunlu alanlar
- BDR → AE devri: ne zaman, hangi bilgiyle

## Gönderim altyapısı
_Son güncelleme: YYYY-AA-GG · Kaynak: _
- Soğuk gönderim ve ana alan adları, posta kutuları ve günlük limitleri
- Gönderim araçları; SPF, DKIM, DMARC durumu; ısınma
- Ret (opt-out) ve İYS kaydı nasıl işleniyor

## Veri sağlayıcılar
_Son güncelleme: YYYY-AA-GG · Kaynak: _
- Lisanslı ve lisanssız sağlayıcılar, hangisi ne için
- Zenginleştirme sırası (waterfall), kredi bütçesi ve sahibi

## Otomasyon ve veri ambarı
_Son güncelleme: YYYY-AA-GG · Kaynak: _
- Çalışan otomasyonlar: ne yapar, sahibi, nasıl kapatılır ve geri alınır
- Veri ambarı ve CRM verisinin Claude'a ulaşma yolu

## Kişiler ve iç linkler
_Son güncelleme: YYYY-AA-GG · Kaynak: _
Yalnızca şirket içi. Müşteri kontakları, kişisel telefonlar ve parola ya da giriş bilgisi taşıyan linkler hiç girmez.
- Soru → kişi ya da rol yönlendirmesi (ör. "teknik kapsam için: Çözüm Mimarı"); adlar yalnızca Veri politikası izin veriyorsa
- İç linkler (wiki, klasör, pano) ve ne için
- Şirket içi sözlük

## Değişiklik günlüğü
| Tarih | Bölüm | Değişiklik | Kaynak |
| --- | --- | --- | --- |

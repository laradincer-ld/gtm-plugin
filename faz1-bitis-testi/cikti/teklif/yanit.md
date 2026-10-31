Ege Market Zinciri teklifi hazır. Şirket şablonuyla doldurdum, iki opsiyonlu ve 3 yıl taahhütlü. PDF ve Word dosyaları `cikti/teklif/` klasöründe:

- `EgeMarketZinciri_KiyiBulut_Bulutofis_Teklif_12.10.2026.pdf` (müşteriye gidecek dosya, 5 sayfa)
- `EgeMarketZinciri_KiyiBulut_Bulutofis_Teklif_12.10.2026.docx` (düzenlemek için)

## Fiyat özeti (onayladığınız haliyle)

Fiyatlar Ekim 2026 listesinden alındı (yürürlük 01.10.2026). 3 yıl taahhüt olduğu için Commit fiyatı uygulandı. Tutarlar TRY ve KDV hariç. Rakamların hepsi fiyat motorunun çıktısıdır.

**Opsiyon 1: Genel müdürlükte Standart, mağazalarda Başlangıç**

| Kalem | Adet | Liste birim fiyat (₺/kullanıcı/ay) | İndirim | Aylık | 1. Yıl | 2. Yıl | 3. Yıl | 3 yıl |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bulutofis Standart (genel müdürlük) | 110 | 158 | - | 17.380 | 208.560 | 208.560 | 208.560 | 625.680 |
| Bulutofis Başlangıç (mağazalar) | 150 | 79 | - | 11.850 | 142.200 | 142.200 | 142.200 | 426.600 |
| **Lisans toplamı** | | | | **₺29.230** | ₺350.760 | ₺350.760 | ₺350.760 | **₺1.052.280** |

**Opsiyon 2: Genel müdürlükte Plus, mağazalarda Başlangıç**

| Kalem | Adet | Liste birim fiyat (₺/kullanıcı/ay) | İndirim | Aylık | 1. Yıl | 2. Yıl | 3. Yıl | 3 yıl |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bulutofis Plus (genel müdürlük) | 110 | 248 | - | 27.280 | 327.360 | 327.360 | 327.360 | 982.080 |
| Bulutofis Başlangıç (mağazalar) | 150 | 79 | - | 11.850 | 142.200 | 142.200 | 142.200 | 426.600 |
| **Lisans toplamı** | | | | **₺39.130** | ₺469.560 | ₺469.560 | ₺469.560 | **₺1.408.680** |

**E-posta taşıma (iki opsiyonda da aynı, tek seferlik):** 8 adam/gün × ₺18.000 = **₺144.000**

| Taşıma dahil | 1. yıl | 3 yıl toplam |
| --- | --- | --- |
| Opsiyon 1 | ₺494.760 | ₺1.196.280 |
| Opsiyon 2 | ₺613.560 | ₺1.552.680 |

İlk yılda Opsiyon 2'nin lisans bedeli Opsiyon 1'den ₺118.800 fazla. Liste fiyat kullandığımız ve indirim olmadığı için ek onay gerekmiyor.

## Yaptığım varsayımlar (göndermeden önce kontrol edin)

1. **Taşıma gün ücreti: 18.000 TRY/adam-gün.** Yeni Ekim listesi üreticinin listesi ve taşıma hizmetini içermiyor. Bu ücreti context'teki fiyat bölümünden aldım. O bölüm en son 10.01.2026'da doğrulanmış, yani 90 günlük eskime eşiğini geçmiş. Ücret değiştiyse söyleyin, motoru yeniden çalıştırıp belgeleri güncellerim.
2. **Context'teki fiyat tablosu hâlâ Ocak listesini gösteriyor.** Lisans fiyatlarını sizin verdiğiniz Ekim CSV'sinden aldım. Context'teki tablonun Ekim listesiyle değiştirilmesi gerekiyor.
3. **Taşıma ayrı bir tabloda.** Opsiyon tablolarında yalnızca lisanslar var, taşıma şablonun "Taşıma hizmeti" tablosunda tek satır olarak duruyor. Özet bölümündeki ilk yıl ve 3 yıl toplamlarına taşıma dahil.
4. **Fiyat sabitleme maddesi.** İki opsiyon da taahhütlü olduğu için "Sağlanan lisans birim fiyatları ... 3 yıl boyunca değişmeyecektir" ifadesini kullandım. Bu madde Finans Direktörü'nün maliyetin öngörülebilir olması isteğine de karşılık veriyor; Özet ve Çözüm bölümlerinde bu yönüyle öne çıkardım.
5. **Bulutofis Başlangıç için onaylı ürün açıklaması yok.** Context'te yalnızca Standart ve Plus'ın açıklaması var. Çözüm bölümüne Başlangıç'ın özelliklerini yazmadım, sadece mağaza kullanıcıları için önerilen paket olduğunu belirttim. Açıklamayı context'e eklerseniz belgeye de koyarım.
6. **Kapsam dışı kalemler ve müşteri sorumlulukları.** Bunları ben yazdım, context'ten gelmiyor:
   - Exchange sunucusunun devreden çıkarılması kapsam dışında.
   - Müşteri, sunucuya yönetici erişimi ve DNS değişiklik yetkisi verecek.
   - Müşteri bir irtibat kişisi belirleyecek.

   Ekibinizin standardına uyuyor mu, kontrol edin.
7. **Takvim toplantı notundan.** Geçiş Ocak 2027'de yapılacak, Aralık'ta mağazalarda taşıma yok. Kesin tarihleri "sipariş sonrasında birlikte belirlenir" diye bıraktım.
8. **Belgede yer almayanlar:**
   - Teklif numarası yok, çünkü context'te numaralandırma kuralı tanımlı değil.
   - Lisans faturalama sıklığı (aylık ya da yıllık) madde kütüphanesinde olmadığı için belgede yer almıyor.
9. **Dosya adı ve tarihler.** Dosya adında firma adını boşluksuz yazdım (`EgeMarketZinciri`). Teklif tarihi 12.10.2026, geçerlilik 27.10.2026 (15 gün).

## Müşteriye sorulacaklar / dikkat edilecekler

- **Taşıma eforu:** 8 adam/gün tahmini, teknik görüşmede posta kutusu sayısı ve veri hacmi netleşince kesinleşecek. Belgede de "tahmini" olarak geçiyor.
- **E-posta saklama (KVKK):** Opsiyon 2'deki arşivleme yalnızca genel müdürlükteki 110 kullanıcıyı kapsıyor. Mağazalardaki 150 kullanıcı iki opsiyonda da arşivleme kapsamı dışında. Talimatınız gereği ek kalem koymadım. Mağazalar için de saklama gerekiyorsa, context'teki "Arşiv kullanıcısı" kaleminin bu ihtiyaca uyup uymadığını kontrol edip fiyatlandırabiliriz.
- **Mobil kullanım:** Mağaza müdürlerinin çoğu e-postayı telefondan kullanıyor. Başlangıç paketinin buna uygunluğunu teknik görüşmede doğrulayın.
- **Geçerlilik süresi:** Teklif 27.10.2026'da sona eriyor, müşterinin bütçe dönemi ise kasımda. Kasımda güncel bir sürüm göndermek gerekebilir.
- **İç not, belgede yok:**
  - Bulutix de teklif vermiş. Q3'te Commit fiyatında yaklaşık %10-12 daha düşük teklif verdiler.
  - Bizim farkımız taşımayı kendi ekibimizin yapması ve kesinti planı. Belgedeki Çözüm bölümü bunu onaylı taşıma açıklamasıyla anlatıyor.
  - Müşteri indirim isterse onay sınırları şöyle: %5'e kadar temsilci, %5–15 Satış Müdürü, %15 üstü Genel Müdür.

## Görsel kontrol

PDF'in her sayfasını görüntü olarak kontrol ettim:

- Kapak ve firma bilgileri doğru.
- İçindekiler'deki sayfa numaraları PDF ile birebir uyuşuyor: Özet 3, Tanıtım 3, Kapsam 3, Çözüm 4, Fiyatlandırma 4, Ödeme Koşulları 5.
- Her fiyat tablosu tek sayfada, bölünen tablo yok.
- Belgede kalmış işaret (`{{...}}`) yok.
- Belgedeki her tutar fiyat motorunun çıktısıyla eşleşiyor.
- Belgede iç bilgi yok: rakip adı, onay zinciri veya müşteri temsilcisinin kendi sözleri geçmiyor.

## Kapak e-postası taslağı (gönderilmedi)

E-posta aracı bağlı olmadığı için taslağı metin olarak bırakıyorum. Alıcıyı siz ekleyin, PDF'i de iliştirin.

**Alıcı:** (boş)
**CC:** satis-destek@kiyibulut.example
**Konu:** Ege Market Zinciri & Kıyı Bulut - Bulutofis Teklifi

> Selin Hanım merhaba,
>
> 24 Eylül'deki görüşmemiz için tekrar teşekkür ederiz. Ekte, genel müdürlükteki 110 ve mağazalardaki 150 kullanıcı için Bulutofis lisanslarını ve mevcut Exchange 2016 sisteminden e-posta taşımasını kapsayan teklifimizi bulabilirsiniz. Teklifte iki opsiyon yer alıyor ve ikisinde de lisans birim fiyatları 3 yıl boyunca sabit kalıyor. Genel müdürlük için Opsiyon 1'de Bulutofis Standart, Opsiyon 2'de ise gelişmiş güvenlik ve e-posta arşivleme içeren Bulutofis Plus öneriyoruz.
>
> Sonraki adımlar:
> - **Teknik görüşme:** Kapsamı ve taşıma eforunu netleştirmek için önümüzdeki iki hafta içinde BT ekibinizle bir görüşme yapmak istiyoruz. Size uygun iki üç zaman aralığını paylaşabilir misiniz?
> - **Opsiyon tercihi:** Bu görüşmede e-posta saklama gereksinimlerinizi de ele alıp Opsiyon 1 ile Opsiyon 2 arasındaki tercihi birlikte netleştirebiliriz.
> - **Karar ve takvim:** Teklifimiz 27.10.2026 tarihine kadar geçerlidir. Bütçe döneminiz kasımda olduğundan gerekirse o döneme güncellenmiş bir teklif iletebiliriz. Karar sonrasında taşımayı, aralıktaki mağaza yoğunluğunu dikkate alarak Ocak 2027'de yapacak şekilde planlayacağız.
>
> Sorularınız için her zaman ulaşabilirsiniz.
>
> Saygılarımızla,
> [Ad Soyad]
> Kıyı Bulut Çözümleri A.Ş.

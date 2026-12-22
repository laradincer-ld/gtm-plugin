# Faz 4 bitiş testi: discovery → business case → ortak iş planı (22.12.2026)

**Ölçüt:** "Discovery'den business case'e, oradan ortak iş planına akan zincir çalışıyor."
**Sonuç:** Çalışıyor. İkinci tur, ayrı bir puanlayıcıyla 9/10. Bütün rakamlar girdilerden yeniden hesaplandı, hepsi tuttu.

Hayali müşteri: Meltem Kozmetik. Hayali satıcı: Karayel Bulut. Üç adım, üç ayrı tarih: 13 Ocak, 27 Ocak, 2 Mart 2027. Her adım bir öncekinin çıktısını kullandı.

## Zincirden geçen ana rakamlar

| Kalem | Discovery | Business case | Ortak plan |
| --- | --- | --- | --- |
| Barındırma faturası | 210.000 TL/ay, beyan | doğrulanmış (Aralık 2026 faturası) | G2'nin başlangıcı, doğrulanmış |
| Kasım 2026 kesintisi | 3 saat, beyan | doğrulanmış (olay raporu) | G1'in başlangıcı, doğrulanmış |
| Kampanya cirosu | 1,2 milyon TL/saat, tahmin | tahmin; önlenen kesinti de tahmin | plana girmedi |
| 36 aylık sonuç | - | temkinli -662.400 TL (geri ödeme yok), beklenen +2.109.600 TL (21. ay) | iç sayfa: 12 aylık sözleşmede geri ödeme yok |

## İlk turda çıkan ve düzeltilen devir sorunları

1. 36 aylık hesap 12 aylık sözleşmeyle karşılaştırılmıyordu. `first_term_months` ilk dönemin sonundaki durumu verir.
2. "Müşteri söyledi" ile "tahmin" karışıyordu ve temkinli sonucu tersine çeviriyordu. Üç skill aynı üç durumu kullanır; birleşik fayda en zayıf girdisinin durumunu alır.
3. Düzeltilmesi gereken sözler ("garanti ederiz") ve açık sorular kayboluyordu. `acik-konular.md` üç adımda da taşınır.
4. Yılda bir olan olay aylara yayılıyordu. `yearly` ve `first_month` olayı kendi ayına koyar; geri ödeme ayı artıya geçip orada kalınan aydır.
5. Business case'in saydığı bir tasarruf planda sahipsiz kalıyordu. İç sayfa her varsayımın nereye gittiğini yazar.

## Kalanlar (kurala eklendi, yeniden çalıştırılmadı)

- Ana faydayı küçültecek ihtimal (kaçan siparişlerin geri gelmesi) yönetici özetinde yer alır.
- Müşterinin beklediği ama fiyata girmeyen iş özetin içinde söylenir.
- İç soru numaraları müşteri dosyasına girmez; veri dosyası yanıtta "iç" diye ayrılır.

Çıktılar: `ilk-tur/`, `ikinci-tur/`. Girdiler: `girdi/`.

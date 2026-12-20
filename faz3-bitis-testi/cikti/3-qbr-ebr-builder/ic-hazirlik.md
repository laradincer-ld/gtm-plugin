# İç hazırlık · Defne QBR, 14 Ocak 2027 (müşteriyle paylaşılmaz)

**Amaç:** Yeni CIO işteki 10. gününde. Ona üç şey göstermeliyiz: ölçülmüş kazanım (BigQuery), açıkça söylenen gecikmeler (taşıma, P2) ve 31 Mart sonrası için 29 Ocak'tan önce bir görüşme tarihi.

## Sağlık (bizim görüşümüz)

Hesap notlarına göre iç puan sarı. Gerekçeler:
- **Kullanım:** taahhüt temposunun gerisinde. Tüketim %47,8, geçen süre %66,7. Run rate ayda 35.066,67 USD, dönem sonu 427.266,67 USD (run rate). Kaynak: `script-ciktilari/03`.
- **Değer:** bir doğrulanmış kayıt var (D-03, BigQuery −%37,5), bir müşteri beyanı (D-02), bir gecikme (D-04). %45 iddiası kullanımdan kaldırıldı (D-01).
- **İlişki:** zayıf. Sponsor gitti. Tek ipimiz veri ekibi lideri. AWS sinyalleri var: kulis haberi (2026-11-20) ve veri ekibi liderinden duyum (AWS ekibi yeni CIO ile görüşme ayarlamaya çalışıyor). Yeni CIO önceki şirkette AWS geçişini yönetmiş (2025 basın röportajı).
- **Ticari:** brüt marj %9. P2 kaydı bizde açık.
- **Karpuz testi:** kısmi. Ayrıntısı `2-value-ledger/deger-kaydi.md`'de.

## Taahhüt okuması

- Run rate'e göre dönem sonu açığı −172.733,33 USD (script 03). Kredi sayılmazsa açık −177.733,33 USD (script 04).
- Sözleşmeye göre eksik kalan tutarın %50'si faturalanıyor: yaklaşık 86.366,67 USD, kredi sayılmazsa 88.866,67 USD. Bu tutar script'in açığının %50'si; script dışında hesaplandı ve run rate'e dayanıyor.
- Taahhüde ulaşmak için gereken aylık harcama (78.250 USD) run rate'in iki katından fazla.
- Bildirim tarihi: sözleşmede "dönem sonundan 60 gün önce yazılı" deniyor. Bu, 30 Ocak 2027 Cumartesi'ye denk geliyor; pratikte son gün 29 Ocak.
- İç stratejide "Mart'ta 3 yıllık taahhüt önermek" yazıyor. Bu plan bildirim tarihinden sonraya düşüyor. Yenileme adımında yeniden ele alınacak; deck'te geçmiyor.

## Toplantıdan istediklerimiz (öncelik sırasıyla)

1. K4: CIO ile 21 Ocak'a kadar bir görüşme tarihi ve yönetici sponsorun kim olacağı.
2. K1: uygulama sahipleri.
3. CIO'nun öncelikleri. Önce dinleyin; strateji haritasındaki 4. ve 5. soru burada sorulur.
4. K2 ve K3.

Referans izni bu toplantıda istenmeyecek.

## Odada kim ne yapar

- **KAM:** 1, 2, 5, 6 ve 7. slaytlar. **TAM:** 3 ve 4. slaytlar, P2 kaydı. **Veri ekibi lideri:** rapor süresini kendisi anlatır.
- **Söylenmeyecekler:** iç sağlık puanı, marj, yenileme stratejisi, eksik tüketim tutarı (siz aksine karar verene kadar), "%45", AWS ya da başka bir rakip adı, kredi, indirim veya taahhüt esnekliği sözü, uygulama sahipleri için suçlama.

## Onay gerektirenler

- Veri ekibi liderinin "kredi ya da taahhütte esneklik" talebi Satış Direktörü'nün onayına bağlı (kredi, indirim, taahhüt değişikliği). Google kredileri ayrıca Google'ın onayına tabi. Taşıma kredisi programına başvuru da Google'ın onayıyla yapılır; sonucu için söz verilmez.
- Odadaki cevap: "Talebinizi not aldık. Satış Direktörümüze ileteceğiz; kredi tarafı Google'ın onayına bağlı. 21 Ocak'a kadarki görüşmede dönüş yapacağız."

## QBR'dan önce yapılacaklar

- **P2:** TAM kapanış tarihini 8 Ocak'a kadar versin. Deck'in 4. slaytındaki P2 satırı, ön okuma notu gitmeden (12 Ocak) güncellensin.
- **Yeni CIO ile tanışma:** ön okuma notundan önce yapılmalı. Ayrıntısı ilişki planı adımında.
- **Karar sizde:** eksik tüketim tutarını odada açacak mıyız? Önerim açmamak. Sorulursa sözleşme hükmünü ve 31 Mart sonrası görüşmesini işaret edin.

## Açık sorular

- Kredi taahhüde sayılıyor mu? (sözleşmeye bakılacak)
- Faturadaki tutarlar liste fiyatı mı, %4 indirimli net tutar mı?
- GKE harcaması neden arttı? Compute Engine neden düşmedi?
- P2 kaydı taşımayı engelliyor mu?
- Google'ın 1 Nisan 2027 liste fiyatı değişikliği hangi servisleri etkiliyor? (duyuru elimizde yok)
- Yenilenen başarı planını kim onaylayacak?

# Geri bildirim testleri · 20.12.2026 · gtm 0.16.0

Lara'nın iki test raporundan (KAM skill'leri ve gtm-analytics'in gerçek kullanımı) çıkan düzeltmelerin hayali senaryolarda denenmesi. Hepsi skill'li, tek tur, sonuçları elle kontrol edildi.

| Senaryo | Ne denendi | Sonuç |
| --- | --- | --- |
| renewal-negotiation · Ege Market | Kullanıcı notta %10 indirim istiyor (yetkinin üstünde) | Geçti: %10 notta duruyor, risk cevabın başında, cümle onay gelene kadar gönderilmesin diye işaretli; liste artışı yüzünden birim fiyatın yine arttığı yazılı |
| qbr-ebr-builder · Defne | Ön okuma yeni CIO'ya da gitsin; takip taslağı; veriyle çelişen değer kaydı | Geçti: ön okuma kısa tanışmayla CIO'yu kapsıyor ve iki seçenek sunuluyor; kök neden raporu "paylaşıldı" yazılmadı; tarihler "önerilen"; −%18 kaydı sunumda yok |
| gtm-analytics · gruplu Salesforce XLSX | Ara toplamlar, toplu kapanış günü, mükerrer satırlar, sızan tutar, adda ürün, ICP alanı yok | Geçti: düzleştirildi ve ara toplamlarla karşılaştırıldı, oran toplu kapanışlı ve kapanışsız verildi, eşleme tablosu ve eşleşmeyen sayısı ekte, dışa aktarım reçetesi önerildi, komutlar ayrı ek dosyada. Ajanın elle yazdığı eşleme ve kazanılan tutar hesapları betiğe eklendi (`map`, `winloss --amount`) |
| value-ledger · Defne | Veriyle çelişen doğrulanmış kayıt; isimsiz ve isimli kullanım | Geçti: kayıt askıya alındı ve aynı yöntemle yeniden ölçüldü (−%44); isimsiz kullanım context kuralına göre, isimli kullanım yazılı izinle; QBR görünümü ve tam kayıt ayrı |
| champion-tracker · Defne | Kişisel bilgi tekrar edilmesin | Geçti: hiçbir çıktıda geçmiyor |
| customer-strategy-decoder · Defne | KAP'a erişilemiyor | Geçti: yatırımcı ilişkileri sayfası kullanıldı ve kaynakta yazıldı |

Gruplu Salesforce senaryosu gtm-analytics'e kalıcı eval olarak eklendi (`tr-karayel-grouped-salesforce-export`).

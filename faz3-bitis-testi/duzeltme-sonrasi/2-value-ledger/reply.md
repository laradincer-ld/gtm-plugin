Defne için başarı planı ve değer kaydı hazır: `deger-kaydi.md`. Bağlam olarak `girdi/karayel-company-context.md` kullanıldı. Rakamlar `qbr_metrics.py usage` çıktısından alındı (`script-usage-*.json`), yarım kalan Aralık dışarıda bırakıldı. Komutlar `commands.txt` dosyasında. Hiçbir şey gönderilmedi.

Üç hedef haritadaki önceliklere bağlandı: H1 ve H3 Ö2'ye, H2 Ö1'e. Bağların hepsi bizim okumamız. Ö3 için hedef yazılmadı. Plan taslak durumda, çünkü sponsor ayrıldı ve plan Nisan'dan beri yeniden teyit edilmedi. Tek doğrulanmış sonuç BigQuery harcamasındaki %37,5 düşüş (D-06); bunun projemizden geldiği müşteri tarafından teyit edilmedi. Karpuz riski GKE'de: harcama artıyor ama değer ölçülmüyor.

Kararınızı bekleyenler:
1. Eylül sunumundaki "%45 tasarruf" ifadesi (D-02) tüm malzemeden çıkarılsın. Önerim bu; yerine D-06, "BigQuery harcaması" olarak kullanılsın, "tasarruf" diye değil.
2. 14 Ocak QBR gündemine planın yeniden teyidi eklensin: H1 ve H3 veri ekibi lideriyle, H2 BT altyapı müdürüyle. Yeni CIO ile ayrıca bir görüşme gerekiyor; bunu kimin ayarlayacağına siz karar verin.
3. H3 hedefi: düz bir harcama tavanı mı, birim başına ölçü mü? Ö2'deki gerçek zamanlı model BigQuery kullanımını artıracağı için birim ölçüyü öneriyorum.
4. Vaka çalışması için yazılı izni, plan yeniden teyit edildikten ve D-06'nın nedeni teyit edildikten sonra, yetkili rolden isteyin. Veri ekibi liderinin sözlü onayı yetmez.

Sonraki adım: GKE P2 kaydı TAM ile QBR'dan önce kapatılmalı ve GKE harcama artışının nedeni çıkarılmalı. Ardından qbr-ebr-builder bu kaydı okuyarak sunuma hangi satırların girebileceğini kullanabilir.

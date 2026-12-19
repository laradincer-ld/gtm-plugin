# Finans SOC kadansı · Q3 2026 · adımlar ve sonuç dosyasının açıklaması

> HAYALİ ŞİRKETLER VE KİŞİLER. Test için yazılmıştır.

- Hedef: finans sektöründe 300-3.000 çalışanlı kurumlar; 61 hesap, 184 kişi (BT Güvenlik Müdürü, CISO, BT Müdürü).
- Başlangıç: 6 Temmuz 2026 Pazartesi. Kadansı iki BDR yürüttü.
- Sonuç dosyası: `nirengi-kadans-q3-sonuclari.csv`. Sütunlar:
  - `gonderilen`: e-postada gönderilen; LinkedIn bağlantı isteğinde gönderilen istek; LinkedIn mesajında gönderilen mesaj; telefonda aranan kişi sayısı.
  - `teslim`: e-postada gönderilen eksi bounce; LinkedIn bağlantı isteğinde kabul edilen; LinkedIn mesajında gönderilen; telefonda ulaşılan kişi.
  - `acilan`: e-posta aracının açılma sayısı (yalnızca e-posta).
  - `yanit_toplam` = olumlu + olumsuz + ret + yonlendirme. Telefonda yanıt, ulaşılan kişiyle yapılan ve sonucu kaydedilen görüşmedir.
  - `toplanti`: o adıma verilen yanıtla alınan toplantı.
- Araç notu: 5. adımdan önce e-posta aracı değişti. 5. adım yeni araçta ayrı bir kampanya olarak, kadansın başlangıç listesi yüklenerek gönderildi; 6-8. adımlar eski akışla devam etti.

## Adımlar

**1. adım · e-posta · A/B testi (kişilerin yarısına A, yarısına B)**
- A · Konu: "Türkiye'nin en hızlı SOC'u"
  > Merhaba {Ad} Bey/Hanım, Nirengi olarak Türkiye'nin en hızlı SOC'unu işletiyoruz; tehditleri siz fark etmeden durduruyoruz. 7/24 izleme ve tehdit avcılığı hizmetimizi 20 dakikalık bir görüşmede anlatmak isterim. Bu hafta uygun olduğunuz bir saat var mı?
- B · Konu: "{Kurum} için SOC sorusu"
  > Merhaba {Ad} Bey/Hanım, {kanca: yeni atama / SOC ilanı / BDDK denetim takvimi}. Gece gelen alarmları bugün kim karşılıyor, sabaha mı kalıyor? Bankacılıkta 7/24 izleme ve tehdit avcılığı yapan bir ekibiz; nasıl çalıştığımızı 20 dakikada anlatabilirim.

**2. adım · LinkedIn bağlantı isteği · notsuz**

**3. adım · e-posta**
- Konu: "Önceki e-postam"
  > Merhaba {Ad} Bey/Hanım, önceki e-postama dönüş yapabildiniz mi? Kısa bir görüşme için uygun zamanınızı bekliyorum.

**4. adım · telefon**
- Giriş: "Nirengi'den arıyorum, geçen hafta 7/24 SOC hizmetimizle ilgili yazmıştım." Keşif sorusu: "Alarmları mesai dışında kim izliyor?"

**5. adım · e-posta · kanıt**
- Konu: "Tespit süresi: 45 dakikadan 12 dakikaya"
  > Merhaba {Ad} Bey/Hanım, bir katılım bankasında SOC hizmetimizle ortalama tespit süresini 45 dakikadan 12 dakikaya indirdik. Sizin ekibinizde bu süre ne kadar? Kısa bir görüşmede nasıl yaptığımızı gösterebilirim.

**6. adım · LinkedIn mesajı (yalnızca bağlantıyı kabul edenlere)**
  > {Ad} Bey/Hanım, bağlantı için teşekkürler. Mesai dışı alarm takibi konusunda kısa bir fikir alışverişine açık olur musunuz?

**7. adım · e-posta · kapanış**
- Konu: "Son e-postam"
  > Merhaba {Ad} Bey/Hanım, birkaç kez yazdım ama dönüş alamadım. Anlaşılan siber güvenlik şu an önceliğiniz değil. Bir saldırı yaşarsanız bizi arayabilirsiniz.

**8. adım · telefon · son deneme**
- Giriş: "Son kez arıyorum; konu sizin için uygun değilse kapatacağım."

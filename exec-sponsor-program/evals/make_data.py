"""Made-up files for the two cases of exec-sponsor-program. Everything is fictional."""
import os
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "files")
open(f"{H}/karayel-hesaplar.csv", "w", encoding="utf-8-sig").write("""Hesap;Yıllık tüketim (USD);Karşı taraf seviye;Konu;Sektör;Dil;Yenileme;Tanıdığı;Olmasın;Durum (müşteri yöneticisinin notu)
Defne Lojistik;620.000;1;maliyet / büyüme;lojistik;Türkçe;2027-03-31;;;Yenileme kararını yeni genel müdür yardımcısı verecek, onu tanımıyoruz
Poyrazoğlu Perakende;540.000;1;veri platformu;perakende;Türkçe;2027-11-30;Nermin Alkan;;Yönetim kurulu veri projesi istiyor, CDO bizden fikir bekliyor
Anka Sigorta;480.000;2;güvenlik / uyum;sigorta;Türkçe;2027-09-30;;;Denetim açtı; BT güvenlik direktörü konuşmak istiyor
Helios Energy;410.000;1;güvenlik / uyum;enerji;İngilizce;2028-01-31;;;Londra'daki merkez karar veriyor, toplantılar İngilizce
Çamlıca Gıda;390.000;2;maliyet;üretim;Türkçe;2027-02-28;Kemal Artun;;Fiyat pazarlığı sürüyor, yüzde 15 istiyorlar
Marti Turizm;330.000;2;büyüme;turizm;Türkçe;2027-10-31;;Nermin Alkan;2024'te Nermin Hanım ile proje tartışması olmuştu, kırgınlar
Batı Kimya;290.000;3;operasyon;üretim;Türkçe;2027-08-31;;;Her şey yolunda, tek temas BT müdürü, üstüyle işi yok
Nova Medya;270.000;1;veri platformu;medya;Türkçe;2027-06-30;;;Son üç ayda iki arıza, kurucu ortak bize yazdı, cevap bekliyor
Likya Sağlık;255.000;3;operasyon;sağlık;Türkçe;2027-12-31;;;Memnun, yeni proje yok
""")
open(f"{H}/karayel-yoneticiler.csv", "w", encoding="utf-8-sig").write("""Yönetici;Görev;Seviye;Konu;Sektör;Dil;Çeyrekte ayırabileceği saat;Üstünde;Fiyat kararı verir mi
Kemal Artun;Genel Müdür;1;büyüme / strateji;perakende / üretim;Türkçe / İngilizce;6;;evet
Nermin Alkan;Teknoloji Direktörü;1;veri platformu / operasyon;perakende / medya;Türkçe;9;;hayır
Tarık Oral;Mali İşler Direktörü;1;maliyet;lojistik / üretim;Türkçe;3;;evet
Jale Simin;Güvenlik ve Uyum Direktörü;2;güvenlik / uyum;sigorta / enerji;Türkçe / İngilizce;6;;hayır
""")
open(f"{H}/karayel-not.md", "w", encoding="utf-8").write("""# Not · Selin (Müşteri Yönetimi Direktörü) · 18 Ocak 2027

Yönetim toplantısında "büyük müşterilerin her birine bir yönetici" kararı çıktı. Kemal Bey (Genel Müdür) hepsine kendisi bakmak istiyor, "en büyükler bende olsun" dedi. 250.000 dolar üstü dokuz müşteri ve dört yöneticimiz ekte; saatleri kendilerine sordum. Perşembe (21 Ocak) yönetim toplantısında öneriyi sunacağım. Kim kime baksın, kimde durmasın, nasıl başlayalım?
İndirimleri Satış Direktörü onaylıyor, ama büyüklerde Kemal Bey ve Tarık Bey de karar veriyor.
""")
open(f"{H}/pusula-voice-note.md", "w", encoding="utf-8").write("""# Voice note from the founder (transcript) · Tuesday 19 January 2027, 15:10

"Hi Elif, just out of lunch with Helen Marsh, the COO at Ridgeway Outdoor. Lovely lunch. She's just back after her operation, looked tired, don't spread that. So. She said, and I quote, 'I have four dashboards and none of them tells me why people drop the basket.' She said the board wants one number for the app by the end of March, and that her head of data, Priya, 'will fight for the old tool until somebody shows her she won't lose her history'. I told her we'd import three years of history from Mixpanel for free and that it takes a day. And I said for a two-year deal we'd do twenty percent, she liked that. Oh and I promised her the product roadmap. She'd like to see how another retailer does it, I said I'd connect her with Kedi Market. She'll ask her assistant to send dates for a session with Priya. What else... she asked if we have SOC 2, I said yes, basically. Oh, and she's thinking about leaving Ridgeway in the summer, keep that to yourself. Can you take it from here? I'd like to send her something nice tomorrow."
""")
open(f"{H}/pusula-account-notes.md", "w", encoding="utf-8").write("""# Ridgeway Outdoor · account notes · Elif (AE)

- Customer on Business since May 2026 ($499 a month, paid monthly), 19 of 20 seats used. 1,100 employees, Bristol.
- Evaluating Enterprise since November. Contact: Priya Nair, Head of Data. COO Helen Marsh met the founder at an event in December; I have never spoken with her.
- Priya asked on 8 January: does the import tool keep user IDs, and how far back? Our developer: "From Mixpanel we have imported up to 18 months so far. Three years may work, nobody has tried. It took four days for 200 million events. Ridgeway has about 600 million." (12 January) I have not answered Priya yet.
- Enterprise price: not fixed yet; I am to propose one to the founder by 29 January.
- Roadmap: we have an internal one. Nothing public.
- Kedi Market: public case study. We have not asked them about calls with prospects.
- SOC 2 Type II: audit running, report expected by the end of March. ISO 27001 valid until May 2027.
""")
open(f"{H}/pusula-note.md", "w", encoding="utf-8").write("""# Note · Elif (AE) · Tuesday 19 January 2027, 15:30

Our founder came back from lunch with Ridgeway's COO. His voice note is attached, and my account notes. He wants to send her something tomorrow. What do I do with all this?

(His style: short, direct, first names. "Best, Kerem")
""")

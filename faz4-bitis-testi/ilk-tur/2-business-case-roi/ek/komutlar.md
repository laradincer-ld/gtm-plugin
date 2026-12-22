# Hesabı yeniden çalıştırma

Komutlar business-case-roi skill'inin klasöründen çalışır; girdi dosyaları bu `ek` klasöründedir.

| Komut | Ne verir |
| --- | --- |
| `python3 scripts/roi_model.py model-ana.json` | Özetteki üç durum, TCO, duyarlılık |
| `python3 scripts/roi_model.py model-danisman-surer.json` | Danışmanlık bitmezse sonuç |
| `python3 scripts/roi_model.py model-danisman-belgeli.json` | Danışman ücreti ve bitişi belgelenirse sonuç |
| `python3 scripts/roi_model.py compare karsilastirma.json` | USD ve TL ayrı, eşit olduğu kur |

`karsilastirma.json` dört parçayı okur: `bugunku-duzen-try.json`, `bulut-usd.json`, `bulut-try.json`, `bulut-try-danisman-surer.json`.

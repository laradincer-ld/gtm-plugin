# Hesabı yeniden çalıştırma

Girdiler bu dosyanın yanındaki JSON dosyalarında. Komutlar business-case-roi becerisinin kök dizininden, JSON dosyaları o dizine kopyalanarak çalışır.

```
python3 scripts/roi_model.py model.json
python3 scripts/roi_model.py model-danisman-kalirsa.json
python3 scripts/roi_model.py compare kur-karsilastirma.json
```

- `model.json`: özetteki hesap. Danışman ücreti Temmuz 2027'de (5. ay) biter.
- `model-danisman-kalirsa.json`: aynı hesap, danışman ücreti sürer.
- `kur-karsilastirma.json`: nakit gider ve denge kuru; `kur-` ile başlayan dört dosyayı okur.

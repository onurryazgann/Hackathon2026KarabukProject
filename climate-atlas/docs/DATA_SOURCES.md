# Veri kaynakları ve durum

| Katman | Kaynak | Birim/çözünürlük | CP0 durumu |
|---|---|---|---|
| İl seçimi | [geoBoundaries TUR ADM1](https://www.geoboundaries.org/api/current/gbOpen/TUR/ADM1/) / [ham sadeleştirilmiş GeoJSON](https://github.com/wmgeolab/geoBoundaries/blob/main/releaseData/gbOpen/TUR/ADM1/geoBoundaries-TUR-ADM1_simplified.geojson) | İl geometrisi; dosya metaverisi CC BY-SA 2.0, OSM, 2021 | GitHub ham dosyasından indirildi; 81 benzersiz il doğrulandı. Dağıtılan sürüm ayrıca ~0,008 derece toleransla sadeleştirildi; yalnızca seçim geometrisi. |
| Gündüz yüzey sıcaklığı | [MOD11A2 V6.1](https://planetarycomputer.microsoft.com/api/stac/v1/collections/modis-11A2-061) | Kelvin, 0.02 ölçek, ~1 km, 8 gün | İzmir 2000/2024 yaz penceresi, 11'er sahne doğrulandı; ortak hücre hesabı bekliyor |
| Bitki örtüsü | [MOD13Q1 V6.1](https://planetarycomputer.microsoft.com/api/stac/v1/collections/modis-13Q1-061) | NDVI ×0.0001, ~250 m, 16 gün | 2000/2024 tek nokta erişimi (kalite 1/0); mevsimsel alan özeti bekliyor |
| Yapılaşma | [GHSL GHS-BUILT-S R2023A](https://human-settlement.emergency.copernicus.eu/ghs_buS2023.php) | hücre başına yapılaşmış m², 100 m dönemsel | Doğrudan veri erişimi henüz kanıtlanmadı; 2000/2020 epokları 2000/2024 uydu yazlarıyla eşzamanlı sayılmaz |
| Yıllık yağış | [CHIRPS v3](https://www.chc.ucsb.edu/data/chirps3) | mm/yıl, 0.05° | Katalog ve yıllık dosya formatı doğrulandı; hücre ölçümü bekliyor |

Katalog varlığı veri indirme veya kent ölçümü kanıtı sayılmaz. GHSL dönemlerinin gözlem/interpolasyon ayrımı, CHIRPS preliminary/final ve tüm lisanslar üretimden önce ayrıca kaydedilecek.

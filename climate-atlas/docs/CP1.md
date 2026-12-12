# CP1 — 81 il seçimi ve dürüst durum ekranı

- `web/`: React + TypeScript + Vite + Leaflet; harita, şehir, analiz ve çözüm özellikleri ayrıldı.
- geoBoundaries gbOpen TUR ADM1 sadeleştirilmiş GeoJSON'u doğrudan GitHub ham dosyasından alındı; `pipeline/process/simplify_boundaries.py` ile seçim amaçlı daha da sadeleştirildi. `data/boundaries/tur_adm1.geojson` 81 özellik içeriyor. Aynı dosya `web/public/data/` altında servis edilir (~218 KB). Kaynak dosyanın topolojisi sadeleştirme sonrası garanti edilmediği için bu geometri ölçüm alanı olarak kullanılmaz.
- İl poligonu **yalnızca seçim** içindir. Haritada renkler veri hazırlık durumudur. İzmir sabit pilot dikdörtgeni ayrı kesikli sınırdır.
- İzmir paneli CP0 ön sıcaklık sayısını, 88 günlük karşılaştırma penceresini, QA ve ortak hücre eksikliğini açıklar. Ankara/Konya/Karabük ve diğer iller için sayı yok; “analiz hazırlanıyor” görünür.
- YZ ve çözüm ekranları kapsamı anlatır, gerçek çıktı veya konum önerisi uydurmaz.

## Doğrulama

`python pipeline/validate/cp1.py` 81 il ve pilot adlarını, kopya veri özetini kontrol eder. `cd web && npm install && npm run build` üretim derlemesi. Geliştirme sırasında ağdaki npm erişimi başarısız olduğu için 17 özgün npm paket tarball'ı yerel olarak açılıp Vite CLI ile derleme yapıldı; `web/node_modules` dağıtılmaz.

## Kalan risk

Yerel Chrome headless ekranında 81 SVG il çizimi ve İzmir paneli doğrulandı (`docs/cp1-screen.webp`); başka tarayıcıda etkileşim testi bekliyor. Yerel veri uçları 200 yanıtı verdi. CP2: dört pilotun ortak hücreli mevsimsel verisi, NDVI/GHSL/CHIRPS gerçek erişimi ve kaynak lisansları. CP3: gerçek kümeleme. Harita kararı bu ölçümlerden önce ısı haritası olarak okunmamalı.

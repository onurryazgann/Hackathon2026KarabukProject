# KentNefes Atlası

Gençlik 2053 Hackathonu - yapay zekâ ile sürdürülebilir gelecek. **CP1 çalışan il haritası** ve CP0 İzmir ön ölçümü var. Diğer göstergeler ve YZ modeli henüz hazırlanıyor; `data/processed/izmir_cp0_seasonal.json` son ürün verisi değildir.

**Ürün amacı:** Türkiye'deki seçilebilir şehirlerin sabit kentsel pilot alanlarında yüzey sıcaklığı, bitki örtüsü, yapılaşma ve yağışı şeffaf biçimde incelemek; hücre bazlı YZ ile dikkat gerektiren alan tiplerini bulup gerekçeli yeşillendirme, gölge ve yağmur suyu seçenekleri sunmak. Bir şehirde mutlaka sıcaklık artışı bulacağımızı varsaymıyoruz. Tarihsel farkın işareti ne olursa olsun veriyi aynen gösteririz; müdahale önceliğini güncel sıcak alan ve düşük bitki örtüsü gibi açık ölçütlerle kurarız.

## CP0

İzmir için sabit WGS84 pilot dikdörtgende Terra MOD11A2 gündüz kara yüzey sıcaklığının **2000 ve 2024 yazında 11'er kompoziti (1 Haziran–27 Ağustos)** Planetary Computer STAC ve zonal statistics API ile sorgulandı. Sonuçlar ve sınırlılık: [docs/CP0.md](docs/CP0.md). Ağ erişimi olan makinede `python pipeline/fetch/pc_modis_cp0.py`; yerel kayıt aritmetiği için `python pipeline/validate/cp0.py`.

MOD13Q1 NDVI iki yaz sahnesinde **tek hücrede** ayrıca erişildi (2000 kalite 1/marjinal, 2024 kalite 0/iyi). NDVI henüz arayüz verisi sayılmaz. geoBoundaries il GeoJSON'u daha sonra GitHub ham dosyası üzerinden indirildi ve **81 il** doğrulandı.

## CP1 web uygulaması

`cd web && npm install && npm run dev` ile açılır. Harita 81 il seçimini, İzmir'in CP0 ön ölçümünü ve verisiz illerde açık hazırlık durumunu gösterir. YZ ve çözümler ekranları hedef yöntemi açıklar; eğitilmemiş model çıktısı veya etki tahmini göstermez. [CP1 doğrulaması](docs/CP1.md) ve [jüri anlatısı](docs/PRESENTATION.md).

Yerel veri kontrolü: `python pipeline/validate/cp0.py` ve `python pipeline/validate/cp1.py`. Üretim derlemesi: `cd web && npm run build`.

## Checkpoint planı

| CP | Çıktı | Kabul kapısı |
|---|---|---|
| 0 | Veri erişimi, İzmir ön ölçümü, yöntem ve kaynak | En az bir gerçek iki dönem gözlemi; kalite ve eksik veri açık |
| 1 | React/TS/Vite/Leaflet, il seçimi, yan panel | Harita açılır; analizsiz il açık durum gösterir |
| 2 | Dört pilotun aynı mevsim, eşleşmiş alan hücreleri; grafikler | Kaynak, tarih, çözünürlük, QA ve boş değer doğrulanır |
| 3 | Hücre bazlı kümeleme ve açıklaması | Girdi, ölçekleme, model, küme stabilitesi, harita alanları |
| 4 | Çözüm ve senaryo ekranı | Karar kuralları modelden ayrı, nedensel vaat yok |
| 5 | README, atıf, sunum ve 60 sn video, GitHub ve son yükleme | 13 Aralık 13.00 öncesi teslim tamponu |

Her CP sonunda çalışan ekran, doğrulama ve risk birlikte gözden geçirilir. CP1 için EkineraGo'nun il seçimi/yan panel etkileşimi ile `weather-app` deposunun özellik katmanları ve checkpoint disiplini incelenir; kod kopyalanmaz.

Yüzey sıcaklığı hava sıcaklığı değildir. NDVI ağaç oranı değildir. Yağış tek başına su kıtlığı değildir. Pilot sınır hiçbir zaman il sınırından türetilmez.

**Bilimsel karar kapısı:** 2000/2024 farkını yönlü bir iklim iddiası olarak sunmadan önce iki yılda aynı hücre maskesi, yeterli yaz gözlemi ve veri kapsamı doğrulanır. Sonuç artış, azalış veya belirsizlik olabilir. Bunların hiçbiri güncel alan tiplerini ve çözüm senaryolarını araştırmayı tek başına geçersiz kılmaz.

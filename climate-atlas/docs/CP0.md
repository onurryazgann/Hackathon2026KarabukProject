# CP0 — İzmir 2000 / 2024 yaz ön ölçümü

**Durum:** Gerçek 22 Terra MOD11A2 sahnesi hesaplandı. Tam eşleşmiş hücre analizi ve diğer üç göstergenin mevsimsel/epok hesapları henüz yok. Aşağıdaki sonuç uygulamanın kesin iklim eğilimi olarak gösterilemez.

Sabit pilot alan WGS84 dikdörtgeni: `26.99–27.21°E, 38.36–38.50°N`. İl sınırından bağımsız ve iki yılda aynıdır. Kaynak çözünürlüğü yaklaşık **1 km**. 2000 ve 2024 artık yılları olduğundan aynı 8 günlük kompozit başlangıçları seçilebildi: yılın 153–233. günleri, **1 Haziran–27 Ağustos**, 11 sahne × 8 gün = **88 gün**. 28–31 Ağustos iki yılda da dışarıda; bunu tam 92 günlük yaz diye etiketlemiyoruz.

| Terra MOD11A2 | Kompozit | Kalite sonrası sahne-hücre gözlemi | Ortalama gündüz kara yüzey sıcaklığı |
|---|---:|---:|---:|
| 2000 yaz penceresi | 11 | 2.936 | 40,56 °C |
| 2024 yaz penceresi | 11 | 2.960 | 38,78 °C |

Gözlenen fark **−1,78 °C**. Bu sayı yüzey sıcaklığı gözlemlerinin farkıdır; hava sıcaklığı, tekdüze iklim eğilimi veya kentleşmenin nedensel etkisi değildir. Sahne başına geçerli alan 2000'de 231–342, 2024'te 252–312 / 570 aday hücre arasında değişti. Ortak hücre maskesi henüz kurulmadı; açık gökyüzüne bağlı veri kaybı yılları farklı etkileyebilir.

Kontrol olarak her kompozite eşit ağırlık verildiğinde 2000 **40,71 °C**, 2024 **38,81 °C** çıktı. Dolayısıyla farkın yönü yalnızca geçerli hücre sayısıyla ağırlıklandırma seçiminin sonucu değil. Bu kontrol değişen hücre maskesini, gözlem günlerini veya iki yılın farklı meteorolojik koşullarını çözmez. Sıcaklık artışı gösterme hedefiyle yıl/şehir/filtre seçimi yapılmayacak.

**Hesap:** Her sahnede [Planetary Computer zonal statistics API](https://planetarycomputer.microsoft.com/api/data/v1/docs) ile sabit geometri ve `LST_Day_1km`, `QC_Day` okunur. Üretilmiş LST (`QC % 4 < 2`) ve ortalama hata bayrağı en fazla 2 K (`QC < 128`) kabul edilir; diğerleri sıfır sentineline çevrilip histogram `[0,1,10000,20000]` ile sayımdan çıkarılır. 2000'in ilk Haziran sahnesinde bu yolla 11 uygunsuz sıfır atıldı. Geçerli ham değerler toplamı / geçerli sahne-hücre sayısı, ardından `°C = ham × 0.02 − 273.15`. Ham toplamlar 46.052.567 / 2.936 (2000) ve 46.165.387 / 2.960 (2024). Bu ağırlıklandırma daha çok geçerli hücresi olan sahnelere daha çok ağırlık verir; hücre bazlı ortak maskeyi ve açık gün sayısını ikinci aşamada kontrol edeceğiz. [NASA MOD11 V6.1 kılavuzu](https://lpdaac.usgs.gov/documents/715/MOD11_User_Guide_V61.pdf) bit alanlarını açıklar.

**Kaynak izi:** [STAC MOD11A2 koleksiyonu](https://planetarycomputer.microsoft.com/api/stac/v1/collections/modis-11A2-061), Terra `h20v05`, 2000 ve 2024 yıllarının gün 153, 161, 169, 177, 185, 193, 201, 209, 217, 225, 233 öğeleri. Her tam öğe kimliği, tarih, ham toplam ve geçerli hücre sayısı `data/processed/izmir_cp0_seasonal.json` dosyasındadır. İki STAC araması ve 22 istatistik yanıtı tarayıcıda görüldü. 22 sorgunun tarayıcıda yürütme/görünme toplamı **61,023 s**; tekil istekten sonuca ölçülen sürelerin toplamı **59,534 s** (2000: 28,652 s; 2024: 30,882 s). STAC araması, hazırlık ve yerel yeniden çalıştırma dahil değil. Yerel Python ağ DNS engeli nedeniyle betik burada uçtan uca tekrar çalıştırılamadı; ağ bağlantılı makinede `pipeline/fetch/pc_modis_cp0.py` ile tekrarlanabilir.

**Diğer göstergeler:** MOD13Q1 2000 yazı için STAC'de mevcut; 11–26 Temmuz 2000 tarihli `MOD13Q1.A2000193.h20v05.061.2020051154431` öğesinde `27.03°E,38.40°N` tek noktası ham NDVI 4507, güvenilirlik 1 (**marjinal**) verdi. Aynı noktada 11–26 Temmuz 2024 `MOD13Q1.A2024193.h20v05.061.2024212093256` ham NDVI 3648, güvenilirlik 0 verdi. `×0.0001` sonrası 0,4507 ve 0,3648; bu tek noktalar **pilot alan özeti veya ağaç yüzdesi değildir**. Alan çapında kalite filtreli mevsimsel NDVI henüz hesaplanmadı. GHSL 2000 ve 2020 epoklarıyla, CHIRPS v3 ise 2000/2024 yıllık yağışla ayrı zaman çözünürlüklerinde değerlendirilecek; mevcut ZIP'te bu ölçümler yok.

geoBoundaries TUR ADM1 metaverisi açıldı: kaynak OSM, temsil yılı 2021, dosya metaverisindeki lisans CC BY-SA 2.0. Basitleştirilmiş GeoJSON indirmesi tarayıcıda engellendi; 81 geometrinin yerel dosyası henüz yok.

**CP0 kapısı:** 2000/2024 aynı yaz penceresinde gerçek sıcaklık sahneleri ve kalite hesabı kanıtlandı. Ortak hücre ve dört göstergelik bilimsel karşılaştırma tamamlanmadan sonraki ekranda ön ölçüm etiketi zorunludur.

**Ürün kararı:** Harita, yükseliş varsayımı yerine güncel sıcak alan tiplerini, bitki örtüsü ve yapılaşma ile birlikte inceler. Geçmiş-yakın dönem grafiği yönü ne olursa olsun gösterilir. Öncelik kuralı ve çözüm senaryosu ayrı sunulur; belirli bir yeşillendirmenin kaç derece soğutacağını iddia etmeyiz. CP1/CP2 öncesi ortak hücre maskesi ve birkaç yıllık yaz penceresiyle sağlamlık kontrolü yapılmalı; veri hâlâ yetersizse değişim için sayı yerine "belirsiz" durumu kullanılır.

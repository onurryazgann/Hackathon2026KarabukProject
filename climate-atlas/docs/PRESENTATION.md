# KentNefes Atlası — jüri anlatısı (CP1 taslak)

## Tek cümle

KentNefes Atlası, sabit kentsel pilot alanların kaliteli uydu gözlemlerini karşılaştırıp hücre bazlı yapay zekâ ile dikkat gerektiren alan tiplerini bulmayı ve açık kurallarla gölge, yeşil alan ve yağmur suyu seçeneklerini tartışmayı hedefler.

## Neden 2000, neden 1980 değil?

Terra MODIS MOD11A2 aynı ürün ailesiyle 2000'den başlar. 1980 için aynı ürün ve çözünürlükte karşılaştırma yapılamaz. Landsat 4'ün yüzey sıcaklığı arşivi Ağustos 1982'ye uzanır, fakat farklı algılayıcı ve çözünürlük için ayrı, kalitesi doğrulanmış bir işlem hattı gerekir. ERA5 daha eski hava sıcaklığı sunar; uydu yüzey sıcaklığıyla tek bir seri gibi birleştirilemez. Yılı “ısınma bulmak” için geriye taşımıyoruz.

## CP0 sonucu nasıl söylenir?

“İzmir merkez için tanımladığımız sabit dikdörtgende 2000 ve 2024'ün 1 Haziran–27 Ağustos pencerelerindeki 11'er MODIS kompozitinin kalite filtresinden geçen sahne-hücre gözlemlerinin ön ortalamasını aldık. Sırasıyla 40,56 °C ve 38,78 °C **gündüz kara yüzey sıcaklığı** çıktı. Bu ön fark −1,78 °C; aynı hücreler iki yılda henüz eşleştirilmediği ve yalnızca iki yaz olduğu için iklim eğilimi veya yapılaşmanın etkisi diye yorumlamıyoruz.” Bu sayı hava veya hissedilen sıcaklık değildir.

## YZ ve sürdürülebilirlik savı

1. **Sorun:** Şehir ortalaması mahalleler arasındaki yüzey ve bitki örtüsü farklarını gizleyebilir.
2. **Veri:** Aynı sabit pilot alanlarda yaz LST, NDVI ve dönemsel yapılaşmayı uygun QA ve ortak ızgarayla hücre düzeyinde toplarız.
3. **YZ görevi:** Ölçeklenmiş hücre özelliklerine kümeleme uygular; tiplerin prototipini, hücre sayılarını ve konumlarını gösteririz. Dört şehrin dört ortalamasını kümelemeyiz. CP1'de model **henüz yoktur**.
4. **Karar:** Sıcak yüzey/düşük bitki örtüsü gibi kurallarla saha incelemesine aday yerler öneririz. Kural ve eşikler modelin kendisi gibi sunulmaz. Yaya kullanımı, gerçek ağaç örtüsü, mülkiyet ve altyapı yerinde doğrulanır.
5. **Etki:** Kamusal gölge ve yeşil alan planlama önceliklerini görünür kılmayı amaçlarız. Uygulama sonrası konfor ve su kullanımı ölçülmeden tasarruf veya derece etkisi vaat etmeyiz.

## Gölge gerçekten işe yarar mı?

Evet, dış mekânda güneş ışınımına maruz kalmayı azaltıp insanın ısıl konforunu iyileştirebilir. Middel ve arkadaşlarının kampüste 1.284 kişilik saha çalışmasında gölgede algılanan ısıl duyum güneşe göre ortalama yaklaşık bir **anket basamağı** daha düşüktü; bu **1 °C** demek değildir ve Türkiye'deki her yere aktarılacak sabit etki değildir. Ağaç gölgesi, uydu NDVI'sı ve MODIS yüzey sıcaklığı aynı değişken değildir. Uygulama alanında yerinde ölçüm ve tasarım gerekir.

## Jürinin olası sorularına kısa yanıt

| Soru | Yanıt |
|---|---|
| “2000'den beri sıcaklık düşmüş; proje neden gerekli?” | Tek yaz çifti iklim eğilimi değildir. Tarihsel farkı dürüstçe gösteriyoruz. Güncel kent içi maruziyet ve gölge ihtiyacı ayrıca incelenebilir. |
| “YZ nerede?” | CP3'te şehir ortalamalarına değil, çok sayıda eşlenmiş uydu hücresine kümeleme uygulanacak. Şu an gösterilen CP1 ekranında eğitilmiş model iddiası yok. |
| “Kaç derece serinletecek?” | Nedensel yerel etki çalışması yapmadık; derece vaat etmiyoruz. Gölgenin konfor kanıtını müdahale gerekçesi olarak, yerel sonucu ise ölçülmesi gereken soru olarak gösteriyoruz. |
| “Yağmur suyu ne kadar?” | Yıllık mm, toplama alanı m², akış katsayısı ve depo m³ belirtilmeden sayı vermiyoruz; hesap ancak açık senaryodur. |

## 60 saniyelik video iskeleti

0–8 sn: Şehirde yaz yüzeyleri ve insanların gölge ihtiyacı. 8–22 sn: Türkiye haritası, 81 il seçimi, dört pilot; eksik illerde “analiz hazırlanıyor”. 22–36 sn: İzmir'in ölçülmüş 2000/2024 yaz ön verisi ve sınırlılık etiketi. 36–48 sn: Hücre bazlı YZ hedefi, model henüz eğitilmediyse bunu açık söyle. 48–60 sn: Gölge/yeşil alan ve su senaryosu; kaynak ve birim gösterimi. CP3 tamamlanmadan videoda “YZ modeli çalışıyor” denmeyecek.

## Kaynaklar

- [NASA MOD11A2 ürün sayfası](https://lpdaac.usgs.gov/products/mod11a2v061/)
- [USGS Landsat Collection 2 yüzey sıcaklığı](https://www.usgs.gov/landsat-missions/landsat-collection-2-surface-temperature)
- [ECMWF ERA5](https://www.ecmwf.int/en/forecasts/dataset/ecmwf-reanalysis-v5)
- [Middel ve ark., 2016, saha çalışması](https://doi.org/10.1007/s00484-016-1175-3)

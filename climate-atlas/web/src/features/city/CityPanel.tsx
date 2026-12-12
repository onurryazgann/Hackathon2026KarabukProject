import type {Seasonal} from '../../core/data';
type Props={province:string; data:Seasonal|null};
export default function CityPanel({province,data}:Props){
  const year0=data?.summary.find(s=>s.year===2000),year1=data?.summary.find(s=>s.year===2024);
  return <section className="detail-panel" aria-live="polite">
    <div className="eyebrow">ŞEHİR İNCELEMESİ <span className="status-dot"/> CP1 ÖN VERİ</div>
    <h2>{province}</h2><p className="subtle">{data?'İzmir merkezde sabit pilot dikdörtgen · 2000 ve 2024 yazı':'Bu il için henüz doğrulanmış pilot alan ölçümü yok.'}</p>
    {data&&year0&&year1?<>
      <div className="insight">Bu örnek yaz karşılaştırmasında yüzey sıcaklığı <strong>{Math.abs(data.difference_celsius).toLocaleString('tr-TR',{maximumFractionDigits:2})} °C daha düşük</strong> çıktı. Tek yıllık yazlar iklim eğilimi veya kentleşmenin etkisi değildir.</div>
      <div className="metric-grid"><div className="metric"><small>2000 YAZI</small><strong>{year0.mean_surface_celsius.toFixed(1).replace('.',',')} °C</strong><span>1 Haz–27 Ağu</span></div><div className="metric"><small>2024 YAZI</small><strong>{year1.mean_surface_celsius.toFixed(1).replace('.',',')} °C</strong><span>1 Haz–27 Ağu</span></div></div>
      <div className="bar-chart" aria-label="İki dönemin karşılaştırması"><div><label>2000</label><i style={{width:`${year0.mean_surface_celsius/45*100}%`}}/><b>{year0.mean_surface_celsius.toFixed(1)} °C</b></div><div><label>2024</label><i style={{width:`${year1.mean_surface_celsius/45*100}%`}}/><b>{year1.mean_surface_celsius.toFixed(1)} °C</b></div></div>
      <p className="disclosure"><strong>Ön ölçüm:</strong> MODIS Terra MOD11A2.061 gündüz kara yüzey sıcaklığı, ~1 km. Her yılda 11 adet 8 günlük kompozitin tamamından 88 günlük yaz özeti; QA filtresi sonrası sırasıyla {year0.valid_observations} ve {year1.valid_observations} sahne hücresi gözlemi. Ortak hücre maskesi henüz uygulanmadı. İl sınırı ölçüm alanı değildir.</p>
      <a className="source-link" href="https://planetarycomputer.microsoft.com/api/stac/v1/collections/modis-11A2-061" target="_blank" rel="noreferrer">Veri kaynağı ↗</a>
    </>:<div className="empty"><span>◌</span><h3>Analiz hazırlanıyor</h3><p>Sıcaklık, NDVI, yapılaşma ve yağış için doğrulanmış sayı sunulmadı. Bu ilin haritada seçilmesi ölçüm yapıldığı anlamına gelmez.</p></div>}
  </section>;
}

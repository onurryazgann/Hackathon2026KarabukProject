// @ts-nocheck -- Leaflet runtime is checked by the CP1 browser smoke test; type package is downloaded separately.
import { useEffect, useRef } from 'react';
import L from 'leaflet';
import {cityCoords, pilotFromProvince, provinceName, type CityName} from '../../core/data';

type Props = { selected:string; onSelect:(province:string)=>void; seasonalReady:boolean };
export default function ProvinceMap({selected,onSelect,seasonalReady}:Props) {
  const holder=useRef<HTMLDivElement>(null);
  const mapRef=useRef<L.Map|null>(null);
  const layerRef=useRef<L.GeoJSON|null>(null);
  const selectedRef=useRef(selected);
  const selectRef=useRef(onSelect);
  selectedRef.current=selected; selectRef.current=onSelect;
  useEffect(()=>{
    if(!holder.current || mapRef.current) return;
    const map=L.map(holder.current,{zoomControl:false,attributionControl:false,scrollWheelZoom:false,minZoom:5,maxZoom:9}).setView([39.1,35.3],6);
    mapRef.current=map;
    L.control.zoom({position:'bottomright'}).addTo(map);
    let alive=true;
    fetch('/data/tur_adm1.geojson').then(r=>{if(!r.ok) throw Error('İl geometrisi yüklenemedi');return r.json()}).then(data=>{
      if(!alive) return;
      const shape=L.geoJSON(data,{style:f=>{
        const n=f?.properties?.shapeName||''; const active=provinceName(n)===provinceName(selectedRef.current);
        return {color:active?'#d7fb9c':'#66838a',weight:active?2.2:.75,fillColor:active?'#a9e47e':pilotFromProvince(n)?'#568c82':'#244c58',fillOpacity:active?.95:.87};
      },onEachFeature:(f,l)=>{
        const n=f.properties.shapeName;
        l.bindTooltip(n,{direction:'top',className:'province-tooltip'});
        l.on({click:()=>selectRef.current(n),mouseover:e=>e.target.setStyle({weight:2,color:'#d7fb9c',fillOpacity:1}),mouseout:()=>shape.resetStyle(l)});
      }}).addTo(map);
      layerRef.current=shape;
      map.fitBounds(shape.getBounds(),{padding:[24,24]});
    }).catch(e=>{if(holder.current) holder.current.dataset.error=e.message});
    return ()=>{alive=false;map.remove();mapRef.current=null;layerRef.current=null};
  },[]);
  useEffect(()=>{layerRef.current?.setStyle(f=>{
    const n=f?.properties?.shapeName||'';const active=provinceName(n)===provinceName(selected);
    return {color:active?'#d7fb9c':'#66838a',weight:active?2.2:.75,fillColor:active?'#a9e47e':pilotFromProvince(n)?'#568c82':'#244c58',fillOpacity:active?.95:.87};
  });const p=pilotFromProvince(selected);if(p&&mapRef.current)mapRef.current.flyTo(cityCoords[p as CityName],7,{duration:.5});},[selected]);
  useEffect(()=>{
    if(!seasonalReady || !mapRef.current) return;
    const bounds:[[number,number],[number,number]]=[[38.36,26.99],[38.50,27.21]];
    const rect=L.rectangle(bounds,{color:'#d8f6a7',weight:2,dashArray:'5 5',fillColor:'#e1f7b7',fillOpacity:.09}).addTo(mapRef.current);
    rect.bindTooltip('İzmir sabit pilot alanı · 2000/2024',{direction:'top'});
    return ()=>rect.remove();
  },[seasonalReady]);
  return <div className="map-shell"><div ref={holder} className="map-canvas" role="application" aria-label="Türkiye 81 il seçimi"/><div className="map-caption">İL SINIRI · SEÇİM KATMANI <span>geoBoundaries TUR ADM1 · 2021 · CC BY-SA 2.0</span></div></div>;
}

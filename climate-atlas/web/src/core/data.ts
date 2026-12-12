export type CityName = 'İzmir' | 'Ankara' | 'Konya' | 'Karabük';
export const pilots: CityName[] = ['İzmir', 'Ankara', 'Konya', 'Karabük'];
export const cityCoords: Record<CityName, [number, number]> = {
  'İzmir': [38.43, 27.10], 'Ankara': [39.92, 32.85],
  'Konya': [37.87, 32.49], 'Karabük': [41.20, 32.63]
};
export const provinceName = (name: string) => name.toLocaleLowerCase('tr-TR').replaceAll('ı','i').replaceAll('ğ','g').replaceAll('ü','u').replaceAll('ş','s').replaceAll('ö','o').replaceAll('ç','c');
export function pilotFromProvince(name: string): CityName | undefined {
  return pilots.find(p => provinceName(p) === provinceName(name));
}
export type Seasonal = {
  city: string; status: string; pilot_area: { coordinates: number[][][]; candidate_pixels_per_scene: number };
  summary: {year: number; composites: number; valid_observations: number; mean_surface_celsius: number}[];
  difference_celsius: number; rows: {year:number;start:string;end:string;raw_sum:number;valid_observations:number}[];
  source: string; spatial_resolution_m:number; quality_rule:string; method:string; timing:{browser_total_22_requests_ms:number};limitations:string[];
};

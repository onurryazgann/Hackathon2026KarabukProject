"""Create a compact province selection layer from geoBoundaries TUR ADM1.

Topology is not guaranteed after independent ring simplification; this layer is
only for click selection, never for zonal statistics or area calculations.
Usage: python pipeline/process/simplify_boundaries.py SOURCE.geojson
"""
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
source = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))

def dist2(p, a, b):
    vx, vy = b[0]-a[0], b[1]-a[1]
    den = vx*vx + vy*vy
    t = max(0, min(1, ((p[0]-a[0])*vx+(p[1]-a[1])*vy)/den)) if den else 0
    return (p[0]-a[0]-t*vx)**2 + (p[1]-a[1]-t*vy)**2

def simplify(points, tolerance=.008):
    if len(points) < 5:
        return points
    points = [list(p[:2]) for p in points]
    # GeoJSON rings are closed; preserve first and a farthest point to avoid
    # the identical-endpoint degenerate segment.
    mid = max(range(1,len(points)-1),key=lambda i:dist2(points[i],points[0],points[len(points)//2]))
    def segment(a,b):
        if b-a < 2:return [points[a],points[b]]
        i=max(range(a+1,b),key=lambda j:dist2(points[j],points[a],points[b]))
        if dist2(points[i],points[a],points[b]) <= tolerance*tolerance:
            return [points[a],points[b]]
        return segment(a,i)[:-1]+segment(i,b)
    keep=segment(0,mid)[:-1]+segment(mid,len(points)-1)
    if len(keep)<4:
        keep=[points[0],points[len(points)//3],points[2*len(points)//3],points[-1]]
    return [[round(x,4),round(y,4)] for x,y in keep]

def geometry(g):
    if g['type']=='Polygon':
        return {'type':'Polygon','coordinates':[simplify(r) for r in g['coordinates']]}
    if g['type']=='MultiPolygon':
        return {'type':'MultiPolygon','coordinates':[[simplify(r) for r in poly] for poly in g['coordinates']]}
    raise ValueError(g['type'])

out={'type':'FeatureCollection','features':[{'type':'Feature','properties':f['properties'],'geometry':geometry(f['geometry'])} for f in source['features']]}
for dest in (root/'data/boundaries/tur_adm1.geojson',root/'web/public/data/tur_adm1.geojson'):
    dest.write_text(json.dumps(out,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    print(dest, dest.stat().st_size)

"""Recompute CP0 İzmir summer surface-temperature summaries on an online host.

python pipeline/fetch/pc_modis_cp0.py

Fetch all Terra MOD11A2 composites wholly within June 1–August 27 in both
leap years and request per-scene zonal statistics. The result is preliminary
until common-cell masks have been processed.
"""
import json
import time
import urllib.parse
import urllib.request

ROOT = "https://planetarycomputer.microsoft.com/api"
BBOX = "26.99,38.36,27.21,38.50"
EXPRESSION = "where((QC_Day_b1 % 4 < 2) * (QC_Day_b1 < 128), LST_Day_1km_b1, 0)"
GEOMETRY = {"type": "Feature", "properties": {"pilot": "Izmir v1"},
            "geometry": {"type": "Polygon", "coordinates": [[
                [26.99, 38.36], [27.21, 38.36], [27.21, 38.50],
                [26.99, 38.50], [26.99, 38.36]]]}}


def get_json(url, body=None):
    headers = {"Accept": "application/geo+json"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(url, headers=headers,
                                     data=json.dumps(body).encode() if body is not None else None)
    with urllib.request.urlopen(request, timeout=90) as response:
        return json.load(response)


def items(year):
    params = urllib.parse.urlencode({"collections": "modis-11A2-061", "bbox": BBOX,
        "datetime": f"{year}-06-01T00:00:00Z/{year}-08-27T23:59:59Z", "limit": 100})
    features = get_json(f"{ROOT}/stac/v1/search?{params}")["features"]
    selected = [f for f in features if f["id"].startswith("MOD11A2.")
                and f["properties"]["start_datetime"][:10] >= f"{year}-06-01"
                and f["properties"]["end_datetime"][:10] <= f"{year}-08-27"]
    if len(selected) != 11:
        raise ValueError(f"Expected 11 complete Terra composites for {year}, got {len(selected)}")
    return selected


def statistic(item):
    params = urllib.parse.urlencode({"collection": "modis-11A2-061", "item": item["id"],
        "assets": "LST_Day_1km,QC_Day", "expression": EXPRESSION,
        "histogram_bins": "0,1,10000,20000"})
    started = time.monotonic()
    result = get_json(f"{ROOT}/data/v1/item/statistics?{params}", GEOMETRY)
    elapsed = time.monotonic() - started
    stats = result["properties"]["statistics"][EXPRESSION]
    bins, edges = stats["histogram"]
    if edges != [0, 1, 10000, 20000] or sum(bins) != stats["count"]:
        raise ValueError(f"Unexpected histogram in {item['id']}")
    valid = stats["count"] - bins[0]
    if valid < 1 or bins[2] != valid:
        raise ValueError(f"No usable cells in {item['id']}")
    return {"item": item["id"], "start": item["properties"]["start_datetime"][:10],
            "raw_sum": stats["sum"], "valid_observations": valid,
            "excluded_zero": bins[0], "request_seconds": round(elapsed, 2)}


if __name__ == "__main__":
    output = {}
    for year in (2000, 2024):
        rows = [statistic(item) for item in items(year)]
        raw_sum = sum(row["raw_sum"] for row in rows)
        count = sum(row["valid_observations"] for row in rows)
        output[year] = {"rows": rows, "raw_sum": raw_sum, "valid_observations": count,
                        "mean_surface_celsius": raw_sum / count * 0.02 - 273.15}
    print(json.dumps(output, ensure_ascii=False, indent=2))

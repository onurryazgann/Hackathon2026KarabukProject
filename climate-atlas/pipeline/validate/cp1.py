"""CP1 data integrity check; does not claim browser UI interaction."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[2]
geo = json.loads((root / "data/boundaries/tur_adm1.geojson").read_text(encoding="utf-8"))
web_geo = json.loads((root / "web/public/data/tur_adm1.geojson").read_text(encoding="utf-8"))
names = [f["properties"]["shapeName"] for f in geo["features"]]
assert geo["type"] == "FeatureCollection" and len(names) == len(set(names)) == 81
assert {"İzmir", "Ankara", "Konya", "Karabük"}.issubset(names), names
assert geo == web_geo
source = json.loads((root / "data/processed/izmir_cp0_seasonal.json").read_text(encoding="utf-8"))
served = json.loads((root / "web/public/data/izmir_cp0_seasonal.json").read_text(encoding="utf-8"))
assert source == served
assert len(source["summary"]) == 2 and len(source["rows"]) == 22
assert all(row["composites"] == 11 for row in source["summary"])
print("CP1 OK: 81 unique provinces, four pilots, matching source/served geometry and CP0 data")

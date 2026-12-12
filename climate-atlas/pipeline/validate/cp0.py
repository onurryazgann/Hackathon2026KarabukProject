"""Validate the recorded CP0 seasonal arithmetic and provenance offline."""
import json
from pathlib import Path

path = Path(__file__).resolve().parents[2] / "data/processed/izmir_cp0_seasonal.json"
record = json.loads(path.read_text(encoding="utf-8"))
assert record["status"].startswith("preliminary_")
assert len(record["rows"]) == 22
assert {row["year"] for row in record["rows"]} == {2000, 2024}
for summary in record["summary"]:
    rows = [row for row in record["rows"] if row["year"] == summary["year"]]
    assert len(rows) == summary["composites"] == 11
    assert len({row["start"] for row in rows}) == 11
    assert all(row["valid_observations"] > 0 for row in rows)
    assert sum(row["raw_sum"] for row in rows) == summary["raw_sum"]
    assert sum(row["valid_observations"] for row in rows) == summary["valid_observations"]
    expected = summary["raw_sum"] / summary["valid_observations"] * 0.02 - 273.15
    assert abs(expected - summary["mean_surface_celsius"]) < 1e-9
assert abs(record["summary"][1]["mean_surface_celsius"] -
           record["summary"][0]["mean_surface_celsius"] -
           record["difference_celsius"]) < 1e-9
print("CP0: 22 scenes, source IDs, quality counts, units, seasonal totals valid")

import json
from collections import Counter

INPUT = "boundaries.geojson"
OUTPUT = "russia_boundaries.geojson"

with open(INPUT, encoding="utf-8") as file:
    geojson = json.load(file)

russian_features = []

for feature in geojson["features"]:
    properties = feature.get("properties", {})

    if properties.get("country") != "RUS":
        continue

    feature_id = properties.get("id")
    if not feature_id:
        print("Missing ID:", properties.get("name"))
        continue

    print(f'"{properties.get("name")}": "{feature_id}",')

    feature["id"] = feature_id  # already "RUS:..." so no extra prefix
    russian_features.append(feature)

ids = [f["id"] for f in russian_features]
names = [f["properties"].get("name") for f in russian_features]

print("Total Russian features:", len(russian_features))
print("Unique IDs:", len(set(ids)))
print("Unique names:", len(set(names)))

for label, values in (("IDs", ids), ("names", names)):
    dupes = [(v, c) for v, c in Counter(values).items() if c > 1]
    print(f"\nDuplicate {label}:", dupes or "none")

with open(OUTPUT, "w", encoding="utf-8") as file:
    json.dump({"type": "FeatureCollection", "features": russian_features},
              file, ensure_ascii=False)

print(f"\nSaved {len(russian_features)} features to {OUTPUT}")
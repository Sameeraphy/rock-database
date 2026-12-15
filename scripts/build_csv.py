"""Flatten rock records into build/rocks.csv for spreadsheets and analysis."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "build"
OUT.mkdir(exist_ok=True)

RANGES = [
    ("physical", "density"), ("physical", "porosity"), ("physical", "water_absorption"),
    ("physical", "mohs_hardness"), ("mechanical", "ucs"), ("mechanical", "tensile_strength"),
    ("mechanical", "youngs_modulus"), ("mechanical", "poissons_ratio"),
    ("mechanical", "friction_angle_intact"),
]

header = ["id", "name", "class", "subclass", "major_minerals", "isrm_strength_class"]
for _, k in RANGES:
    header += [f"{k}_min", f"{k}_max", f"{k}_unit"]

rows = []
for f in sorted((ROOT / "data" / "rocks").rglob("*.json")):
    r = json.loads(f.read_text())
    row = {
        "id": r["id"], "name": r["name"], "class": r["class"], "subclass": r.get("subclass", ""),
        "major_minerals": "; ".join(m["mineral"] for m in r["composition"]["major_minerals"]),
        "isrm_strength_class": r["geotechnical"]["isrm_strength_class"],
    }
    for sec, k in RANGES:
        v = r.get(sec, {}).get(k)
        row[f"{k}_min"], row[f"{k}_max"], row[f"{k}_unit"] = (v["min"], v["max"], v["unit"]) if v else ("", "", "")
    rows.append(row)

with open(OUT / "rocks.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=header)
    w.writeheader()
    w.writerows(rows)
print(f"wrote {len(rows)} rows to {OUT / 'rocks.csv'}")

"""Validate every rock record against the schema plus consistency checks."""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
schema = json.loads((ROOT / "schema" / "rock.schema.json").read_text())
validator = Draft202012Validator(schema)

errors = []
seen = set()


def walk_ranges(obj, path):
    if isinstance(obj, dict):
        if {"min", "max", "unit"} <= obj.keys() and obj["min"] > obj["max"]:
            errors.append(f"{path}: min > max")
        for k, v in obj.items():
            walk_ranges(v, f"{path}.{k}")


for f in sorted((ROOT / "data" / "rocks").rglob("*.json")):
    rec = json.loads(f.read_text())
    for e in validator.iter_errors(rec):
        errors.append(f"{f.name}: {'/'.join(map(str, e.path))}: {e.message}")
    if rec.get("id") != f.stem:
        errors.append(f"{f.name}: id must match filename")
    if rec.get("class") != f.parent.name:
        errors.append(f"{f.name}: class must match parent directory")
    if rec.get("id") in seen:
        errors.append(f"{f.name}: duplicate id")
    seen.add(rec.get("id"))
    walk_ranges(rec, f.name)
    for m in rec.get("composition", {}).get("major_minerals", []):
        if m.get("percent_min", 0) > m.get("percent_max", 100):
            errors.append(f"{f.name}: mineral {m['mineral']} percent_min > percent_max")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"{len(seen)} records valid")

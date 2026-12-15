# Rock Database

An open, structured database of rocks with geological and geotechnical engineering properties, designed to grow into a comprehensive global reference.

Each rock is one JSON file validated against [`schema/rock.schema.json`](schema/rock.schema.json).

## What each record contains

- Classification (igneous / sedimentary / metamorphic, subclass)
- Formation process and environment, protolith and metamorphic grade
- Mineralogy with percentage ranges, accessory minerals, chemistry notes
- Texture, grain size, fabric, colour
- Physical properties: density, porosity, water absorption, Mohs hardness
- Mechanical properties: UCS, tensile strength, Young's modulus, Poisson's ratio
- Geotechnical: ISRM strength class, weathering behaviour, discontinuities, engineering uses, hazards
- Global occurrences and references

All numeric properties are `{min, max, unit}` ranges because intact rock properties vary widely.

## Layout

```
data/rocks/<class>/<id>.json   rock records
schema/rock.schema.json        JSON Schema
scripts/validate.py            schema + consistency checks
scripts/build_csv.py           export to build/rocks.csv
```

## Usage

```
pip install -r requirements.txt
python scripts/validate.py
python scripts/build_csv.py
```

## Current coverage

113 rock types: 39 igneous, 40 sedimentary, 34 metamorphic, covering the major plutonic, volcanic, pyroclastic, clastic, carbonate, evaporite, organic, foliated, non-foliated and fault rocks. Many more varieties exist, so contributions are welcome. See the roadmap in [CONTRIBUTING.md](CONTRIBUTING.md).

## Important disclaimer

Values are typical literature ranges for intact rock and are a starting point only. They are **not** a substitute for site-specific investigation and laboratory testing. Do not use for design without verification by a qualified engineer.

## License

Code: MIT (see [LICENSE](LICENSE)). Data: CC BY 4.0.

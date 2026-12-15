# Contributing

1. Add `data/rocks/<class>/<id>.json`. The `id` must equal the filename and the folder must match `class`.
2. Run `python scripts/validate.py`.
3. Cite a real source for every value in `references`. Prefer ISRM methods, peer-reviewed papers and standards (ASTM, EN, BS).
4. Open a pull request. CI runs validation.

## Conventions

- SI units: kg/m3, %, MPa, GPa.
- Use ranges for intact rock; note where values vary strongly (e.g. vesicular basalt, chalk).

## Roadmap

- More rocks: regional and commercial varieties, impactites (suevite), meteorites, and further rare igneous types
- Replace textbook-level ranges with per-value citations from published test data
- Mineral reference table
- Rock mass properties (RMR, GSI, Q ranges)
- Hoek-Brown mi constants, abrasivity (CAI), slake durability
- Per-value citations and uncertainty
- Mineral and rock images, thin-section links
- Web viewer and API

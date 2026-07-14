# Sample BuildingData files

This directory contains example MBP Schema JSON files for learning
and integration testing (each file validates against its own schema version).

## Files

### `slanted_perimeter.json` — Grid_Nodes example (v5.9.0)
3×3 grid where the Y3 perimeter line is folded (+300 mm at X2, +600 mm at X3)
to follow a site boundary, using the v5.9.0 `Grid_Nodes` section.
Grid lines derive as polylines through the moved intersections; the 9 columns
and 12 beams on the grid follow automatically. The slab stays on an unmoved
bay (floor areas must not touch moved intersections in this release).

### `tiny_office.json` — minimal example (5 KB)

The smallest possible valid `BuildingData`:

- 1 story (1F-RF, 4000 mm)
- 1 bay × 1 bay (6000 × 6000 mm)
- 4 columns + 4 main beams + 1 slab
- 1 material, 1 column type, 1 beam type, 1 slab type
- International (ASCE-style) load settings

Use this as a **template for new files** or as a **fixture for unit tests**.

### `cascade_twist_3F.json` — full feature showcase (~93 KB)

A 3-story office building demonstrating most v5.0.1 features:

- **Stepped setbacks** between floors
- **Twisted (per-span rotation)** secondary beams
- **Cantilever beams** for north balconies
- **Cantilever slabs** at balcony edges
- **Atrium void** spanning 2F→3F (slab opening)
- **Wall openings** (doors, windows)
- **Mat foundation** under central core
- **Strip foundation** along perimeter (v5.0.1 NEW)
- **Pile groups** (4P arrangement)
- **Beam line/point loads** (HVAC, partitions)
- **Multiple materials** (S, RC, high-strength concrete)
- **Mixed structure** (SRC columns 1F-2F, S columns 3F)

Total: ~164 layout items across 18 layout types. Schema v5.0.1.

## Validation

To validate a sample against the JSON Schema:

```bash
# Python
pipx run check-jsonschema --schemafile ../schemas/MakeBuildingPro_BuildingData_Schema_v5.0.1.json tiny_office.json

# Node.js
npx ajv-cli validate -s ../schemas/MakeBuildingPro_BuildingData_Schema_v5.0.1.json -d tiny_office.json

# Or with the Python reference parser
python -c "from mbp_data import read_json, Validator; r = Validator().validate(read_json('tiny_office.json')); print(r.is_valid, r.errors)"
```

Both samples should pass JSON Schema validation cleanly.

## Contributing samples

If you build something interesting with MBP Schema and want to share it as
an additional sample, please open a pull request. Samples should:

- Be valid against the current schema version
- Use English strings for `Notes`, `Description`, etc. (so they read globally)
- Demonstrate a clear use case (don't duplicate `cascade_twist_3F`)
- Stay under ~200 KB so the repository stays lightweight

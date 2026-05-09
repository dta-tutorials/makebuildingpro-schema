# mbp-data — Python reference parser

Python implementation for reading, writing, and validating
[MakeBuildingPro Schema](../README.md) v5.0.1 BuildingData JSON files.

## Install

```bash
pip install mbp-data
```

Or from source:

```bash
git clone https://github.com/dta-tutorials/makebuildingpro-schema.git
cd makebuildingpro-schema/python
pip install -e .
```

## Quick start

```python
from mbp_data import read_json, Validator, write_json

# Read a project file
data = read_json("project.json")
print(data.summary())

# Validate against the embedded JSON Schema
result = Validator().validate(data)
if not result.is_valid:
    for err in result.errors:
        print(err)

# Write back (round-trip preserved)
write_json(data, "out.json")
```

## Constructing BuildingData programmatically

```python
from mbp_data import (
    BuildingData, Building_Metadata, Global,
    Catalog_Column, Layout_Column,
    GridLine, Level,
)

data = BuildingData(version="5.0.1")
data.building_metadata = Building_Metadata(
    project_name="Demo", structure_type="S", stories_above=1
)
data.global_settings = Global(unit_system="metric")
data.grids = [GridLine(axis="X", label="X1"), GridLine(axis="Y", label="Y1")]
data.levels = [Level(name="1F", height=0.0)]
data.catalog_column.append(
    Catalog_Column(type_id="C1", member_type="S",
                   shape_type_s="Box", section_profile_s_start="350x350x16")
)
data.layout_column.append(
    Layout_Column(floor="1F", grid_intersection="X1-Y1", type_id="C1")
)
```

## Run the quickstart example

```bash
python -m mbp_data.examples.quickstart
```

## Run tests

```bash
pip install -e ".[dev]"
pytest
```

## API overview

| Symbol | Description |
|--------|-------------|
| `BuildingData` | Top-level container, mirrors 47 schema properties |
| `Catalog_*` | 16 catalog classes (Column, MainBeam, …, StripFoundation, … LineLoad) |
| `Layout_*` | 18 layout classes (Column, MainBeam, …, StripFoundation, BeamLineLoad) |
| `LoadSettingJPN`, `LoadSettingINT`, `SnowLoadSetting`, `LoadCombinationSetting` | Load configurations |
| `read_json` / `write_json` | File I/O |
| `read_json_string` / `write_json_string` | String I/O |
| `Validator` | JSON Schema validation |

## Naming convention

Classes match JSON keys 1:1 (e.g. `Layout_Column`) for traceability.
Field names use snake_case in Python with aliases mapping to PascalCase JSON keys
(e.g., Python `type_id` ↔ JSON `Type_ID`).

## License

MIT

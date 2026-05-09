# MBP Schema Python Reference Parser — Implementation Plan

Created: 2026-05-10
Target: `python/mbp_data` package within `dta-tutorials/makebuildingpro-schema` repository
Phase: Wave 1-α1 (planning) → Wave 1-α2 (implementation)

---

## 0. Goals

### Primary
Provide a Python reference implementation of the MakeBuildingPro Schema (v5.0.1) that:
1. Reads/writes BuildingData JSON files complying with the schema
2. Validates BuildingData against the JSON Schema
3. Provides typed data classes (Pythonic API) for downstream tooling

### Secondary
- Serve as a **canonical reference** for what "valid MBP data" means
- Lower the adoption barrier for international developers (Speckle / BHoM / IFC.js / academic researchers)
- Enable Python-based pipelines (data analysis, ML training data prep, optimization)

### Non-goals (for v0.1)
- 3D geometry generation (Rhino/Grasshopper specific)
- Excel I/O (focus on JSON only initially)
- IFC export (out of scope for v0.1)
- GUI tools

---

## 1. Package Naming and Distribution

### Package name
**`mbp-data`** (PyPI distribution name) → import as `mbp_data`

Alternatives considered:
- `mbp-schema` — too generic
- `makebuildingpro` — long, may collide
- `mbp` — too short, may collide
- **`mbp-data`** ← chosen, matches "BuildingData" concept, clear scope

### Versioning
Follow MBP Schema versions:
- **v0.1.0**: Initial release for Wave 1, supports MBP Schema v5.0.1
- v0.2.0+: Track MBP Schema updates

### Distribution
- **PyPI**: `pip install mbp-data` (after Wave 2 stability)
- **GitHub Releases**: Tagged source distributions
- **Initial v0.1.0**: GitHub source only, PyPI registration in v0.2.0+

---

## 2. Python Version Compatibility

### Supported versions
- **Python 3.9+** (3.9 / 3.10 / 3.11 / 3.12 / 3.13)
- Rationale:
  - 3.9 reaches EOL October 2025 → 3.10 minimum may be safer
  - But 3.9 still widely used in academic/scientific computing
  - Adopt **3.10+** as recommended, 3.9 best-effort

### Type hints
- Use modern type hints (`list[X]`, `dict[K,V]`, `X | None` from 3.10+)
- For 3.9 compat, use `from __future__ import annotations`

---

## 3. Dependencies

### Required (minimal)
- **`pydantic >= 2.0`**: Data validation and parsing (industry standard, fast)
  - Or alternative: standard library `dataclasses` only (no deps but less type safety)
  - **Decision: pydantic** (better DX, JSON Schema generation built-in)
- **`jsonschema >= 4.0`**: JSON Schema validation against Draft 2020-12
  - Required for validating files against the published schema

### Optional (extras)
- `[dev]`: pytest, mypy, black, ruff (development)
- `[examples]`: matplotlib (for visualization examples in docs)

### No-go (avoid in core)
- `numpy` (heavy, not needed for data structure)
- `pandas` (use lazily if at all)

---

## 4. Module Structure

```
python/
├── pyproject.toml              # Package metadata (PEP 621)
├── README.md                   # Python-specific quickstart
├── mbp_data/
│   ├── __init__.py             # Public API exports
│   ├── version.py              # __version__ = "0.1.0"
│   ├── schema/
│   │   ├── __init__.py
│   │   └── v5_0_1.json         # Embedded JSON Schema (mirror of repo schemas/)
│   ├── models/
│   │   ├── __init__.py
│   │   ├── building_data.py    # Top-level BuildingData class
│   │   ├── catalogs.py         # All Catalog_* classes
│   │   ├── layouts.py          # All Layout_* classes
│   │   ├── load_settings.py    # Load setting classes
│   │   ├── grids.py            # Grid, Level
│   │   └── metadata.py         # Building_Metadata, Global, etc.
│   ├── io/
│   │   ├── __init__.py
│   │   ├── reader.py           # JSON file/string → BuildingData
│   │   └── writer.py           # BuildingData → JSON file/string
│   ├── validation/
│   │   ├── __init__.py
│   │   └── validator.py        # JSON Schema validation
│   └── examples/
│       └── quickstart.py       # Minimal runnable example
└── tests/
    ├── __init__.py
    ├── test_io.py              # Round-trip tests
    ├── test_validation.py      # Schema compliance tests
    ├── test_models.py          # Data class behavior tests
    └── data/
        └── sample_building.json
```

---

## 5. Public API (Imports)

```python
from mbp_data import (
    BuildingData,           # Top-level container
    Catalog_Column,         # Member catalog classes (selected examples)
    Catalog_MainBeam,
    Layout_Column,          # Layout classes (selected examples)
    Layout_MainBeam,
    Validator,              # Validate against schema
    read_json,              # Read .json file → BuildingData
    write_json,             # Write BuildingData → .json file
    __version__,
)
```

---

## 6. Usage Examples (target API)

### Reading and validating
```python
from mbp_data import read_json, Validator

data = read_json("project.json")          # → BuildingData
print(f"Loaded {len(data.layout_column)} columns")

validator = Validator()
result = validator.validate(data)         # → ValidationResult
if not result.is_valid:
    for error in result.errors:
        print(f"  Error at {error.location}: {error.message}")
```

### Programmatic construction
```python
from mbp_data import BuildingData, Catalog_Column, Layout_Column

data = BuildingData(version="5.0.1")
data.catalog_column.append(
    Catalog_Column(type_id="C1", member_type="S",
                   shape_type_s="Box", section_profile_s_start="350x350x16")
)
data.layout_column.append(
    Layout_Column(floor="1F", grid_intersection="X1-Y1", type_id="C1")
)
data.write_json("new_project.json")
```

### Schema compliance check
```python
from mbp_data import Validator
import json

with open("project.json") as f:
    raw = json.load(f)

validator = Validator()
errors = validator.validate_raw_json(raw)  # without parsing into BuildingData
```

---

## 7. Naming Conventions

### Class names: snake_case mapped to PascalCase
- JSON: `Layout_Column` → Python class: `LayoutColumn` (or `Layout_Column`?)
- **Decision**: Match JSON 1:1 with `_` (e.g., `Layout_Column`) for **easier traceability**
- Alternative: PascalCase (`LayoutColumn`) is more Pythonic but breaks JSON↔code traceability

→ **Adopt JSON-style naming** in classes (with type checking via pydantic)

### Field names: snake_case
- JSON: `Type_ID` → Python field: `type_id`
- Pydantic alias maps `type_id` ↔ `Type_ID` automatically

```python
class Catalog_Column(BaseModel):
    model_config = ConfigDict(populate_by_name=True, alias_generator=...)
    type_id: str = Field(alias="Type_ID")
    member_type: str = Field(alias="Member_Type")
    ...
```

→ **Pythonic on the inside, JSON-faithful on the outside**

---

## 8. Validation Strategy

### Three layers
1. **Pydantic structural validation**: Field types, required/optional, ranges
   - Built-in via pydantic
2. **JSON Schema validation**: Strict compliance with published schema
   - Use `jsonschema` library against `mbp_data/schema/v5_0_1.json`
3. **Business rule validation**: V01-equivalent rules (parent resolution, etc.)
   - Optional, opt-in
   - For v0.1 partial coverage; full coverage in v0.2+

### Error reporting
- Aggregate, don't fail-fast
- Each error has: `location` (JSON path), `severity` (error/warning), `message`, `rule_id`

---

## 9. Documentation

### Inline (docstrings)
- All public classes/functions have docstrings
- Examples in module-level docstrings

### External (markdown)
- `README.md` — quickstart, install
- `python/QUICKSTART.md` — 5-minute tutorial
- API reference auto-generated by Sphinx or MkDocs (post-Wave 1)

---

## 10. Testing Strategy

### Test categories
1. **Round-trip tests**: read → write → compare (idempotency)
2. **Schema validation tests**: known good / known bad samples
3. **Type tests**: type checks via mypy (CI)
4. **Sample tests**: parse all samples in `samples/` directory

### CI (GitHub Actions, future)
- Python 3.9, 3.10, 3.11, 3.12 matrix
- mypy + ruff + pytest
- Coverage threshold (initially low, increase over time)

### Test data
- Use `samples/` directory mirrors of GitHub repo

---

## 11. Implementation Sequence (α2 detailed)

### Step 1: Package skeleton (1 day)
- pyproject.toml with metadata
- mbp_data package structure
- __init__.py with version

### Step 2: Schema embedding (0.5 day)
- Copy `MakeBuildingPro_BuildingData_Schema_v5.0.1.json` to `mbp_data/schema/v5_0_1.json`
- Embed via importlib.resources

### Step 3: Core models (3-4 days)
- Building_Metadata, Global, Grids, Levels
- All Catalog_* (8 classes for existing + 7 v5 new + 1 StripFoundation)
- All Layout_* (18 classes total)
- Load Settings (4 classes)
- Structural_Plan

### Step 4: I/O layer (1-2 days)
- read_json, write_json
- Round-trip preservation

### Step 5: Validation (1-2 days)
- JSON Schema validation
- Pydantic structural validation
- Aggregated error reporting

### Step 6: Examples (0.5 day)
- quickstart.py
- minimal_building.py

### Step 7: Tests (1-2 days)
- Round-trip tests
- Sample validation
- Edge cases

### Total estimate: 8-12 days

---

## 12. Open Questions for Implementation

### Q-α-1: pydantic v1 vs v2
- v2 is current standard, v1 is legacy
- **Decision: v2** (better performance, modern API)

### Q-α-2: dataclass naming style
- `LayoutColumn` (Pythonic) vs `Layout_Column` (JSON-faithful)
- **Decision: `Layout_Column`** for traceability, with field-level aliasing

### Q-α-3: validate on construction?
- pydantic v2 `model_validate()` validates by default
- Option: `BuildingData(strict=False)` for tolerant parsing
- **Decision: validate by default, add `strict=False` flag for tolerant mode**

### Q-α-4: how strict should the JSON Schema validation be?
- Schema has `additionalProperties: true` for forward compat
- Pydantic by default rejects extra fields
- **Decision: pydantic configured with `extra="allow"` to match schema's tolerant nature**

---

## 13. Out of Scope (Wave 1)

- Excel I/O (Python side) — defer to v0.2+
- CSV folder I/O — defer
- 3D geometry — out of scope (Rhino-specific)
- IFC export — defer
- GUI / CLI tools — defer
- Schema migration tools (v5 → v6) — defer until v6.0

---

## 14. Success Criteria for Wave 1-α2

When α2 is complete:
- [ ] `pip install -e .` works locally
- [ ] `python -c "from mbp_data import read_json; data = read_json('samples/sample.json')"` works
- [ ] All 47 top-level properties of v5.0.1 schema map to Python classes
- [ ] Round-trip test passes for `Sample_Building_3F_Cascade_Twist.json`
- [ ] mypy --strict passes (or documented exceptions)
- [ ] At least 3 tests in `tests/` pass

---

## 15. Next Action After α1

1. Update task #108 (α1) → completed
2. Update task #109 (α2) → in_progress
3. Begin Step 1: Package skeleton (pyproject.toml + module structure)

---

**End of Implementation Plan**

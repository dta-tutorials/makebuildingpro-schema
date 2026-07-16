# MakeBuildingPro Schema — Specification

Version: **5.9.0** (prose below describes the v5.0.1 baseline; deltas are summarized here)
JSON Schema (Draft 2020-12): [`schemas/MakeBuildingPro_BuildingData_Schema_v5.9.0.json`](schemas/MakeBuildingPro_BuildingData_Schema_v5.9.0.json)
Last updated: 2026-07-16

> **v5.9.0 — Grid_Nodes (per-intersection movement).** New optional top-level array
> `Grid_Nodes: [{ X_Label, Y_Label, Offset_X, Offset_Y, Notes }]`: moves individual grid
> intersections horizontally (all floors). Actual coordinate = nominal grid position + offset;
> grid lines derive as **polylines through the moved intersections** — a straight diagonal is
> just collinear offsets. Sparse: (0,0) rows are never written; files without the section are
> valid v5.5.0 documents. Constraint: offsets must not reorder grid labels along any line.
> Floor areas touching a moved intersection follow as well since reference implementation
> v5.10.0 (quad-based areas — the interim gate V-N10 is removed; referenced bays must stay
> convex, mat foundations single-bay (V-MF-1), and extreme distortion is reported as quality
> warnings V-Q1..V-Q3). No schema change: the schema stays 5.9.0.
>
> **v5.5.0.** Justification (Top/Center/Bottom) on beam/brace layouts, `Revit_Family_Type` on
> all catalogs, `Building_Metadata.Design_Phase`, restraint/end-release code fields
> (`Restraint_Code`, `End_Release_*_Code`), `Level.Slab_On_Beam`. See the v5.5.0 JSON Schema
> description for details. Versions 5.6.x–5.8.x added conventions/validation only (no schema
> change; 5.8.0 was never released).

**[日本語版 / Japanese version](SCHEMA.ja.md)** | English

---

## Table of Contents

1. [Overview](#1-overview)
2. [Top-level structure](#2-top-level-structure)
3. [Project metadata](#3-project-metadata)
4. [Building geometry (Grids & Levels)](#4-building-geometry-grids--levels)
5. [Catalogs (member definitions)](#5-catalogs-member-definitions)
6. [Layouts (member placements)](#6-layouts-member-placements)
7. [Load definitions](#7-load-definitions)
8. [MBP-specific extensions](#8-mbp-specific-extensions)
9. [Validation rules](#9-validation-rules)
10. [Versioning & compatibility](#10-versioning--compatibility)
11. [Conventions](#11-conventions)
12. [Glossary](#12-glossary)

---

## 1. Overview

A `BuildingData` JSON document describes the structural data of a single building project at a level of detail suitable for **early-stage iteration**. The format is:

- **Flat-ish**: 47 top-level properties, mostly arrays of typed records
- **Self-contained**: one JSON file = one project (no external $refs required)
- **Tool-agnostic**: any language with a JSON parser can read/write it
- **Forward-compatible**: unknown properties are preserved on round-trip

### Design principles

1. **Catalog / Layout separation**: definitions vs. placements
2. **Universal types**: `Steel` / `Concrete` / `Composite` / `Timber` for member type
3. **Per-span granularity**: secondary/tertiary beams support per-division control
4. **Open extension**: every record has a `CustomProperties` map for user data

---

## 2. Top-level structure

A `BuildingData` JSON has 47 properties grouped as follows:

```text
BuildingData
├── Schema metadata (3)
│   ├── $schema             — schema URI (constant)
│   ├── version             — schema version (e.g. "5.0.1")
│   └── metadata            — generation info (timestamp, app, version)
│
├── Project info (4)
│   ├── Building_Metadata   — project name, designer, codes, etc. (19 fields)
│   ├── Global              — units, origin, north direction
│   ├── Grids                — array of GridLine
│   └── Levels              — array of Level
│
├── Catalogs (16)
│   ├── 8 existing: Column, MainBeam, SecondaryBeam, Brace, Post, Wall, Slab, Material
│   ├── 7 v5.0:    IsolatedFoundation, MatFoundation, Pile, Connection,
│   │              WallLoad, PointLoad, LineLoad
│   └── 1 v5.0.1:  StripFoundation
│
├── Load settings (5)
│   ├── Load_Setting        — legacy v4 (preserved for back-compat)
│   ├── Load_Settings_JPN   — Japan BSL §85 compliant
│   ├── Load_Settings_INT   — international (ASCE / Eurocode style)
│   ├── Snow_Load_Settings  — snow load parameters
│   └── Load_Combinations   — load combination factors
│
├── Layouts (18)
│   ├── 9 existing: Column, MainBeam, SecondaryBeam, CantileverBeam, Brace, Post,
│   │              Wall, Slab, CantileverSlab
│   ├── 8 v5.0:    TertiaryBeam, WallOpening, SlabOpening,
│   │              IsolatedFoundation, MatFoundation, Pile,
│   │              BeamPointLoad, BeamLineLoad
│   └── 1 v5.0.1:  StripFoundation
│
└── MBP-specific (1)
    └── Structural_Plan     — drawing/rendering settings (MBP-only, separated in v5.3)
```

### Required top-level properties

The JSON Schema marks 5 properties as required:

- `$schema`
- `version`
- `Global`
- `Grids`
- `Levels`

All other top-level properties are optional. Empty arrays are recommended over absent keys for clarity.

---

## 3. Project metadata

### 3.1 `$schema`

URI identifying the schema version. Currently:

```json
"$schema": "https://makebuildingpro.com/schema/v5.0.1"
```

### 3.2 `version`

Semantic version string of the schema. Must match the `$schema` URI's version.

```json
"version": "5.0.1"
```

### 3.3 `metadata`

Generation metadata (informational only, not validated).

```json
"metadata": {
    "generatedAt": "2026-05-10T09:30:00Z",
    "application": "MakeBuildingPro",
    "applicationVersion": "5.0.1",
    "schemaVersion": "5.0.1"
}
```

### 3.4 `Building_Metadata`

Project-level information (19 fields). Single object, not an array.

| Field | Type | Description |
|-------|------|-------------|
| `Project_Name` | string | Project display name |
| `Building_Name` | string | Building name (within project) |
| `Project_Code` | string | Internal project code |
| `Client_Name` | string | Client / owner |
| `Architect_Name` | string | Architect / firm |
| `Created_Date` | string | ISO 8601 datetime |
| `Modified_Date` | string | ISO 8601 datetime |
| `Structure_Type` | string | "S" / "RC" / "SRC" / "W" / "Mixed" |
| `Stories_Above` | int | Above-ground stories |
| `Stories_Below` | int | Below-ground stories |
| `Building_Use` | string | "Office", "Residence", "Factory", etc. |
| `Design_Standard` | string | "JPN_2024", "IBC_2021", etc. |
| `Seismic_Zone` | string | Region-specific code |
| `Site_Class` | string | Soil classification |
| `Seismic_System_X` | string | "Moment_Frame", "Braced_Frame", etc. |
| `Seismic_System_Y` | string | (same as X for Y direction) |
| `Basic_Wind_Speed` | float | Wind speed (m/s) |
| `Terrain_Category` | string | Terrain roughness category |
| `Notes` | string | Free text |

### 3.5 `Global`

Project-wide settings.

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `UnitSystem` | string | `"metric"` | `"metric"` (mm) or `"imperial"` (inch) |
| `Origin_X` | float | `0.0` | Grid origin X offset (mm or inch) |
| `Origin_Y` | float | `0.0` | Grid origin Y offset |
| `Origin_Z` | float | `0.0` | GL elevation in Rhino Z coordinate |
| `North_Direction` | string | `"Y+"` | `"Y+"` / `"Y-"` / `"X+"` / `"X-"` |
| `True_North_Angle` | float | `0.0` | True north deviation (degrees) |

---

## 4. Building geometry (Grids & Levels)

### 4.1 `Grids` — array of `GridLine`

Building grid system. Each entry is one grid line on either X or Y axis.

| Field | Type | Description |
|-------|------|-------------|
| `Axis` | string | `"X"` or `"Y"` |
| `Label` | string | Display label, e.g. `"X1"`, `"Y2"` |
| `Span` | float | Distance from previous grid on the same axis (mm) |
| `Distance` | float | Cumulative distance from origin (computed; first grid = 0) |

**Validation**: First grid on each axis must have `Span = 0`.

### 4.2 `Levels` — array of `Level`

Building floors / stories.

| Field | Type | Description |
|-------|------|-------------|
| `Name` | string | Floor identifier, e.g. `"1F"`, `"B1F"`, `"RF"` |
| `Label` | string | Display label, e.g. `"1FL"`, `"RFL"` |
| `Height` | float | Floor-to-floor height (mm); first floor = 0 |
| `Distance` | float | Cumulative distance from base (computed) |
| `Top_of_Beam_Offset` | float | Z offset from floor level to beam top (typically 0 or negative) |
| `SL_Offset` | float | Z offset for slab level (typically 0 or negative) |

---

## 5. Catalogs (member definitions)

Catalogs define **types** of structural members. Each catalog entry has a unique key (`Type_ID` for most, `Material_ID` for materials, `Load_ID` for loads).

### 5.1 Common fields (all ICatalog-implementing classes)

These fields appear in `Catalog_Column`, `Catalog_MainBeam`, `Catalog_SecondaryBeam`, `Catalog_Brace`, `Catalog_Post`, `Catalog_Wall`, `Catalog_Slab`, `Catalog_IsolatedFoundation`, `Catalog_StripFoundation`, `Catalog_MatFoundation`, `Catalog_Pile`, `Catalog_Connection`:

| Field | Type | Description |
|-------|------|-------------|
| `Type_ID` | string | Unique identifier (primary key), e.g. `"C1"`, `"G1"` |
| `Mark` | string | Drawing legend marker, optional |
| `Member_Type` | string | `"S"` / `"RC"` / `"SRC"` / `"W"` (will be normalized in v6.0) |
| `Revit_Family` | string | Optional Revit family name for BIM integration |
| `Notes` | string | Free text |
| `CustomProperties` | object | User-defined extension properties (key-value) |

### 5.2 `Catalog_Column`

Column member definition. Supports steel, RC, SRC, and timber with optional 3-section taper.

Notable additional fields:
- `Number_Of_Sections`: `"1"` (uniform), `"2"` (linear taper), `"3"` (3-section)
- Steel: `ShapeType_S` (`"H"` / `"Box"` / `"Pipe"` / `"C"` / `"L"`), `Section_Profile_S_Start/Middle/End`, `Material_S`
- RC: `ShapeType_RC` (`"Rect"` / `"Round"`), `Section_Profile_RC_*`, `Material_RC`, `Rebar_Main_X`, `Rebar_Main_Y`, `Rebar_Hoop`
- Timber: `ShapeType_W`, `Section_Profile_W_*`, `Material_W`
- Optional steel section properties: `A_S`, `Ix_S`, `Iy_S`, `Zx_S`, `Weight_Per_M`, `Width_Thickness_Class`

### 5.3 `Catalog_MainBeam`, `Catalog_SecondaryBeam`

Beam member definitions. Same field structure as Column with beam-specific rebar names (`Rebar_Main_Top_Start/Middle/End`, `Rebar_Main_Bottom_Start/Middle/End`, `Rebar_Stirrup_Start/Middle/End`).

Additional beam fields:
- `Taper_Length_Start`, `Taper_Length_End` (nullable float, mm) — for 3-section taper

**Note**: `Catalog_TertiaryBeam` does **not** exist as a separate catalog. Tertiary beams reuse `Catalog_SecondaryBeam` entries (per v5.0.1 design decision).

### 5.4 `Catalog_Brace`

Diagonal member definition. Simpler than beams (no taper variants):
- `Number_Of_Sections`, `ShapeType_S/RC`, `Section_Profile_S/RC_Start/End`, `Material_S/RC`
- `Is_Double_Brace`: bool — is this a paired (X) brace?

### 5.5 `Catalog_Post`

Post (stud column / 間柱) definition. Similar to Column but simpler.

### 5.6 `Catalog_Wall`

Wall definition.

| Field | Description |
|-------|-------------|
| `ShapeType` | `"Rect"` |
| `Thickness` | Wall thickness (mm) |
| `Width` | Wall width (typically same as thickness for plain walls) |
| `Material_RC` | RC material ID |
| `Rebar_Vertical` | Vertical reinforcement spec |
| `Rebar_Horizontal` | Horizontal reinforcement spec |
| `Rebar_Opening` | Opening reinforcement spec |

### 5.7 `Catalog_Slab`

Slab definition.

| Field | Description |
|-------|-------------|
| `Depth` | Slab thickness (mm) |
| `Material_RC` | RC material ID |
| `Rebar_Top_Short`, `Rebar_Top_Long` | Top reinforcement (short/long span direction) |
| `Rebar_Bottom_Short`, `Rebar_Bottom_Long` | Bottom reinforcement |
| `Load_ID` | Reference to a load entry (e.g. `LoadSettingJPN.Load_ID`) |

### 5.8 `Catalog_Material`

Material definition. Uses `Material_ID` (not `Type_ID`) as primary key.

| Field | Type | Description |
|-------|------|-------------|
| `Material_ID` | string | e.g. `"SN490"`, `"Fc24"`, `"Timber_Cedar"` |
| `Category` | string | `"Steel"`, `"Concrete"`, `"Wood"`, etc. |
| `E_Modulus`, `G_Modulus`, `Poisson_Ratio` | float | Elastic properties (nullable) |
| `Fy`, `Fu`, `Fc` | float | Strength values (nullable) |
| `Density` | float | kg/m³ (nullable) |
| `CO2_Factor` | float | Embodied carbon coefficient (kg-CO2e per kg or m³) |
| `Unit` | string | Unit for `CO2_Factor` (e.g. `"kg-CO2e/kg"`, `"kg-CO2e/m3"`) |
| `Standard` | string | Material standard (e.g. `"JIS"`, `"ASTM"`) |
| `Notes`, `CustomProperties` | | |

### 5.9 Foundation catalogs (v5.0 and v5.0.1)

#### `Catalog_IsolatedFoundation` (pad footing)

Common ICatalog fields plus:

| Field | Description |
|-------|-------------|
| `Shape` | `"Rect"` / `"Stepped"` |
| `Width_X`, `Width_Y` | Plan dimensions (mm) |
| `Depth` | Total depth |
| `Depth_Step1` | Step depth (for stepped variant) |
| `Embed_Depth` | Embedment from GL |
| `Pedestal_Width_X/Y`, `Pedestal_Height` | Pedestal dimensions |
| `Material_RC` | Material ID |
| `Rebar_Bottom_X/Y`, `Rebar_Top_X/Y` | Reinforcement |
| `Cover_Bottom` | Concrete cover (mm) |
| `Bearing_Capacity` | Design bearing capacity (kN/m²) |

#### `Catalog_StripFoundation` (continuous footing, v5.0.1 NEW)

Common ICatalog fields plus:

| Field | Description |
|-------|-------------|
| `Footing_Width` | Footing plan width (mm) |
| `Footing_Depth` | Footing slab depth (mm) |
| `Stem_Width`, `Stem_Height` | Stem wall dimensions above footing |
| `Embed_Depth` | Embedment from GL |
| `Material_RC` | Material ID |
| `Rebar_Main_Top`, `Rebar_Main_Bottom` | Longitudinal reinforcement |
| `Rebar_Stirrup` | Stirrup spec |
| `Rebar_Footing_Bottom` | Footing slab transverse reinforcement |
| `Cover_Bottom`, `Cover_Side` | Cover dimensions |
| `Bearing_Capacity` | Design bearing capacity (kN/m²) |

#### `Catalog_MatFoundation` (raft foundation)

| Field | Description |
|-------|-------------|
| `Slab_Thickness` | Mat slab thickness (mm) |
| `Downstand_Depth`, `Downstand_Width` | Optional downstand beam dimensions |
| `Rebar_Top_Short/Long`, `Rebar_Bottom_Short/Long` | Reinforcement |
| `Cover_Bottom`, `Cover_Top` | Cover dimensions |
| `Bearing_Capacity` | Design bearing capacity |

#### `Catalog_Pile`

| Field | Description |
|-------|-------------|
| `Pile_Type` | `"Cast-in-place"`, `"PHC"`, `"Steel_Pipe"`, `"H_Steel"` |
| `Diameter` | Pile diameter (mm) |
| `Length` | Total pile length (mm) |
| `Pile_Grade` | Grade specification |
| `Wall_Thickness` | For steel pipe piles |
| `Joint_Type` | `"Welded"`, `"Mechanical"` |
| `Material_RC` | Material ID |
| `Rebar_Main`, `Rebar_Spiral` | Reinforcement |
| `Cover` | Concrete cover |
| `Support_Type` | `"End_Bearing"`, `"Friction"` |
| `Design_Load` | Design capacity (kN) |

#### `Catalog_Connection` (v5.0)

Joint / connection definition (currently minimal; v5.1+ will add bolt/weld details).

| Field | Description |
|-------|-------------|
| `Connection_Type` | `"Pin"`, `"Fixed"`, `"Semi-Rigid"`, etc. |
| `Rotational_Stiffness` | kNm/rad (for semi-rigid) |
| `Moment_Capacity` | kNm |

### 5.10 Load catalogs (use `Load_ID`)

These catalogs use `Load_ID` as primary key, not `Type_ID`.

#### `Catalog_WallLoad` (wall surface load)

| Field | Description |
|-------|-------------|
| `Load_ID` | e.g. `"WL1"` |
| `Description` | "ALC 100t curtain wall" |
| `DL_Area` | Dead load (kN/m²) |
| `LL_Area` | Live load (kN/m²) |

#### `Catalog_PointLoad` (point load)

| Field | Description |
|-------|-------------|
| `Load_ID` | e.g. `"PL1"` |
| `P_Dead` | Dead load (kN) |
| `P_Live` | Live load (kN) |

#### `Catalog_LineLoad` (line load)

| Field | Description |
|-------|-------------|
| `Load_ID` | e.g. `"LL1"` |
| `W_Dead` | Dead load (kN/m) |
| `W_Live` | Live load (kN/m) |

---

## 6. Layouts (member placements)

Layouts place catalog members at specific locations in the building. Each layout entry references a catalog by `Type_ID` (or `Load_ID`).

### 6.1 Common fields (all Layout entries)

| Field | Type | Description |
|-------|------|-------------|
| `Instance_ID` | string | UUID v4 (auto-generated, IFC GlobalId-compatible) |
| `Floor` | string | Floor name from `Levels[].Name` |
| `Is_Void` | bool | If true, treat as deleted |
| `Notes` | string | |
| `CustomProperties` | object | |

### 6.2 `Layout_Column`

| Field | Description |
|-------|-------------|
| `Grid_Intersection` | Grid label, e.g. `"X1-Y1"` |
| `Type_ID` | Reference to `Catalog_Column.Type_ID` |
| `Column_Base_Type` | `"Fixed"`, `"Pin"`, `"Roller"` |
| `Rotation` | Rotation about Z axis (degrees) |
| `Offset_X`, `Offset_Y` | Plan offset from grid intersection |
| `Offset_Base`, `Offset_Top` | Z offsets at base and top |

### 6.3 `Layout_MainBeam`

| Field | Description |
|-------|-------------|
| `Start_Grid`, `End_Grid` | Grid labels at endpoints |
| `Type_ID` | Reference to `Catalog_MainBeam.Type_ID` |
| `Rotation` | Rotation about beam axis (degrees, 0 = strong-axis) |
| `Offset_Start_X/Y/Z`, `Offset_End_X/Y/Z` | Endpoint offsets |
| `Joint_Start`, `Joint_End` | `"Rigid"` / `"Pin"` / `"Roller"` |

### 6.4 `Layout_SecondaryBeam`

Secondary beams subdivide a slab area. Per-span data is stored in `Spans` array.

| Field | Description |
|-------|-------------|
| `Area_Code` | Bounded area, e.g. `"X1Y1-X2Y2"` |
| `Direction` | `"X"` or `"Y"` |
| `Division` | Number of sub-beams (slab subdivisions = `Division + 1`) |
| `Spans` | Array of `SpanEntry` (length = `Division`) |
| `Joint_Start`, `Joint_End` | Joint conditions (typically `"Pin"`) |
| `Trailing_Slab_Type_ID` | Final (Division+1th) slab type |
| `Trailing_Offset_Slab_Z` | Final slab Z offset |

#### `SpanEntry`

Per-division data for secondary/tertiary beams.

| Field | Description |
|-------|-------------|
| `Span_Index` | 1-based index |
| `Type_ID` | Beam type for this span (null = no beam, slab only) |
| `Slab_Type_ID` | Slab type for this division |
| `Offset_Start_Z`, `Offset_End_Z` | Beam Z offsets |
| `Offset_Slab_Z` | Slab Z offset for this division |
| `Rotation` | Per-span rotation (degrees) |

### 6.5 `Layout_TertiaryBeam` (v5.0)

Tertiary beams subdivide a parent secondary beam's span. Uses `Catalog_SecondaryBeam` for type definitions (no separate Tertiary catalog).

Parent reference fields:
- `Parent_Instance_ID` — UUID of parent SecondaryBeam (preferred)
- `Parent_Area_Code`, `Parent_Direction`, `Parent_Span_Index` — fallback resolution keys

Plus the same fields as SecondaryBeam (`Direction`, `Division`, `Spans`, etc.)

### 6.6 `Layout_CantileverBeam`

| Field | Description |
|-------|-------------|
| `Type` | `"Beam"` (full cantilever) or `"BeamNose"` (setback variant) |
| `Base_Grid` | Anchor grid (e.g. `"X1-Y1"` or `"X1/Y1-X2/Y1"` for nose) |
| `Direction` | `"X+"`, `"X-"`, `"Y+"`, `"Y-"` |
| `Length` | Cantilever length (or setback for nose) |
| `Type_ID` | Reference to `Catalog_SecondaryBeam.Type_ID` |
| `Offset_Start_*`, `Offset_End_*` | Endpoint offsets |
| `Rotation`, `Joint_Start`, `Joint_End` | |

### 6.7 `Layout_Brace`

| Field | Description |
|-------|-------------|
| `Start_Grid`, `End_Grid` | Endpoints (one above the other) |
| `Type_ID` | Reference to `Catalog_Brace.Type_ID` |
| `Is_Double` | Single or double (X) brace |

### 6.8 `Layout_Post`

| Field | Description |
|-------|-------------|
| `Grid_Intersection` | Grid label |
| `Type_ID` | Reference to `Catalog_Post.Type_ID` |
| `Position_X`, `Position_Y` | Plan position offset |
| `Rotation`, `Offset_Base`, `Offset_Top` | |

### 6.9 `Layout_Wall`

| Field | Description |
|-------|-------------|
| `Start_Grid`, `End_Grid` | Endpoints |
| `Type_ID` | Reference to `Catalog_Wall.Type_ID` |
| `Offset_Start_X/Y`, `Offset_End_X/Y` | Endpoint offsets |
| `Wall_Load_ID` | Optional reference to `Catalog_WallLoad.Load_ID` |

### 6.10 `Layout_WallOpening` (v5.0)

| Field | Description |
|-------|-------------|
| `Parent_Instance_ID` | (v5.0.1) UUID of parent wall (preferred) |
| `Start_Grid`, `End_Grid` | Parent wall endpoint grids (fallback resolution) |
| `Offset_From_Start` | Distance from wall start to opening left edge (mm) |
| `Width`, `Height` | Opening dimensions (mm) |
| `Sill_Height_From_FL` | Bottom of opening above floor level (mm) |
| `Opening_Type` | `"Door"`, `"Window"`, `"Void"` |

### 6.11 `Layout_Slab`, `Layout_SlabOpening`, `Layout_CantileverSlab`

#### `Layout_Slab`

| Field | Description |
|-------|-------------|
| `Area_Code` | e.g. `"X1Y1-X2Y2"` |
| `Type_ID` | Reference to `Catalog_Slab.Type_ID` |
| `Offset_Z` | Z offset from floor level |

#### `Layout_SlabOpening` (v5.0)

| Field | Description |
|-------|-------------|
| `Area_Code` | Parent slab area code (matches `Layout_Slab` or `Layout_SecondaryBeam`) |
| `Center_X`, `Center_Y` | Opening center, relative to area's bottom-left corner (mm) |
| `Width`, `Depth` | Opening dimensions (mm) |
| `Shape` | `"Rect"` or `"Circle"` |

#### `Layout_CantileverSlab`

| Field | Description |
|-------|-------------|
| `Parent_Area_Code` | Parent slab |
| `Direction` | Cantilever direction (`"X+"` etc.) |
| `Length` | Cantilever length |
| `Type_ID` | Reference to `Catalog_Slab.Type_ID` |
| `Offset_Z` | Z offset |

### 6.12 Foundation layouts (v5.0 / v5.0.1)

#### `Layout_IsolatedFoundation`

| Field | Description |
|-------|-------------|
| `Floor` | Lowest level (e.g. `"1F"` or `"B1F"`); not `"GL"` in v5.0.1 |
| `Grid_Intersection` | Grid label |
| `Type_ID` | Reference to `Catalog_IsolatedFoundation.Type_ID` |
| `Offset_X`, `Offset_Y`, `Offset_Top` | |

#### `Layout_StripFoundation` (v5.0.1 NEW)

Strip foundation between two grid points (similar to wall placement).

| Field | Description |
|-------|-------------|
| `Floor` | Lowest level |
| `Start_Grid`, `End_Grid` | Endpoints |
| `Type_ID` | Reference to `Catalog_StripFoundation.Type_ID` |
| `Offset_Start`, `Offset_End` | Inset from grids (mm, along axis) |
| `Offset_Top` | Top elevation offset |

#### `Layout_MatFoundation`

| Field | Description |
|-------|-------------|
| `Floor` | Lowest level |
| `Area_Code` | Mat slab area |
| `Type_ID` | Reference to `Catalog_MatFoundation.Type_ID` |
| `Offset_Z` | |

#### `Layout_Pile`

| Field | Description |
|-------|-------------|
| `Floor` | Lowest level |
| `Grid_Intersection` | Grid label |
| `Type_ID` | Reference to `Catalog_Pile.Type_ID` |
| `Arrangement` | `"1P"`, `"2P"`, `"3P"`, `"4P"`, `"6P"`, `"9P"` (5P/7P/8P planned for v5.1) |
| `Pile_Cap_Width_X/Y`, `Pile_Cap_Depth` | Cap dimensions |
| `Offset_Top` | |

### 6.13 Beam load layouts (v5.0)

#### `Layout_BeamPointLoad`

Concentrated load on a beam.

| Field | Description |
|-------|-------------|
| `Floor` | |
| `Parent_Member_Type` | (v5.0.1) `"MainBeam"`, `"SecondaryBeam"`, `"CantileverBeam"`, `"TertiaryBeam"` |
| `Parent_Span_Index` | (v5.0.1) For SecondaryBeam / TertiaryBeam parents (1-based, nullable) |
| `Start_Grid`, `End_Grid` | Parent beam endpoints |
| `Load_ID` | Reference to `Catalog_PointLoad.Load_ID` |
| `Position` | Distance from beam start (mm) |

#### `Layout_BeamLineLoad`

Distributed load on a beam.

| Field | Description |
|-------|-------------|
| `Floor` | |
| `Parent_Member_Type`, `Parent_Span_Index` | (v5.0.1) — same as point load |
| `Start_Grid`, `End_Grid` | Parent beam endpoints |
| `Load_ID` | Reference to `Catalog_LineLoad.Load_ID` |
| `Range_Start`, `Range_End` | Distances from beam start (mm); both must be > 0 |

---

## 7. Load definitions

Five load setting collections at the top level:

### 7.1 `Load_Setting` (legacy)

Preserved for v4 backward compatibility. New projects should use `Load_Settings_JPN` or `Load_Settings_INT`.

### 7.2 `Load_Settings_JPN` (Japan Building Standards Act §85)

| Field | Type | Description |
|-------|------|-------------|
| `Load_ID` | string | Primary key, e.g. `"LD1"` |
| `Room_Name` | string | `"Office"`, `"Residence"`, etc. |
| `DL` | float | Dead load (kN/m²) |
| `LL_Floor` | float | Live load for floor design (kN/m²) |
| `LL_Frame` | float | Live load for frame design (kN/m²) |
| `LL_Seismic` | float | Live load for seismic check (kN/m²) |
| `Is_Roof` | bool | True for roof level |
| `Snow_Zone_ID` | string | Reference to `Snow_Load_Settings.Zone_ID` |
| `Notes` | string | |

### 7.3 `Load_Settings_INT` (international)

For ASCE 7 / Eurocode 1 conventions.

| Field | Type | Description |
|-------|------|-------------|
| `Load_ID` | string | |
| `Description` | string | |
| `DL` | float | Dead load |
| `SDL` | float | Superimposed dead load |
| `LL` | float | Live load |
| `Load_Case_DL`, `Load_Case_SDL`, `Load_Case_LL` | string | Load case names for analysis software |
| `Is_Roof`, `Snow_Zone_ID`, `Notes` | | |

### 7.4 `Snow_Load_Settings`

| Field | Type | Description |
|-------|------|-------------|
| `Zone_ID` | string | e.g. `"SZ1"` |
| `Description` | string | |
| `Ground_Depth_cm` | float | Design snow depth (cm) |
| `Unit_Load` | float | Unit weight per cm (kN/m²/cm) |
| `Reduction_Factor` | float | Slope reduction (default 1.0) |
| `Snow_Load_kPa` | float | Computed roof snow load |
| `Ground_Load_kPa` | float | Computed ground snow load |
| `Load_Case_Name` | string | |
| `Notes` | string | |

### 7.5 `Load_Combinations`

| Field | Type | Description |
|-------|------|-------------|
| `Combo_ID` | string | e.g. `"LT-1"`, `"EQ-X+"`, `"WN-Y-"` |
| `Name` | string | Display name |
| `Combo_Type` | string | `"Linear Add"`, `"Envelope"` |
| `Case_Name` | string | Referenced load case |
| `Factor` | float | Combination factor (e.g. 1.0, 1.4, 1.6) |
| `Notes` | string | |

---

## 8. MBP-specific extensions

### 8.1 `Structural_Plan`

Drawing and rendering settings used by the MakeBuildingPro plugin's plan/section generation components. **External tools should ignore this section** — it is MBP-specific.

This 27-field object configures:
- Text heights for labels and dimensions
- Layer naming for output drawings
- Dimension styling (offset, tick length, text offset)
- Hatch settings (opacity, pattern)
- Plan/section layout spacing

**Deprecation notice**: In schema v6.0 this entity will be moved to a separate
`DrawingConfiguration` schema. External tools that ignore this section today
will be fully unaffected by the change.

---

## 9. Validation rules

The schema enforces the following at the JSON Schema level:

- Top-level `$schema`, `version`, `Global`, `Grids`, `Levels` are required
- Most field types are constrained (string, number, integer, boolean, array, object)
- `additionalProperties: true` at the root and within objects → unknown fields are preserved

Beyond the JSON Schema, the `mbp-data` Python parser (and the MakeBuildingPro
plugin's V01 Validator) check additional **semantic rules**:

| Rule | Severity | Description |
|------|----------|-------------|
| TertiaryBeam parent resolution | Error | Parent SecondaryBeam must be unambiguously resolvable |
| WallOpening parent resolution | Error | Parent Wall must be unambiguously resolvable |
| WallOpening overlap & overflow | Error | Multiple openings in one wall must not overlap |
| SlabOpening parent resolution | Error | Area_Code must match a slab area or secondary beam area |
| SlabOpening overlap & overflow | Error | AABB overlap detection within same slab |
| BeamLoad parent resolution | Error | Parent beam must exist; Load_ID must reference a catalog |
| BeamLineLoad range valid | Error | `Range_End > Range_Start > 0` |
| Foundation Floor valid | Error | `Floor` must exist in `Levels` (not `"GL"` in v5.0.1) |
| Pile Floor valid | Error | Same as above |
| Wall Load specified | Warning | `Wall_Load_ID` empty → only structural self-weight applied |

These rules are not in the JSON Schema (which validates structure, not semantics)
but are checked by parser/plugin during data ingestion.

---

## 10. Versioning & compatibility

### 10.1 Semantic versioning

- **Major** (`vN.0.0`): breaking changes to existing fields
- **Minor** (`vN.M.0`): new optional fields, new top-level properties
- **Patch** (`vN.M.P`): clarifications and fixes only

### 10.2 Forward compatibility

- `additionalProperties: true` at all object levels means **unknown fields are preserved on round-trip**
- Older parsers reading newer files will simply ignore unknown fields
- Newer parsers reading older files will use defaults for missing fields

### 10.3 Migration path

| From | To | Mechanism |
|------|----|----|
| v4.x | v5.0 | Manual schema upgrade (significant changes) |
| v5.0.0 | v5.0.1 | Automatic (only added fields) |
| v5.0.x | v5.1+ | Automatic (mostly additive) |
| v5.x | v6.0 | Migration tool will be provided (`mbp-migrate-v5-to-v6`) |

---

## 11. Conventions

### 11.1 Units

- `metric`: millimeters (mm) for lengths, kN for forces, kN/m² for area loads
- `imperial`: inches for lengths, kips for forces, ksf for area loads

The active unit system is declared in `Global.UnitSystem`. All numeric fields
within one document use the same unit system.

### 11.2 Coordinate system

- Right-handed Cartesian
- Z+ is up
- Plan view shows X to the right, Y up
- North direction declared in `Global.North_Direction` (typically Y+)

### 11.3 Identifiers

- `Type_ID`, `Load_ID`, `Material_ID`, `Combo_ID`, `Zone_ID`: short alphanumeric strings, unique within their respective collection
- `Instance_ID`: UUID v4 (36-char with hyphens), automatically generated, IFC GlobalId-compatible
- Grid labels: typically `X1`, `X2`, `Y1`, `Y2`, etc.
- Floor labels: `1F`, `2F`, `B1F`, `RF`, etc. (free-form strings)

### 11.4 Naming style

- JSON keys use **PascalCase with underscores** for compound words: `Type_ID`, `Layout_Column`, `Building_Metadata`
- Exception: top-level `$schema`, `version`, `metadata` are lowercase (JSON convention)

### 11.5 Optional vs. required

- Most fields are **optional with sensible defaults**
- Exceptions (required for correctness):
  - `Type_ID` / `Load_ID` / `Material_ID` for catalog entries
  - `Floor` for layout entries
  - `Grids[].Axis`, `Grids[].Label`
  - `Levels[].Name`

Empty strings, zero values, and empty arrays are valid for optional fields.

---

## 12. Glossary

| Term | Definition |
|------|------------|
| **Area_Code** | Identifier for a grid-bounded slab area, e.g. `"X1Y1-X2Y2"` |
| **AABB** | Axis-Aligned Bounding Box, used in opening overlap detection |
| **BIM** | Building Information Modeling |
| **BYOK** | Bring Your Own Key (used for AI integration in v5.2+) |
| **Cantilever** | Member supported only at one end |
| **Catalog** | Type definition of a structural member |
| **CO2 Factor** | Embodied carbon coefficient per unit of material |
| **Division** | Number of sub-beams created by a secondary beam |
| **Floor** | Building level / story |
| **GL** | Ground Level (used in `Global.Origin_Z`, but not as `Floor` value in v5.0.1) |
| **Grid** | Building gridline (X or Y axis reference) |
| **IFC** | Industry Foundation Classes (buildingSMART) |
| **Instance_ID** | UUID v4 for individual member instances |
| **Layout** | Placement of a catalog member in the building |
| **LOD** | Level of Development (BIMForum) |
| **Mark** | Drawing legend marker |
| **MBP** | MakeBuildingPro |
| **Member_Type** | `"S"` (steel) / `"RC"` / `"SRC"` (composite) / `"W"` (timber) |
| **PSet** | Property Set (IFC concept) |
| **SpanEntry** | Per-division data for secondary/tertiary beams |
| **Strip Foundation** | Continuous footing along a wall line (布基礎) |
| **Tertiary Beam** | Beam dividing a parent secondary beam's span (孫梁) |
| **Type_ID** | Identifier for a catalog entry (e.g. `"C1"`, `"G1"`) |

---

## Related documents

- [`README.md`](README.md) — Project overview, quick start
- [`schemas/MakeBuildingPro_BuildingData_Schema_v5.0.1.json`](schemas/MakeBuildingPro_BuildingData_Schema_v5.0.1.json) — Machine-readable JSON Schema
- [`python/README.md`](python/README.md) — Python reference parser
- [`samples/`](samples/) — Example BuildingData files

## Feedback

Open an issue or discussion on
[GitHub](https://github.com/dta-tutorials/makebuildingpro-schema)
for questions, corrections, or proposals.

---

**End of Schema Specification v5.0.1**

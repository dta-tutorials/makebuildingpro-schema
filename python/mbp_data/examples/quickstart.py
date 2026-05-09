"""Quickstart example: build a tiny BuildingData from scratch and write JSON.

Run with:
    python -m mbp_data.examples.quickstart
"""

from __future__ import annotations

from mbp_data import (
    BuildingData,
    Building_Metadata,
    Global,
    GridLine,
    Level,
    Catalog_Column,
    Catalog_MainBeam,
    Layout_Column,
    Layout_MainBeam,
    Validator,
    write_json_string,
)


def build_tiny_building() -> BuildingData:
    """Construct a minimal valid BuildingData (1 column on a 2x2 grid)."""
    data = BuildingData(version="5.0.1")

    # Project metadata
    data.building_metadata = Building_Metadata(
        project_name="Tiny Demo",
        building_name="Demo Building",
        structure_type="S",
        stories_above=1,
        building_use="Office",
    )

    # Units / origin
    data.global_settings = Global(unit_system="metric")

    # 2x2 grid (4m spacing)
    data.grids = [
        GridLine(axis="X", label="X1", span=0.0, distance=0.0),
        GridLine(axis="X", label="X2", span=4000.0, distance=4000.0),
        GridLine(axis="Y", label="Y1", span=0.0, distance=0.0),
        GridLine(axis="Y", label="Y2", span=4000.0, distance=4000.0),
    ]

    # 1F + RF
    data.levels = [
        Level(name="1F", label="1FL", height=0.0, distance=0.0),
        Level(name="RF", label="RFL", height=4000.0, distance=4000.0),
    ]

    # Steel column / main beam catalogs
    data.catalog_column.append(
        Catalog_Column(
            type_id="C1",
            member_type="S",
            shape_type_s="Box",
            section_profile_s_start="350x350x16",
            material_s="SN490",
        )
    )
    data.catalog_main_beam.append(
        Catalog_MainBeam(
            type_id="G1",
            member_type="S",
            shape_type_s="H",
            section_profile_s_start="500x200x10x16",
            material_s="SN400",
        )
    )

    # 4 columns at grid intersections
    for x in ("X1", "X2"):
        for y in ("Y1", "Y2"):
            data.layout_column.append(
                Layout_Column(floor="1F", grid_intersection=f"{x}-{y}", type_id="C1")
            )

    # 4 main beams around the perimeter (RF level)
    perimeter = [
        ("X1-Y1", "X2-Y1"),
        ("X2-Y1", "X2-Y2"),
        ("X2-Y2", "X1-Y2"),
        ("X1-Y2", "X1-Y1"),
    ]
    for s, e in perimeter:
        data.layout_main_beam.append(
            Layout_MainBeam(floor="RF", start_grid=s, end_grid=e, type_id="G1")
        )

    return data


def main() -> None:
    data = build_tiny_building()
    print(data.summary())
    print()

    # Validate
    result = Validator().validate(data)
    print(f"Validation: {'PASS' if result.is_valid else 'FAIL'}")
    if not result.is_valid:
        for err in result.errors:
            print(f"  {err}")
    print()

    # Print JSON (truncated)
    json_str = write_json_string(data, exclude_none=True)
    print(f"JSON output ({len(json_str)} bytes):")
    preview_lines = json_str.splitlines()[:30]
    print("\n".join(preview_lines))
    if len(json_str.splitlines()) > 30:
        print("...")


if __name__ == "__main__":
    main()

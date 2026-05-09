"""I/O round-trip tests."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from mbp_data import (
    BuildingData,
    Catalog_Column,
    Layout_Column,
    GridLine,
    Level,
    read_json,
    read_json_string,
    write_json,
    write_json_string,
)


def make_minimal_data() -> BuildingData:
    """Construct a minimal valid BuildingData for round-trip testing."""
    data = BuildingData(version="5.0.1")
    data.grids = [GridLine(axis="X", label="X1", distance=0.0)]
    data.levels = [Level(name="1F", height=0.0, distance=0.0)]
    data.catalog_column.append(Catalog_Column(type_id="C1", member_type="S"))
    data.layout_column.append(
        Layout_Column(floor="1F", grid_intersection="X1-Y1", type_id="C1")
    )
    return data


def test_round_trip_string() -> None:
    """Write to JSON string then read back: data must be equivalent."""
    original = make_minimal_data()
    json_str = write_json_string(original)
    restored = read_json_string(json_str)

    assert restored.version == original.version
    assert len(restored.layout_column) == len(original.layout_column)
    assert restored.layout_column[0].type_id == "C1"
    assert restored.catalog_column[0].member_type == "S"


def test_round_trip_file(tmp_path: Path) -> None:
    """Write to JSON file then read back."""
    original = make_minimal_data()
    out_path = tmp_path / "test.json"
    write_json(original, out_path)
    assert out_path.exists()

    restored = read_json(out_path)
    assert restored.version == "5.0.1"
    assert len(restored.layout_column) == 1


def test_aliased_field_names() -> None:
    """JSON must use PascalCase keys (aliases), not Python snake_case."""
    data = make_minimal_data()
    json_str = write_json_string(data)
    parsed = json.loads(json_str)

    # Top-level uses snake_case version field
    assert "version" in parsed
    # Catalog uses PascalCase
    assert "Catalog_Column" in parsed
    assert "Type_ID" in parsed["Catalog_Column"][0]
    # Layout uses PascalCase
    assert "Layout_Column" in parsed
    assert "Grid_Intersection" in parsed["Layout_Column"][0]


def test_v5_0_1_new_fields() -> None:
    """v5.0.1 new fields (Strip Foundation, Parent_*) must round-trip."""
    from mbp_data import (
        Catalog_StripFoundation,
        Layout_StripFoundation,
        Layout_WallOpening,
        Layout_BeamPointLoad,
    )

    data = make_minimal_data()
    data.catalog_strip_foundation.append(
        Catalog_StripFoundation(
            type_id="SF1", footing_width=600.0, stem_height=400.0
        )
    )
    data.layout_strip_foundation.append(
        Layout_StripFoundation(floor="1F", start_grid="X1-Y1", end_grid="X2-Y1")
    )
    data.layout_wall_opening.append(
        Layout_WallOpening(
            parent_instance_id="parent-uuid-1",
            floor="1F", start_grid="X1-Y1", end_grid="X2-Y1",
            width=900.0, height=2200.0,
        )
    )
    data.layout_beam_point_load.append(
        Layout_BeamPointLoad(
            floor="2F",
            parent_member_type="MainBeam",
            parent_span_index=None,
            start_grid="X1-Y1", end_grid="X2-Y1",
            load_id="PL1", position=2000.0,
        )
    )

    json_str = write_json_string(data)
    restored = read_json_string(json_str)

    assert len(restored.catalog_strip_foundation) == 1
    assert restored.catalog_strip_foundation[0].footing_width == 600.0
    assert len(restored.layout_strip_foundation) == 1
    assert restored.layout_wall_opening[0].parent_instance_id == "parent-uuid-1"
    assert restored.layout_beam_point_load[0].parent_member_type == "MainBeam"


def test_summary() -> None:
    """summary() should return human-readable string."""
    data = make_minimal_data()
    s = data.summary()
    assert "BuildingData" in s
    assert "5.0.1" in s
    assert "Total layout items: 1" in s

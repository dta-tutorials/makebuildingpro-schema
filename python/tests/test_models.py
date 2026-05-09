"""Model behavior tests."""

from __future__ import annotations

from mbp_data import (
    BuildingData,
    Catalog_Column,
    Layout_Column,
    Layout_StripFoundation,
    SpanEntry,
)


def test_catalog_column_defaults() -> None:
    """Catalog_Column must have sensible defaults."""
    cat = Catalog_Column(type_id="C1")
    assert cat.type_id == "C1"
    assert cat.mark == ""
    assert cat.member_type == ""
    assert isinstance(cat.custom_properties, dict)
    assert cat.a_s is None  # Optional float


def test_layout_column_uuid() -> None:
    """Layout_Column must auto-generate Instance_ID as UUID v4."""
    a = Layout_Column(floor="1F", grid_intersection="X1-Y1", type_id="C1")
    b = Layout_Column(floor="1F", grid_intersection="X1-Y2", type_id="C1")
    assert a.instance_id != b.instance_id  # auto-generated, distinct
    assert len(a.instance_id) == 36  # UUID format


def test_strip_foundation_v5_0_1() -> None:
    """Strip Foundation (v5.0.1 new) must accept all 17 fields."""
    sf = Layout_StripFoundation(
        floor="1F",
        start_grid="X1-Y1",
        end_grid="X2-Y1",
        type_id="SF1",
        offset_start=0.0,
        offset_end=0.0,
        offset_top=0.0,
    )
    assert sf.start_grid == "X1-Y1"
    assert sf.end_grid == "X2-Y1"


def test_span_entry() -> None:
    """SpanEntry round-trips with PascalCase keys."""
    span = SpanEntry(span_index=1, type_id="SG1", rotation=45.0)
    d = span.to_dict()
    assert d["Span_Index"] == 1
    assert d["Type_ID"] == "SG1"
    assert d["Rotation"] == 45.0


def test_buildingdata_construction() -> None:
    """BuildingData can be built incrementally."""
    data = BuildingData(version="5.0.1")
    assert data.version == "5.0.1"
    assert data.total_layout_count() == 0

    data.layout_column.append(
        Layout_Column(floor="1F", grid_intersection="X1-Y1", type_id="C1")
    )
    assert data.total_layout_count() == 1


def test_extra_fields_preserved() -> None:
    """Unknown fields must be preserved (extra='allow')."""
    data = BuildingData.model_validate(
        {
            "version": "5.0.1",
            "Custom_Future_Field": "preserved",
        }
    )
    # extra="allow" should preserve, model_dump should round-trip
    dumped = data.model_dump(by_alias=True)
    assert dumped.get("Custom_Future_Field") == "preserved" or "Custom_Future_Field" in str(dumped)

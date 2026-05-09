"""Structural Plan settings (drawing/rendering configuration).

Note: This module currently lives within the core schema for v5.0.1 compatibility,
but will be separated to a `DrawingConfiguration` schema in v5.3 (Wave 3) per
the Core/MBP separation plan (Option E).
"""

from __future__ import annotations

from typing import Any
from pydantic import Field
from mbp_data.models.base import MBPBaseModel


class StructuralPlanSettings(MBPBaseModel):
    """Drawing and rendering configuration (27 fields).

    All fields are optional with sensible defaults.
    Most fields control text size, layer naming, dimension styling, and hatching
    for the Generate Plans / Generate Sections components in MakeBuildingPro.

    DEPRECATION NOTICE: This entity is MBP-specific and will be moved to a
    separate `DrawingConfiguration` schema in v5.3 (Wave 3).
    External tools should ignore this section when reading BuildingData JSON.
    """

    # Text styling
    text_height_default: float = Field(default=300.0, alias="Text_Height_Default")
    text_height_label: float = Field(default=200.0, alias="Text_Height_Label")
    text_height_dim: float = Field(default=200.0, alias="Text_Height_Dim")

    # Layer naming
    layer_column: str = Field(default="Columns", alias="Layer_Column")
    layer_main_beam: str = Field(default="MainBeams", alias="Layer_MainBeam")
    layer_secondary_beam: str = Field(default="SecondaryBeams", alias="Layer_SecondaryBeam")
    layer_wall: str = Field(default="Walls", alias="Layer_Wall")
    layer_slab: str = Field(default="Slabs", alias="Layer_Slab")
    layer_brace: str = Field(default="Braces", alias="Layer_Brace")
    layer_dimension: str = Field(default="Dimensions", alias="Layer_Dimension")
    layer_grid: str = Field(default="Grids", alias="Layer_Grid")
    layer_text: str = Field(default="Text", alias="Layer_Text")

    # Dimensions
    dim_offset_from_edge: float = Field(default=1500.0, alias="Dim_Offset_From_Edge")
    dim_tick_length: float = Field(default=300.0, alias="Dim_Tick_Length")
    dim_text_offset: float = Field(default=200.0, alias="Dim_Text_Offset")

    # Hatching
    hatch_opacity: int = Field(default=50, alias="Hatch_Opacity")
    hatch_pattern_load_map: str = Field(default="Solid", alias="Hatch_Pattern_LoadMap")

    # Layout
    plan_spacing: float = Field(default=20000.0, alias="Plan_Spacing")
    section_margin: float = Field(default=5000.0, alias="Section_Margin")

    # Other (extensibility)
    custom_settings: dict[str, Any] = Field(default_factory=dict, alias="CustomSettings")

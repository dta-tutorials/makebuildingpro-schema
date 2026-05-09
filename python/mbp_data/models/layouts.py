"""Layout (member placement) models.

18 layout types in v5.0.1:
- Existing: Column, MainBeam, SecondaryBeam, CantileverBeam, Brace, Post,
            Wall, Slab, CantileverSlab
- v5.0 added: TertiaryBeam, WallOpening, SlabOpening,
              IsolatedFoundation, MatFoundation, Pile,
              BeamPointLoad, BeamLineLoad
- v5.0.1 added: StripFoundation
"""

from __future__ import annotations

import uuid
from typing import Any
from pydantic import Field
from mbp_data.models.base import MBPBaseModel


def _new_uuid() -> str:
    """Generate a new UUID v4 string."""
    return str(uuid.uuid4())


# ===========================================================================
# Span entry (used by SecondaryBeam and TertiaryBeam)
# ===========================================================================


class SpanEntry(MBPBaseModel):
    """Per-span data for SecondaryBeam / TertiaryBeam (v5.0+).

    Each beam division has one SpanEntry containing per-span Type_ID,
    Slab_Type_ID, Z-offsets, and rotation.
    """

    span_index: int = Field(default=0, alias="Span_Index")
    type_id: str | None = Field(default="", alias="Type_ID")
    slab_type_id: str = Field(default="", alias="Slab_Type_ID")
    offset_start_z: float = Field(default=0.0, alias="Offset_Start_Z")
    offset_end_z: float = Field(default=0.0, alias="Offset_End_Z")
    offset_slab_z: float = Field(default=0.0, alias="Offset_Slab_Z")
    rotation: float = Field(default=0.0, alias="Rotation")


# ===========================================================================
# Common base for layout entries with Instance_ID and Floor
# ===========================================================================


class _LayoutBase(MBPBaseModel):
    """Shared fields for Layout_* entries."""

    instance_id: str = Field(default_factory=_new_uuid, alias="Instance_ID")
    floor: str = Field(default="", alias="Floor")
    is_void: bool = Field(default=False, alias="Is_Void")
    notes: str = Field(default="", alias="Notes")
    custom_properties: dict[str, Any] = Field(
        default_factory=dict, alias="CustomProperties"
    )


# ===========================================================================
# Existing layout types
# ===========================================================================


class Layout_Column(_LayoutBase):
    """Column placement at a grid intersection."""

    grid_intersection: str = Field(default="", alias="Grid_Intersection")
    type_id: str = Field(default="", alias="Type_ID")
    column_base_type: str = Field(default="Fixed", alias="Column_Base_Type")
    rotation: float = Field(default=0.0, alias="Rotation")
    offset_x: float = Field(default=0.0, alias="Offset_X")
    offset_y: float = Field(default=0.0, alias="Offset_Y")
    offset_base: float = Field(default=0.0, alias="Offset_Base")
    offset_top: float = Field(default=0.0, alias="Offset_Top")


class Layout_MainBeam(_LayoutBase):
    """Main beam placement between two grid intersections."""

    start_grid: str = Field(default="", alias="Start_Grid")
    end_grid: str = Field(default="", alias="End_Grid")
    type_id: str = Field(default="", alias="Type_ID")
    rotation: float = Field(default=0.0, alias="Rotation")
    offset_start_x: float = Field(default=0.0, alias="Offset_Start_X")
    offset_start_y: float = Field(default=0.0, alias="Offset_Start_Y")
    offset_start_z: float = Field(default=0.0, alias="Offset_Start_Z")
    offset_end_x: float = Field(default=0.0, alias="Offset_End_X")
    offset_end_y: float = Field(default=0.0, alias="Offset_End_Y")
    offset_end_z: float = Field(default=0.0, alias="Offset_End_Z")
    joint_start: str = Field(default="Rigid", alias="Joint_Start")
    joint_end: str = Field(default="Rigid", alias="Joint_End")


class Layout_SecondaryBeam(_LayoutBase):
    """Secondary beam (small beam) placement spanning a slab area.

    Per-span data is stored in `spans` (list of SpanEntry) for v5.0+.
    """

    area_code: str = Field(default="", alias="Area_Code")
    direction: str = Field(default="X", alias="Direction")
    division: int = Field(default=1, alias="Division")
    spans: list[SpanEntry] = Field(default_factory=list, alias="Spans")
    joint_start: str = Field(default="Pin", alias="Joint_Start")
    joint_end: str = Field(default="Pin", alias="Joint_End")
    trailing_slab_type_id: str = Field(default="", alias="Trailing_Slab_Type_ID")
    trailing_offset_slab_z: float = Field(default=0.0, alias="Trailing_Offset_Slab_Z")


class Layout_TertiaryBeam(_LayoutBase):
    """Tertiary beam (孫梁) placement, dividing a parent SecondaryBeam span (v5.0)."""

    parent_instance_id: str = Field(default="", alias="Parent_Instance_ID")
    parent_area_code: str = Field(default="", alias="Parent_Area_Code")
    parent_direction: str = Field(default="", alias="Parent_Direction")
    parent_span_index: int = Field(default=0, alias="Parent_Span_Index")
    direction: str = Field(default="X", alias="Direction")
    division: int = Field(default=1, alias="Division")
    spans: list[SpanEntry] = Field(default_factory=list, alias="Spans")
    joint_start: str = Field(default="Pin", alias="Joint_Start")
    joint_end: str = Field(default="Pin", alias="Joint_End")
    trailing_slab_type_id: str = Field(default="", alias="Trailing_Slab_Type_ID")
    trailing_offset_slab_z: float = Field(default=0.0, alias="Trailing_Offset_Slab_Z")


class Layout_CantileverBeam(_LayoutBase):
    """Cantilever beam placement extending from a base grid."""

    cb_type: str = Field(default="Beam", alias="Type")
    base_grid: str = Field(default="", alias="Base_Grid")
    direction: str = Field(default="X+", alias="Direction")
    length: float = Field(default=1000.0, alias="Length")
    type_id: str = Field(default="", alias="Type_ID")
    offset_start_x: float = Field(default=0.0, alias="Offset_Start_X")
    offset_start_y: float = Field(default=0.0, alias="Offset_Start_Y")
    offset_start_z: float = Field(default=0.0, alias="Offset_Start_Z")
    offset_end_x: float = Field(default=0.0, alias="Offset_End_X")
    offset_end_y: float = Field(default=0.0, alias="Offset_End_Y")
    offset_end_z: float = Field(default=0.0, alias="Offset_End_Z")
    rotation: float = Field(default=0.0, alias="Rotation")
    joint_start: str = Field(default="Rigid", alias="Joint_Start")
    joint_end: str = Field(default="Rigid", alias="Joint_End")


class Layout_Brace(_LayoutBase):
    """Brace (diagonal) placement."""

    start_grid: str = Field(default="", alias="Start_Grid")
    end_grid: str = Field(default="", alias="End_Grid")
    type_id: str = Field(default="", alias="Type_ID")
    is_double: bool = Field(default=False, alias="Is_Double")


class Layout_Post(_LayoutBase):
    """Post (stud column) placement."""

    grid_intersection: str = Field(default="", alias="Grid_Intersection")
    type_id: str = Field(default="", alias="Type_ID")
    rotation: float = Field(default=0.0, alias="Rotation")
    position_x: float = Field(default=0.0, alias="Position_X")
    position_y: float = Field(default=0.0, alias="Position_Y")
    offset_base: float = Field(default=0.0, alias="Offset_Base")
    offset_top: float = Field(default=0.0, alias="Offset_Top")


class Layout_Wall(_LayoutBase):
    """Wall placement between two grid intersections."""

    start_grid: str = Field(default="", alias="Start_Grid")
    end_grid: str = Field(default="", alias="End_Grid")
    type_id: str = Field(default="", alias="Type_ID")
    offset_start_x: float = Field(default=0.0, alias="Offset_Start_X")
    offset_start_y: float = Field(default=0.0, alias="Offset_Start_Y")
    offset_end_x: float = Field(default=0.0, alias="Offset_End_X")
    offset_end_y: float = Field(default=0.0, alias="Offset_End_Y")
    wall_load_id: str = Field(default="", alias="Wall_Load_ID")


class Layout_WallOpening(_LayoutBase):
    """Wall opening (door / window / void) placement (v5.0).

    v5.0.1 added Parent_Instance_ID for explicit parent wall reference.
    """

    parent_instance_id: str = Field(default="", alias="Parent_Instance_ID")
    start_grid: str = Field(default="", alias="Start_Grid")
    end_grid: str = Field(default="", alias="End_Grid")
    offset_from_start: float = Field(default=0.0, alias="Offset_From_Start")
    width: float = Field(default=0.0, alias="Width")
    height: float = Field(default=0.0, alias="Height")
    sill_height_from_fl: float = Field(default=0.0, alias="Sill_Height_From_FL")
    opening_type: str = Field(default="Void", alias="Opening_Type")


class Layout_Slab(_LayoutBase):
    """Slab placement covering a grid-bounded area."""

    area_code: str = Field(default="", alias="Area_Code")
    type_id: str = Field(default="", alias="Type_ID")
    offset_z: float = Field(default=0.0, alias="Offset_Z")


class Layout_SlabOpening(_LayoutBase):
    """Slab opening (stair / shaft / void) placement (v5.0)."""

    area_code: str = Field(default="", alias="Area_Code")
    center_x: float = Field(default=0.0, alias="Center_X")
    center_y: float = Field(default=0.0, alias="Center_Y")
    width: float = Field(default=0.0, alias="Width")
    depth: float = Field(default=0.0, alias="Depth")
    shape: str = Field(default="Rect", alias="Shape")


class Layout_CantileverSlab(_LayoutBase):
    """Cantilever slab (balcony) placement extending from a parent slab."""

    parent_area_code: str = Field(default="", alias="Parent_Area_Code")
    direction: str = Field(default="X+", alias="Direction")
    length: float = Field(default=800.0, alias="Length")
    type_id: str = Field(default="", alias="Type_ID")
    offset_z: float = Field(default=0.0, alias="Offset_Z")


# ===========================================================================
# Foundations (v5.0 / v5.0.1)
# ===========================================================================


class Layout_IsolatedFoundation(_LayoutBase):
    """Isolated (pad) foundation placement (v5.0)."""

    grid_intersection: str = Field(default="", alias="Grid_Intersection")
    type_id: str = Field(default="", alias="Type_ID")
    offset_x: float = Field(default=0.0, alias="Offset_X")
    offset_y: float = Field(default=0.0, alias="Offset_Y")
    offset_top: float = Field(default=0.0, alias="Offset_Top")


class Layout_StripFoundation(_LayoutBase):
    """Strip (continuous) foundation placement (v5.0.1, NEW).

    Linear member spanning two grid intersections (similar to Wall pattern).
    """

    start_grid: str = Field(default="", alias="Start_Grid")
    end_grid: str = Field(default="", alias="End_Grid")
    type_id: str = Field(default="", alias="Type_ID")
    offset_start: float = Field(default=0.0, alias="Offset_Start")
    offset_end: float = Field(default=0.0, alias="Offset_End")
    offset_top: float = Field(default=0.0, alias="Offset_Top")


class Layout_MatFoundation(_LayoutBase):
    """Mat (raft) foundation placement covering an area (v5.0)."""

    area_code: str = Field(default="", alias="Area_Code")
    type_id: str = Field(default="", alias="Type_ID")
    offset_z: float = Field(default=0.0, alias="Offset_Z")


class Layout_Pile(_LayoutBase):
    """Pile placement at a grid intersection (v5.0).

    Arrangement specifies the multi-pile pattern (1P / 2P / 3P / 4P / 6P / 9P).
    """

    grid_intersection: str = Field(default="", alias="Grid_Intersection")
    type_id: str = Field(default="", alias="Type_ID")
    arrangement: str = Field(default="1P", alias="Arrangement")
    pile_cap_width_x: float = Field(default=0.0, alias="Pile_Cap_Width_X")
    pile_cap_width_y: float = Field(default=0.0, alias="Pile_Cap_Width_Y")
    pile_cap_depth: float = Field(default=0.0, alias="Pile_Cap_Depth")
    offset_top: float = Field(default=0.0, alias="Offset_Top")


# ===========================================================================
# Beam loads (v5.0)
# ===========================================================================


class Layout_BeamPointLoad(_LayoutBase):
    """Concentrated load on a beam (v5.0).

    v5.0.1 added Parent_Member_Type and Parent_Span_Index for 4-type parent
    beam support (MainBeam / SecondaryBeam / CantileverBeam / TertiaryBeam).
    """

    parent_member_type: str = Field(default="MainBeam", alias="Parent_Member_Type")
    parent_span_index: int | None = Field(default=None, alias="Parent_Span_Index")
    start_grid: str = Field(default="", alias="Start_Grid")
    end_grid: str = Field(default="", alias="End_Grid")
    load_id: str = Field(default="", alias="Load_ID")
    position: float = Field(default=0.0, alias="Position")


class Layout_BeamLineLoad(_LayoutBase):
    """Distributed line load on a beam (v5.0)."""

    parent_member_type: str = Field(default="MainBeam", alias="Parent_Member_Type")
    parent_span_index: int | None = Field(default=None, alias="Parent_Span_Index")
    start_grid: str = Field(default="", alias="Start_Grid")
    end_grid: str = Field(default="", alias="End_Grid")
    load_id: str = Field(default="", alias="Load_ID")
    range_start: float = Field(default=0.0, alias="Range_Start")
    range_end: float = Field(default=0.0, alias="Range_End")

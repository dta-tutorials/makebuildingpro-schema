"""Catalog (member definition) models.

15 catalog types in v5.0.1:
- Existing: Column, MainBeam, SecondaryBeam, Brace, Post, Wall, Slab, Material
- v5.0 added: IsolatedFoundation, MatFoundation, Pile, Connection, WallLoad, PointLoad, LineLoad
- v5.0.1 added: StripFoundation
"""

from __future__ import annotations

from typing import Any
from pydantic import Field
from mbp_data.models.base import MBPBaseModel


# ===========================================================================
# Common base for ICatalog-implementing classes (Type_ID + Mark + ext.)
# ===========================================================================


class _CatalogBase(MBPBaseModel):
    """Shared fields for catalog entries that implement ICatalog (Type_ID-keyed)."""

    type_id: str = Field(default="", alias="Type_ID")
    mark: str = Field(default="", alias="Mark")
    member_type: str = Field(default="", alias="Member_Type")
    revit_family: str = Field(default="", alias="Revit_Family")
    notes: str = Field(default="", alias="Notes")
    custom_properties: dict[str, Any] = Field(
        default_factory=dict, alias="CustomProperties"
    )


# ===========================================================================
# Structural members
# ===========================================================================


class Catalog_Column(_CatalogBase):
    """Column catalog entry. v5.0 supports S/RC/SRC/W with optional taper."""

    number_of_sections: str = Field(default="1", alias="Number_Of_Sections")
    shape_type_s: str = Field(default="", alias="ShapeType_S")
    section_profile_s_start: str = Field(default="", alias="Section_Profile_S_Start")
    section_profile_s_middle: str = Field(default="", alias="Section_Profile_S_Middle")
    section_profile_s_end: str = Field(default="", alias="Section_Profile_S_End")
    material_s: str = Field(default="", alias="Material_S")
    shape_type_rc: str = Field(default="", alias="ShapeType_RC")
    section_profile_rc_start: str = Field(default="", alias="Section_Profile_RC_Start")
    section_profile_rc_middle: str = Field(default="", alias="Section_Profile_RC_Middle")
    section_profile_rc_end: str = Field(default="", alias="Section_Profile_RC_End")
    material_rc: str = Field(default="", alias="Material_RC")
    rebar_main_x: str = Field(default="", alias="Rebar_Main_X")
    rebar_main_y: str = Field(default="", alias="Rebar_Main_Y")
    rebar_hoop: str = Field(default="", alias="Rebar_Hoop")
    shape_type_w: str = Field(default="", alias="ShapeType_W")
    section_profile_w_start: str = Field(default="", alias="Section_Profile_W_Start")
    section_profile_w_middle: str = Field(default="", alias="Section_Profile_W_Middle")
    section_profile_w_end: str = Field(default="", alias="Section_Profile_W_End")
    material_w: str = Field(default="", alias="Material_W")
    a_s: float | None = Field(default=None, alias="A_S")
    ix_s: float | None = Field(default=None, alias="Ix_S")
    iy_s: float | None = Field(default=None, alias="Iy_S")
    zx_s: float | None = Field(default=None, alias="Zx_S")
    weight_per_m: float | None = Field(default=None, alias="Weight_Per_M")
    width_thickness_class: str = Field(default="", alias="Width_Thickness_Class")


class Catalog_MainBeam(_CatalogBase):
    """Main beam catalog. Same structure as SecondaryBeam with taper variants."""

    number_of_sections: str = Field(default="1", alias="Number_Of_Sections")
    shape_type_s: str = Field(default="", alias="ShapeType_S")
    section_profile_s_start: str = Field(default="", alias="Section_Profile_S_Start")
    section_profile_s_middle: str = Field(default="", alias="Section_Profile_S_Middle")
    section_profile_s_end: str = Field(default="", alias="Section_Profile_S_End")
    material_s: str = Field(default="", alias="Material_S")
    shape_type_rc: str = Field(default="", alias="ShapeType_RC")
    section_profile_rc_start: str = Field(default="", alias="Section_Profile_RC_Start")
    section_profile_rc_middle: str = Field(default="", alias="Section_Profile_RC_Middle")
    section_profile_rc_end: str = Field(default="", alias="Section_Profile_RC_End")
    material_rc: str = Field(default="", alias="Material_RC")
    rebar_main_top_start: str = Field(default="", alias="Rebar_Main_Top_Start")
    rebar_main_top_middle: str = Field(default="", alias="Rebar_Main_Top_Middle")
    rebar_main_top_end: str = Field(default="", alias="Rebar_Main_Top_End")
    rebar_main_bottom_start: str = Field(default="", alias="Rebar_Main_Bottom_Start")
    rebar_main_bottom_middle: str = Field(default="", alias="Rebar_Main_Bottom_Middle")
    rebar_main_bottom_end: str = Field(default="", alias="Rebar_Main_Bottom_End")
    rebar_stirrup_start: str = Field(default="", alias="Rebar_Stirrup_Start")
    rebar_stirrup_middle: str = Field(default="", alias="Rebar_Stirrup_Middle")
    rebar_stirrup_end: str = Field(default="", alias="Rebar_Stirrup_End")
    shape_type_w: str = Field(default="", alias="ShapeType_W")
    section_profile_w_start: str = Field(default="", alias="Section_Profile_W_Start")
    section_profile_w_middle: str = Field(default="", alias="Section_Profile_W_Middle")
    section_profile_w_end: str = Field(default="", alias="Section_Profile_W_End")
    material_w: str = Field(default="", alias="Material_W")
    taper_length_start: float | None = Field(default=None, alias="Taper_Length_Start")
    taper_length_end: float | None = Field(default=None, alias="Taper_Length_End")
    a_s: float | None = Field(default=None, alias="A_S")
    ix_s: float | None = Field(default=None, alias="Ix_S")
    iy_s: float | None = Field(default=None, alias="Iy_S")
    zx_s: float | None = Field(default=None, alias="Zx_S")
    weight_per_m: float | None = Field(default=None, alias="Weight_Per_M")
    width_thickness_class: str = Field(default="", alias="Width_Thickness_Class")


# Secondary beam shares structure with MainBeam
class Catalog_SecondaryBeam(Catalog_MainBeam):
    """Secondary beam catalog. Identical structure to MainBeam.

    Per v5.0.1 Cq-2 confirmation, TertiaryBeam (孫梁) also uses this catalog.
    """

    pass


class Catalog_Brace(_CatalogBase):
    """Brace (diagonal member) catalog."""

    number_of_sections: str = Field(default="1", alias="Number_Of_Sections")
    shape_type_s: str = Field(default="", alias="ShapeType_S")
    section_profile_s_start: str = Field(default="", alias="Section_Profile_S_Start")
    section_profile_s_end: str = Field(default="", alias="Section_Profile_S_End")
    material_s: str = Field(default="", alias="Material_S")
    shape_type_rc: str = Field(default="", alias="ShapeType_RC")
    section_profile_rc_start: str = Field(default="", alias="Section_Profile_RC_Start")
    section_profile_rc_end: str = Field(default="", alias="Section_Profile_RC_End")
    material_rc: str = Field(default="", alias="Material_RC")
    is_double_brace: bool = Field(default=False, alias="Is_Double_Brace")


class Catalog_Post(_CatalogBase):
    """Post (stud column / 間柱) catalog."""

    shape_type_s: str = Field(default="", alias="ShapeType_S")
    section_profile_s_start: str = Field(default="", alias="Section_Profile_S_Start")
    material_s: str = Field(default="", alias="Material_S")
    shape_type_rc: str = Field(default="", alias="ShapeType_RC")
    section_profile_rc_start: str = Field(default="", alias="Section_Profile_RC_Start")
    material_rc: str = Field(default="", alias="Material_RC")


class Catalog_Wall(_CatalogBase):
    """Wall catalog."""

    shape_type: str = Field(default="Rect", alias="ShapeType")
    thickness: float = Field(default=0.0, alias="Thickness")
    width: float = Field(default=0.0, alias="Width")
    material_rc: str = Field(default="", alias="Material_RC")
    rebar_vertical: str = Field(default="", alias="Rebar_Vertical")
    rebar_horizontal: str = Field(default="", alias="Rebar_Horizontal")
    rebar_opening: str = Field(default="", alias="Rebar_Opening")


class Catalog_Slab(_CatalogBase):
    """Slab catalog."""

    shape_type: str = Field(default="Rect", alias="ShapeType")
    depth: float = Field(default=0.0, alias="Depth")
    material_rc: str = Field(default="", alias="Material_RC")
    rebar_top_short: str = Field(default="", alias="Rebar_Top_Short")
    rebar_top_long: str = Field(default="", alias="Rebar_Top_Long")
    rebar_bottom_short: str = Field(default="", alias="Rebar_Bottom_Short")
    rebar_bottom_long: str = Field(default="", alias="Rebar_Bottom_Long")
    load_id: str = Field(default="", alias="Load_ID")


class Catalog_Material(MBPBaseModel):
    """Material catalog. Uses Material_ID (not Type_ID) as primary key."""

    material_id: str = Field(default="", alias="Material_ID")
    category: str = Field(default="", alias="Category")
    e_modulus: float | None = Field(default=None, alias="E_Modulus")
    g_modulus: float | None = Field(default=None, alias="G_Modulus")
    poisson_ratio: float | None = Field(default=None, alias="Poisson_Ratio")
    fy: float | None = Field(default=None, alias="Fy")
    fu: float | None = Field(default=None, alias="Fu")
    fc: float | None = Field(default=None, alias="Fc")
    density: float | None = Field(default=None, alias="Density")
    co2_factor: float | None = Field(default=None, alias="CO2_Factor")
    unit: str = Field(default="", alias="Unit")
    standard: str = Field(default="", alias="Standard")
    notes: str = Field(default="", alias="Notes")
    custom_properties: dict[str, Any] = Field(
        default_factory=dict, alias="CustomProperties"
    )


# ===========================================================================
# Foundations and pile (v5.0 / v5.0.1)
# ===========================================================================


class Catalog_IsolatedFoundation(_CatalogBase):
    """Isolated (pad) foundation catalog (v5.0)."""

    shape: str = Field(default="Rect", alias="Shape")
    width_x: float = Field(default=0.0, alias="Width_X")
    width_y: float = Field(default=0.0, alias="Width_Y")
    depth: float = Field(default=0.0, alias="Depth")
    depth_step1: float = Field(default=0.0, alias="Depth_Step1")
    embed_depth: float = Field(default=0.0, alias="Embed_Depth")
    pedestal_width_x: float = Field(default=0.0, alias="Pedestal_Width_X")
    pedestal_width_y: float = Field(default=0.0, alias="Pedestal_Width_Y")
    pedestal_height: float = Field(default=0.0, alias="Pedestal_Height")
    material_rc: str = Field(default="", alias="Material_RC")
    rebar_bottom_x: str = Field(default="", alias="Rebar_Bottom_X")
    rebar_bottom_y: str = Field(default="", alias="Rebar_Bottom_Y")
    rebar_top_x: str = Field(default="", alias="Rebar_Top_X")
    rebar_top_y: str = Field(default="", alias="Rebar_Top_Y")
    cover_bottom: float = Field(default=0.0, alias="Cover_Bottom")
    bearing_capacity: float = Field(default=0.0, alias="Bearing_Capacity")


class Catalog_StripFoundation(_CatalogBase):
    """Strip (continuous) foundation catalog (v5.0.1, NEW)."""

    footing_width: float = Field(default=0.0, alias="Footing_Width")
    footing_depth: float = Field(default=0.0, alias="Footing_Depth")
    stem_width: float = Field(default=0.0, alias="Stem_Width")
    stem_height: float = Field(default=0.0, alias="Stem_Height")
    embed_depth: float = Field(default=0.0, alias="Embed_Depth")
    material_rc: str = Field(default="", alias="Material_RC")
    rebar_main_top: str = Field(default="", alias="Rebar_Main_Top")
    rebar_main_bottom: str = Field(default="", alias="Rebar_Main_Bottom")
    rebar_stirrup: str = Field(default="", alias="Rebar_Stirrup")
    rebar_footing_bottom: str = Field(default="", alias="Rebar_Footing_Bottom")
    cover_bottom: float = Field(default=0.0, alias="Cover_Bottom")
    cover_side: float = Field(default=0.0, alias="Cover_Side")
    bearing_capacity: float = Field(default=0.0, alias="Bearing_Capacity")


class Catalog_MatFoundation(_CatalogBase):
    """Mat (raft) foundation catalog (v5.0)."""

    slab_thickness: float = Field(default=0.0, alias="Slab_Thickness")
    downstand_depth: float = Field(default=0.0, alias="Downstand_Depth")
    downstand_width: float = Field(default=0.0, alias="Downstand_Width")
    material_rc: str = Field(default="", alias="Material_RC")
    rebar_top_short: str = Field(default="", alias="Rebar_Top_Short")
    rebar_top_long: str = Field(default="", alias="Rebar_Top_Long")
    rebar_bottom_short: str = Field(default="", alias="Rebar_Bottom_Short")
    rebar_bottom_long: str = Field(default="", alias="Rebar_Bottom_Long")
    cover_bottom: float = Field(default=0.0, alias="Cover_Bottom")
    cover_top: float = Field(default=0.0, alias="Cover_Top")
    bearing_capacity: float = Field(default=0.0, alias="Bearing_Capacity")


class Catalog_Pile(_CatalogBase):
    """Pile catalog (v5.0)."""

    pile_type: str = Field(default="", alias="Pile_Type")
    diameter: float = Field(default=0.0, alias="Diameter")
    length: float = Field(default=0.0, alias="Length")
    pile_grade: str = Field(default="", alias="Pile_Grade")
    wall_thickness: float = Field(default=0.0, alias="Wall_Thickness")
    joint_type: str = Field(default="", alias="Joint_Type")
    material_rc: str = Field(default="", alias="Material_RC")
    rebar_main: str = Field(default="", alias="Rebar_Main")
    rebar_spiral: str = Field(default="", alias="Rebar_Spiral")
    cover: float = Field(default=0.0, alias="Cover")
    support_type: str = Field(default="", alias="Support_Type")
    design_load: float = Field(default=0.0, alias="Design_Load")


class Catalog_Connection(_CatalogBase):
    """Connection (joint) catalog (v5.0)."""

    connection_type: str = Field(default="", alias="Connection_Type")
    rotational_stiffness: float = Field(default=0.0, alias="Rotational_Stiffness")
    moment_capacity: float = Field(default=0.0, alias="Moment_Capacity")


# ===========================================================================
# Load catalogs (v5.0) - Use Load_ID instead of Type_ID
# ===========================================================================


class _LoadCatalogBase(MBPBaseModel):
    """Shared fields for Load_ID-keyed catalogs (WallLoad, PointLoad, LineLoad)."""

    load_id: str = Field(default="", alias="Load_ID")
    description: str = Field(default="", alias="Description")
    notes: str = Field(default="", alias="Notes")
    custom_properties: dict[str, Any] = Field(
        default_factory=dict, alias="CustomProperties"
    )


class Catalog_WallLoad(_LoadCatalogBase):
    """Wall surface load catalog (v5.0)."""

    dl_area: float = Field(default=0.0, alias="DL_Area")
    ll_area: float = Field(default=0.0, alias="LL_Area")


class Catalog_PointLoad(_LoadCatalogBase):
    """Point load catalog (v5.0)."""

    p_dead: float = Field(default=0.0, alias="P_Dead")
    p_live: float = Field(default=0.0, alias="P_Live")


class Catalog_LineLoad(_LoadCatalogBase):
    """Line (distributed) load catalog (v5.0)."""

    w_dead: float = Field(default=0.0, alias="W_Dead")
    w_live: float = Field(default=0.0, alias="W_Live")

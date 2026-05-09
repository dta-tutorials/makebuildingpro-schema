"""Top-level BuildingData container model.

Maps to the 47 top-level properties of MBP Schema v5.0.1.
"""

from __future__ import annotations

from pydantic import Field
from mbp_data.models.base import MBPBaseModel
from mbp_data.models.metadata import Building_Metadata, Global, Metadata
from mbp_data.models.grids import GridLine, Level
from mbp_data.models.catalogs import (
    Catalog_Column,
    Catalog_MainBeam,
    Catalog_SecondaryBeam,
    Catalog_Brace,
    Catalog_Post,
    Catalog_Wall,
    Catalog_Slab,
    Catalog_Material,
    Catalog_IsolatedFoundation,
    Catalog_StripFoundation,
    Catalog_MatFoundation,
    Catalog_Pile,
    Catalog_Connection,
    Catalog_WallLoad,
    Catalog_PointLoad,
    Catalog_LineLoad,
)
from mbp_data.models.layouts import (
    Layout_Column,
    Layout_MainBeam,
    Layout_SecondaryBeam,
    Layout_TertiaryBeam,
    Layout_CantileverBeam,
    Layout_Brace,
    Layout_Post,
    Layout_Wall,
    Layout_WallOpening,
    Layout_Slab,
    Layout_SlabOpening,
    Layout_CantileverSlab,
    Layout_IsolatedFoundation,
    Layout_StripFoundation,
    Layout_MatFoundation,
    Layout_Pile,
    Layout_BeamPointLoad,
    Layout_BeamLineLoad,
)
from mbp_data.models.load_settings import (
    LoadSetting,
    LoadSettingJPN,
    LoadSettingINT,
    SnowLoadSetting,
    LoadCombinationSetting,
)
from mbp_data.models.structural_plan import StructuralPlanSettings


class BuildingData(MBPBaseModel):
    """Top-level container for MBP BuildingData (v5.0.1).

    Mirrors the 47 top-level properties of the JSON Schema:
    - 3 metadata properties ($schema, version, metadata)
    - 4 project properties (Building_Metadata, Global, Grids, Levels)
    - 16 catalogs (Column, MainBeam, ..., StripFoundation, ..., LineLoad)
    - 1 legacy + 4 v5 load settings
    - 18 layouts
    - 1 structural plan (will be separated in v5.3 per Option E)

    Construction:
        >>> data = BuildingData(version="5.0.1")
        >>> data.catalog_column.append(Catalog_Column(type_id="C1", member_type="S"))

    Reading from JSON:
        >>> data = BuildingData.model_validate_json(open("project.json").read())

    Writing to JSON:
        >>> with open("out.json", "w") as f:
        ...     f.write(data.model_dump_json(by_alias=True, indent=2))
    """

    # Schema metadata
    schema_url: str = Field(
        default="https://makebuildingpro.com/schema/v5.0.1", alias="$schema"
    )
    version: str = Field(default="5.0.1", alias="version")
    metadata: Metadata | None = Field(default=None, alias="metadata")

    # Project-level
    building_metadata: Building_Metadata | None = Field(
        default=None, alias="Building_Metadata"
    )
    global_settings: Global | None = Field(default=None, alias="Global")
    grids: list[GridLine] = Field(default_factory=list, alias="Grids")
    levels: list[Level] = Field(default_factory=list, alias="Levels")

    # Catalogs (existing)
    catalog_column: list[Catalog_Column] = Field(
        default_factory=list, alias="Catalog_Column"
    )
    catalog_main_beam: list[Catalog_MainBeam] = Field(
        default_factory=list, alias="Catalog_MainBeam"
    )
    catalog_secondary_beam: list[Catalog_SecondaryBeam] = Field(
        default_factory=list, alias="Catalog_SecondaryBeam"
    )
    catalog_brace: list[Catalog_Brace] = Field(
        default_factory=list, alias="Catalog_Brace"
    )
    catalog_post: list[Catalog_Post] = Field(default_factory=list, alias="Catalog_Post")
    catalog_wall: list[Catalog_Wall] = Field(default_factory=list, alias="Catalog_Wall")
    catalog_slab: list[Catalog_Slab] = Field(default_factory=list, alias="Catalog_Slab")
    catalog_material: list[Catalog_Material] = Field(
        default_factory=list, alias="Catalog_Material"
    )

    # Catalogs (v5.0 / v5.0.1)
    catalog_isolated_foundation: list[Catalog_IsolatedFoundation] = Field(
        default_factory=list, alias="Catalog_IsolatedFoundation"
    )
    catalog_strip_foundation: list[Catalog_StripFoundation] = Field(
        default_factory=list, alias="Catalog_StripFoundation"
    )
    catalog_mat_foundation: list[Catalog_MatFoundation] = Field(
        default_factory=list, alias="Catalog_MatFoundation"
    )
    catalog_pile: list[Catalog_Pile] = Field(default_factory=list, alias="Catalog_Pile")
    catalog_connection: list[Catalog_Connection] = Field(
        default_factory=list, alias="Catalog_Connection"
    )
    catalog_wall_load: list[Catalog_WallLoad] = Field(
        default_factory=list, alias="Catalog_WallLoad"
    )
    catalog_point_load: list[Catalog_PointLoad] = Field(
        default_factory=list, alias="Catalog_PointLoad"
    )
    catalog_line_load: list[Catalog_LineLoad] = Field(
        default_factory=list, alias="Catalog_LineLoad"
    )

    # Load settings (legacy + v5)
    load_setting: list[LoadSetting] = Field(default_factory=list, alias="Load_Setting")
    load_settings_jpn: list[LoadSettingJPN] = Field(
        default_factory=list, alias="Load_Settings_JPN"
    )
    load_settings_int: list[LoadSettingINT] = Field(
        default_factory=list, alias="Load_Settings_INT"
    )
    snow_load_settings: list[SnowLoadSetting] = Field(
        default_factory=list, alias="Snow_Load_Settings"
    )
    load_combinations: list[LoadCombinationSetting] = Field(
        default_factory=list, alias="Load_Combinations"
    )

    # Layouts (existing)
    layout_column: list[Layout_Column] = Field(
        default_factory=list, alias="Layout_Column"
    )
    layout_main_beam: list[Layout_MainBeam] = Field(
        default_factory=list, alias="Layout_MainBeam"
    )
    layout_secondary_beam: list[Layout_SecondaryBeam] = Field(
        default_factory=list, alias="Layout_SecondaryBeam"
    )
    layout_tertiary_beam: list[Layout_TertiaryBeam] = Field(
        default_factory=list, alias="Layout_TertiaryBeam"
    )
    layout_cantilever_beam: list[Layout_CantileverBeam] = Field(
        default_factory=list, alias="Layout_CantileverBeam"
    )
    layout_brace: list[Layout_Brace] = Field(default_factory=list, alias="Layout_Brace")
    layout_post: list[Layout_Post] = Field(default_factory=list, alias="Layout_Post")
    layout_wall: list[Layout_Wall] = Field(default_factory=list, alias="Layout_Wall")
    layout_wall_opening: list[Layout_WallOpening] = Field(
        default_factory=list, alias="Layout_WallOpening"
    )
    layout_slab: list[Layout_Slab] = Field(default_factory=list, alias="Layout_Slab")
    layout_slab_opening: list[Layout_SlabOpening] = Field(
        default_factory=list, alias="Layout_SlabOpening"
    )
    layout_cantilever_slab: list[Layout_CantileverSlab] = Field(
        default_factory=list, alias="Layout_CantileverSlab"
    )

    # Layouts (v5.0 / v5.0.1)
    layout_isolated_foundation: list[Layout_IsolatedFoundation] = Field(
        default_factory=list, alias="Layout_IsolatedFoundation"
    )
    layout_strip_foundation: list[Layout_StripFoundation] = Field(
        default_factory=list, alias="Layout_StripFoundation"
    )
    layout_mat_foundation: list[Layout_MatFoundation] = Field(
        default_factory=list, alias="Layout_MatFoundation"
    )
    layout_pile: list[Layout_Pile] = Field(default_factory=list, alias="Layout_Pile")
    layout_beam_point_load: list[Layout_BeamPointLoad] = Field(
        default_factory=list, alias="Layout_BeamPointLoad"
    )
    layout_beam_line_load: list[Layout_BeamLineLoad] = Field(
        default_factory=list, alias="Layout_BeamLineLoad"
    )

    # Structural plan (MBP-specific, will be separated in v5.3)
    structural_plan: StructuralPlanSettings | None = Field(
        default=None, alias="Structural_Plan"
    )

    # =====================================================================
    # Convenience methods
    # =====================================================================

    def total_layout_count(self) -> int:
        """Sum the total number of layout items across all 18 layout categories."""
        return (
            len(self.layout_column)
            + len(self.layout_main_beam)
            + len(self.layout_secondary_beam)
            + len(self.layout_tertiary_beam)
            + len(self.layout_cantilever_beam)
            + len(self.layout_brace)
            + len(self.layout_post)
            + len(self.layout_wall)
            + len(self.layout_wall_opening)
            + len(self.layout_slab)
            + len(self.layout_slab_opening)
            + len(self.layout_cantilever_slab)
            + len(self.layout_isolated_foundation)
            + len(self.layout_strip_foundation)
            + len(self.layout_mat_foundation)
            + len(self.layout_pile)
            + len(self.layout_beam_point_load)
            + len(self.layout_beam_line_load)
        )

    def summary(self) -> str:
        """Human-readable summary of contents."""
        lines = [
            f"BuildingData (schema {self.version})",
            f"  Project: {self.building_metadata.project_name if self.building_metadata else '(unset)'}",
            f"  Grids: {len(self.grids)}",
            f"  Levels: {len(self.levels)}",
            f"  Total layout items: {self.total_layout_count()}",
        ]
        return "\n".join(lines)

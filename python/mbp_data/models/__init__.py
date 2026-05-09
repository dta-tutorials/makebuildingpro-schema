"""Pydantic models for MBP BuildingData (v5.0.1).

Naming convention: classes match JSON keys 1:1 (e.g., `Layout_Column`)
for traceability between JSON and Python code.
Field names use snake_case internally with aliases mapping to PascalCase
JSON keys (e.g., `type_id` ↔ `Type_ID`).
"""

from mbp_data.models.building_data import BuildingData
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
    SpanEntry,
)
from mbp_data.models.load_settings import (
    LoadSetting,
    LoadSettingJPN,
    LoadSettingINT,
    SnowLoadSetting,
    LoadCombinationSetting,
)
from mbp_data.models.structural_plan import StructuralPlanSettings
from mbp_data.models.base import MBPBaseModel

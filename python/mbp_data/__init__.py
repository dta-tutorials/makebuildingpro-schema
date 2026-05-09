"""mbp_data — Python reference parser for the MakeBuildingPro Schema.

This package provides:
- Pydantic-based data classes for BuildingData (v5.0.1 schema)
- JSON read/write with round-trip preservation
- Validation against the published JSON Schema

Quick start:

    >>> from mbp_data import read_json, Validator
    >>> data = read_json("project.json")
    >>> result = Validator().validate(data)
    >>> if not result.is_valid:
    ...     for err in result.errors:
    ...         print(err)
"""

from mbp_data.version import SCHEMA_VERSION, __version__

# Top-level container
from mbp_data.models.building_data import BuildingData

# I/O
from mbp_data.io.reader import read_json, read_json_string
from mbp_data.io.writer import write_json, write_json_string

# Validation
from mbp_data.validation.validator import Validator, ValidationResult, ValidationIssue

# Re-export selected models for convenience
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

__all__ = [
    "__version__",
    "SCHEMA_VERSION",
    # Container
    "BuildingData",
    # I/O
    "read_json",
    "read_json_string",
    "write_json",
    "write_json_string",
    # Validation
    "Validator",
    "ValidationResult",
    "ValidationIssue",
    # Models
    "Building_Metadata",
    "Global",
    "Metadata",
    "GridLine",
    "Level",
    "Catalog_Column",
    "Catalog_MainBeam",
    "Catalog_SecondaryBeam",
    "Catalog_Brace",
    "Catalog_Post",
    "Catalog_Wall",
    "Catalog_Slab",
    "Catalog_Material",
    "Catalog_IsolatedFoundation",
    "Catalog_StripFoundation",
    "Catalog_MatFoundation",
    "Catalog_Pile",
    "Catalog_Connection",
    "Catalog_WallLoad",
    "Catalog_PointLoad",
    "Catalog_LineLoad",
    "Layout_Column",
    "Layout_MainBeam",
    "Layout_SecondaryBeam",
    "Layout_TertiaryBeam",
    "Layout_CantileverBeam",
    "Layout_Brace",
    "Layout_Post",
    "Layout_Wall",
    "Layout_WallOpening",
    "Layout_Slab",
    "Layout_SlabOpening",
    "Layout_CantileverSlab",
    "Layout_IsolatedFoundation",
    "Layout_StripFoundation",
    "Layout_MatFoundation",
    "Layout_Pile",
    "Layout_BeamPointLoad",
    "Layout_BeamLineLoad",
    "SpanEntry",
    "LoadSetting",
    "LoadSettingJPN",
    "LoadSettingINT",
    "SnowLoadSetting",
    "LoadCombinationSetting",
]
